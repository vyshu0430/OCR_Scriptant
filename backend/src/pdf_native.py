import fitz
import numpy as np
import base64
import io

class PdfNativeProcessor:
    def __init__(self, text_recognizer=None, vlm_engine=None):
        self.figure_count = 0
        self.text_recognizer = text_recognizer
        self.vlm_engine = vlm_engine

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

        # Page origin offset (very important for some PDFs)
        x_off, y_off = page.rect.x0, page.rect.y0
        
        for b in blocks:
            if b['type'] == 0: # Text
                # Group text within the block to preserve paragraphs
                block_content = []
                max_size = 0
                is_bold = False
                
                for line in b["lines"]:
                    for span in line["spans"]:
                        if span["text"].strip():
                            block_content.append(span["text"])
                            max_size = max(max_size, span["size"])
                            if span["flags"] & 2**4: is_bold = True
                
                content = " ".join(block_content).strip()
                if content:
                    # Adjust coordinates relative to the visual top-left
                    bx = b['bbox']
                    bbox = [bx[0] - x_off, bx[1] - y_off, bx[2] - x_off, bx[3] - y_off]
                    
                    # Logic for Headers vs Paragraphs
                    is_header = False
                    if (is_bold and max_size > 11) or (content.isupper() and len(content) < 60):
                        is_header = True

                    page_blocks.append({
                        "type": "text",
                        "content": content,
                        "bbox": bbox,
                        "bold": is_bold or is_header,
                        "size": max_size * 1.05, # Slight boost for readability
                        "is_header": is_header
                    })
                    
                    # Markdown version
                    if is_header:
                        full_markdown.append(f"## {content}")
                    else:
                        full_markdown.append(content)
            
            elif b['type'] == 1: # Image
                self.figure_count += 1
                label = f"Fig {self.figure_count}: Embedded Image"
                
                # Extract image snip
                image_url = ""
                extracted_text = ""
                try:
                    import cv2
                    # Clip based on bbox
                    pix_snip = page.get_pixmap(clip=fitz.Rect(b['bbox']), dpi=144)
                    snip_bytes = pix_snip.tobytes("png")
                    snip_base64 = base64.b64encode(snip_bytes).decode('utf-8')
                    image_url = f"data:image/png;base64,{snip_base64}"
                    
                    # Run OCR to extract printed content from the image
                    if self.text_recognizer:
                        nparr = np.frombuffer(snip_bytes, np.uint8)
                        img_cv = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
                        if img_cv is not None and img_cv.size > 0:
                            ocr_text, _ = self.text_recognizer.predict(img_cv)
                            if ocr_text and ocr_text.strip():
                                extracted_text = ocr_text.strip()
                except Exception as ex:
                    print(f"Error OCR-ing embedded image: {ex}")
                    # keep image_url fallback if get_pixmap succeeded
                    try:
                        pix_snip = page.get_pixmap(clip=fitz.Rect(b['bbox']), dpi=144)
                        snip_bytes = pix_snip.tobytes("png")
                        snip_base64 = base64.b64encode(snip_bytes).decode('utf-8')
                        image_url = f"data:image/png;base64,{snip_base64}"
                    except:
                        image_url = ""

                block_data = {
                    "type": "image",
                    "bbox": b['bbox'],
                    "label": label,
                    "content": image_url
                }
                if extracted_text:
                    block_data["extracted_text"] = extracted_text
                    block_data["description"] = f"Extracted Text: {extracted_text}"
                    
                page_blocks.append(block_data)
                
                if extracted_text:
                    full_markdown.append(f"\n![{label}]({image_url})\n\n> **Extracted Text from Image:** {extracted_text}\n")
                elif image_url:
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
