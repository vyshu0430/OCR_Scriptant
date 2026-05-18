
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from bs4 import BeautifulSoup
import io
import base64
from PIL import Image

class WordExporter:
    def __init__(self):
        self.doc = Document()
        # Set default font to something professional for documents
        style = self.doc.styles['Normal']
        font = style.font
        font.name = 'Times New Roman'
        font.size = Pt(12)

    def export(self, data, output_path):
        """
        Exports the processed document data to a .docx file.
        data: List of page dictionaries, each containing 'blocks'.
        """
        try:
            for page in data:
                self._process_page(page)
            
            self.doc.save(output_path)
            return True
        except Exception as e:
            print(f"Export to Word failed: {e}")
            return False

    def _process_page(self, page):
        # Add Page Break if not first page? No, just flow.
        # But maybe add page number?
        # self.doc.add_page_break() 
        
        blocks = page.get('blocks', [])
        for block in blocks:
            b_type = block.get('type')
            content = block.get('content', '')
            bbox = block.get('bbox')
            
            if b_type == 'title':
                self.doc.add_heading(content, level=1)
            
            elif b_type == 'header':
                self.doc.add_heading(content, level=2)
            
            elif b_type == 'text':
                self._add_markdown_paragraph(content)

            elif b_type == 'list':
                self.doc.add_paragraph(content, style='List Bullet')
            
            elif b_type == 'equation':
                # Add LaTeX string
                p = self.doc.add_paragraph()
                runner = p.add_run(f"Equation: {block.get('latex', content)}")
                runner.italic = True
                
                # If image exists, add it
                img_data = block.get('image')
                if img_data:
                    self._add_image(img_data, width=3.0)

            elif b_type in ['figure', 'image']:
                # Add Image
                img_data = block.get('image') or block.get('content')
                if img_data and img_data.startswith("data:image"):
                    self._add_image(img_data, width=4.0)
                
                # Add Label/Caption
                label = block.get('label')
                if not label and b_type == 'image':
                    label = f"Image ({block.get('engine', 'extracted')})"
                if label:
                    p = self.doc.add_paragraph(label)
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    try:
                        p.runs[0].italic = True
                        p.runs[0].font.size = Pt(9)
                    except:
                        pass
                
                # Add description or extracted text if available
                desc = block.get('description') or block.get('extracted_text')
                if desc and desc != label:
                    self.doc.add_paragraph(desc)

            elif b_type == 'table':
                html = block.get('html')
                if html:
                    self._add_html_table(html)
                else:
                    self.doc.add_paragraph("[Table Image]")
                    # If we had the image crop of the table, we'd add it here.
                    # Currently pipeline doesn't seem to store table crop explicitly in block?
                    # Wait, LayoutAnalyzer does crop but sometimes we only get HTML.
                    pass
        
        self.doc.add_page_break()

    def _add_image(self, base64_str, width=4.0):
        try:
            if "," in base64_str:
                base64_str = base64_str.split(",")[1]
            img_bytes = base64.b64decode(base64_str)
            img_stream = io.BytesIO(img_bytes)
            self.doc.add_picture(img_stream, width=Inches(width))
        except Exception:
            pass

    def _add_markdown_paragraph(self, text):
        """
        Parses basic markdown (bold/italic) and adds to docx.
        Supported: **Bold**, *Italic*
        """
        p = self.doc.add_paragraph()
        
        # Very simple parser: split by ** then *
        # This is fragile but works for simple cases.
        # Better: Scan specific distinct tokens.
        
        # "Hello **World** this is *italic*."
        # We need a proper tokenizer. 
        # For now, let's just dump text to avoid complexity in this MVP.
        # Or handle just bold.
        
        parts = text.split("**")
        for i, part in enumerate(parts):
            # Even parts are normal, Odd parts are Bold (if valid)
            if i % 2 == 1:
                run = p.add_run(part)
                run.bold = True
            else:
                # Handle Italic within normal text
                subparts = part.split("*")
                for j, subpart in enumerate(subparts):
                    if j % 2 == 1:
                        run = p.add_run(subpart)
                        run.italic = True
                    else:
                        p.add_run(subpart)

    def _add_html_table(self, html):
        """
        Parses HTML table and adds to Docx.
        """
        try:
            soup = BeautifulSoup(html, "html.parser")
            table_el = soup.find("table")
            if not table_el: return

            rows = table_el.find_all("tr")
            if not rows: return
            
            # Determine columns
            cols = 0
            first_row_cells = rows[0].find_all(["td", "th"])
            cols = len(first_row_cells)
            
            table = self.doc.add_table(rows=len(rows), cols=cols)
            table.style = 'Table Grid'
            
            for r_idx, row in enumerate(rows):
                cells = row.find_all(["td", "th"])
                for c_idx, cell in enumerate(cells):
                    if c_idx < cols:
                        table.cell(r_idx, c_idx).text = cell.get_text(strip=True)
                        
        except Exception as e:
            self.doc.add_paragraph(f"[Error rendering table: {e}]")

