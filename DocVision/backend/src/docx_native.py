import io
import base64
from docx import Document
from docx.document import Document as _Document
from docx.oxml.text.paragraph import CT_P
from docx.oxml.table import CT_Tbl
from docx.table import _Cell, Table
from docx.text.paragraph import Paragraph
from PIL import Image

def iter_block_items(parent):
    """
    Generate a reference to each paragraph and table child within parent, in document order.
    Each returned value is an instance of either Table or Paragraph. 
    """
    if isinstance(parent, _Document):
        parent_elm = parent.element.body
    elif isinstance(parent, _Cell):
        parent_elm = parent._tc
    else:
        raise ValueError("something's not right")

    for child in parent_elm.iterchildren():
        if isinstance(child, CT_P):
            yield Paragraph(child, parent)
        elif isinstance(child, CT_Tbl):
            yield Table(child, parent)

class DocxNativeProcessor:
    def __init__(self):
        pass

    def process(self, file_path: str):
        print(f"Native DOCX Processing: {file_path}")
        doc = Document(file_path)
        
        blocks = []
        full_markdown = []
        
        fig_count = 0
        for block in iter_block_items(doc):
            if isinstance(block, Paragraph):
                text = block.text.strip()
                if not text:
                    continue
                
                # Determine style (Heading, etc.)
                style_name = block.style.name
                md_text = text
                role = "text"
                
                if 'Heading' in style_name:
                    level = 2
                    try:
                        level_str = style_name.split(' ')[-1]
                        level = int(level_str)
                    except: pass
                    
                    role = "heading"
                    # Capture runs for bold/italic in headings
                    formatted_text = ""
                    for run in block.runs:
                        r_text = run.text
                        if run.bold: r_text = f"**{r_text}**"
                        if run.italic: r_text = f"*{r_text}*"
                        formatted_text += r_text
                    md_text = f"{'#' * level} {formatted_text}"
                
                elif 'List' in style_name:
                    role = "list"
                    formatted_text = ""
                    for run in block.runs:
                        r_text = run.text
                        if run.bold: r_text = f"**{r_text}**"
                        if run.italic: r_text = f"*{r_text}*"
                        formatted_text += r_text
                    md_text = f"- {formatted_text}"
                
                else:
                    # Regular text with bold/italic runs
                    formatted_text = ""
                    for run in block.runs:
                        r_text = run.text
                        if run.bold: r_text = f"**{r_text}**"
                        if run.italic: r_text = f"*{r_text}*"
                        formatted_text += r_text
                    md_text = formatted_text

                # Check for images in paragraph (runs)
                if 'drawing' in block._p.xml:
                    fig_count += 1
                    label = f"Fig {fig_count}: Embedded Image"
                    blocks.append({"type": "figure", "label": label, "content": "[Image in Paragraph]"})
                    full_markdown.append(f"\n> **{label}**\n")

                blocks.append({
                    "type": role,
                    "content": md_text,
                    "original_text": text
                })
                full_markdown.append(md_text)

            elif isinstance(block, Table):
                # Convert table to HTML
                html_rows = []
                html_rows.append('<table border="1">')
                for row in block.rows:
                    html_rows.append('<tr>')
                    for cell in row.cells:
                        cell_text = ""
                        for p in cell.paragraphs:
                            p_text = ""
                            for r in p.runs:
                                t = r.text
                                if r.bold: t = f"**{t}**"
                                if r.italic: t = f"*{t}*"
                                p_text += t
                            cell_text += p_text + " "
                        html_rows.append(f'<td>{cell_text.strip()}</td>')
                    html_rows.append('</tr>')
                html_rows.append('</table>')
                table_html = "".join(html_rows)
                
                blocks.append({
                    "type": "table",
                    "html": table_html,
                    "content": table_html 
                })
                full_markdown.append(table_html)

        return {
            "status": "success",
            "data": [{
                "page": 1,
                "width": 1000, 
                "height": 2000,
                "blocks": blocks,
                "full_markdown": "\n\n".join(full_markdown)
            }]
        }
