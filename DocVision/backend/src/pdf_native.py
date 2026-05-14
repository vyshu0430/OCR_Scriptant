import fitz
import numpy as np
import base64
import io

class PdfNativeProcessor:
    def __init__(self):
        self.figure_count = 0

    def process_page(self, doc_or_path, page_idx: int):
        """
        Process a single page natively.
        Returns page_data dict or None if page is scanned/empty.
        """
        if isinstance(doc_or_path, str):
            doc = fitz.open(doc_or_path)
            page = doc[page_idx]
        else:
            page = doc_or_path[page_idx]

        blocks = page.get_text("dict")["blocks"]
        links = page.get_links()
        
        # Check for scanned-ness
        text_len = 0
        for b in blocks:
            if "lines" in b:
                for line in b["lines"]:
                    for span in line["spans"]:
                        text_len += len(span["text"])
        
        if text_len < 50:
            print(f"Page {page_idx+1} seems scanned/empty (len={text_len}). Skipping native.")
            return None

        page_blocks = []
        full_markdown = []

        for b in blocks:
            if b['type'] == 0: # Text
                for line in b["lines"]:
                    # Create a block for each individual line for precision layout
                    line_text = ""
                    is_bold = False
                    max_size = 0
                    
                    for span in line["spans"]:
                        text = span["text"]
                        # Flags: 2**4 is bold
                        if span["flags"] & 2**4: is_bold = True
                        max_size = max(max_size, span["size"])
                        line_text += text
                    
                    if line_text.strip():
                        # Link Cleaning: Keep only the text, hide the URL in Digital Twin
                        content = line_text.strip()
                        lbbox = line['bbox']
                        has_link = False
                        
                        for link in links:
                            if link['from'].intersects(fitz.Rect(lbbox)):
                                has_link = True
                                break # We just mark it as a link block

                        # SECTION HEADER DETECTION (for Grey Bars)
                        is_header = False
                        if content.isupper() and len(content) < 50 and max_size > 8:
                            is_header = True

                        page_blocks.append({
                            "type": "text",
                            "content": content,
                            "bbox": lbbox,
                            "bold": is_bold or is_header,
                            "size": max_size,
                            "is_header": is_header,
                            "has_link": has_link
                        })
                        
                        # Markdown version keeps the full detail
                        full_markdown.append(f"**{content}**" if is_bold else content)
            
            elif b['type'] == 1: # Image
                self.figure_count += 1
                label = f"Fig {self.figure_count}: Embedded Image"
                
                # Extract image snip
                try:
                    # Clip based on bbox
                    pix_snip = page.get_pixmap(clip=fitz.Rect(b['bbox']), dpi=144)
                    snip_bytes = pix_snip.tobytes("png")
                    snip_base64 = base64.b64encode(snip_bytes).decode('utf-8')
                    image_url = f"data:image/png;base64,{snip_base64}"
                except:
                    image_url = ""

                page_blocks.append({
                    "type": "figure",
                    "bbox": b['bbox'],
                    "label": label,
                    "image": image_url
                })
                if image_url:
                    full_markdown.append(f"\n![{label}]({image_url})\n")
                else:
                    full_markdown.append(f"\n> **{label}**\n")

        # Render preview
        pix = page.get_pixmap(dpi=144)
        img_bytes = pix.tobytes("png")
        img_base64 = base64.b64encode(img_bytes).decode('utf-8')

        return {
            "page": page_idx + 1,
            "image": f"data:image/png;base64,{img_base64}",
            "width": page.rect.width,
            "height": page.rect.height,
            "blocks": page_blocks,
            "full_markdown": "\n\n".join(full_markdown)
        }

    def process(self, file_path: str):
        """
        Legacy wrapper for whole-file processing.
        """
        doc = fitz.open(file_path)
        document_content = []
        self.figure_count = 0
        
        for i in range(len(doc)):
            page_data = self.process_page(doc, i)
            if page_data:
                document_content.append(page_data)
            else:
                # If even one page fails, we might want to return None to let 
                # pipeline handle hybrid? 
                # Actually, legacy process() usually assumes "all native or nothing".
                # For now, let's keep it that way for this specific method.
                return None 

        page_images = [p.get("image", "") for p in document_content]
        return {
            "status": "success", 
            "data": document_content,
            "pageImages": page_images
        }
