import os
from typing import Dict, Any, List
import gc
import cv2
import numpy as np
import base64
import io
from PIL import Image

from src.preprocessor import pdf_to_images
from src.layout import LayoutAnalyzer
from src.ocr_text import TextRecognizer
from src.ocr_math import MathRecognizer
from src.tables import TableExtractor
from src.docx_processor import docx_to_images # Keep for fallback if needed, or remove?
from src.docx_native import DocxNativeProcessor
from src.pdf_native import PdfNativeProcessor
from src.vlm_engine import VLMEngine

class DocumentPipeline:
    def __init__(self):
        print("Initializing DocumentPipeline...")
        
        # Use advanced formula extractor instead of basic MathRecognizer
        from src.formula_extractor import AdvancedFormulaExtractor
        self.formula_extractor = AdvancedFormulaExtractor()
        
        # Keep old math recognizer as fallback
        self.math_recognizer = MathRecognizer()
        
        self.table_extractor = TableExtractor()
        # Initialize VLM (Lazy)
        self.vlm_engine = VLMEngine()
        
        # Link to Global Engines
        from src.engines import get_ocr_engine, get_layout_engine
        
        ocr_engine = get_ocr_engine()
        layout_engine = get_layout_engine()
        
        if ocr_engine is None or layout_engine is None:
            print("WARNING: Global engines not ready yet. They should be initialized by main.py startup.")
            # We don't auto-init here to prevent the restart crash loop.
        
        self.layout_analyzer = LayoutAnalyzer(engine=layout_engine)
        self.text_recognizer = TextRecognizer(engine=ocr_engine)
        
        # Pass shared OCR to table extractor if needed?
        # self.table_extractor.set_ocr(ocr_engine)

    # Removed _load_shared_engine to prevent re-import crash

    def _post_process_code(self, text: str) -> str:
        """
        Detects if text block is likely code and formats it.
        """
        if not text: return text
        
        # Heuristics for code
        lines = text.split('\n')
        code_indicators = ["import ", "def ", "class ", "return ", "if ", "else:", "print(", "const ", "var ", "function ", "=>", "{", "}", ";"]
        score = 0
        for line in lines:
            line_s = line.strip()
            for ind in code_indicators:
                if ind in line_s: score += 1
            if line_s.endswith('{') or line_s.endswith(';') or line_s.endswith('}'): score += 1
        
        # Density check
        if score / len(lines) > 0.4 or (len(lines) > 2 and score >= 3):
            # It's likely code
            return f"```\n{text}\n```"
        return text

    def _is_math_heavy(self, text: str) -> bool:
        """
        Heuristic: Returns True if text contains significant math symbols
        or looks like a broken OCR'd equation.
        """
        if not text: return False
        
        math_symbols = ['=', '+', '∫', '∑', '√', '±', '≠', '≈', '∝', '∞', '∂', '∇', '∈', '∉', '⊂', '⊃', '∪', '∩', '∧', '∨', '¬', '⇒', '⇔', '∀', '∃', 'θ', 'λ', 'μ', 'π', 'σ', 'φ', 'ω', 'Δ', 'Ω']
        math_keywords = ['sin', 'cos', 'tan', 'log', 'ln', 'lim', 'det', 'frac', 'sqrt', 'int_']
        
        # Check symbol density
        sym_count = sum(1 for char in text if char in math_symbols or char in ['/', '^', '_', '{', '}'])
        if len(text) > 0 and sym_count / len(text) > 0.3:
            return True
            
        # Check for equation-like patterns (e.g., "x = y + 2")
        if '=' in text and len(text) < 50:
             # Split by =
             parts = text.split('=')
             if len(parts) == 2:
                 return True

        # Check for math keywords
        for key in math_keywords:
            if key in text: return True
            
        return False


    def process(self, file_path: str, batch_size: int = 2) -> Dict[str, Any]:
        """
        Main orchestration method:
        1. Convert PDF to Images
        2. Detect Layout (Regions)
        3. Route Regions to Specific OCRs
        4. Reconstruct Document
        
        Now supports Batch Processing to prevent memory OOM on large files.
        """
        print(f"Processing file: {file_path}")
        
        if file_path.lower().endswith(".pdf"):
            # Fallback to OCR (Convert to images)
            images = pdf_to_images(file_path)
        elif file_path.lower().endswith(".docx"):
            # NATIVE DOCX PATH
            try:
                print("Using Native DOCX Processor...")
                native_proc = DocxNativeProcessor()
                return native_proc.process(file_path)
            except Exception as e:
                print(f"Native DOCX processing failed, falling back to image conversion: {e}")
                images = docx_to_images(file_path)
        elif file_path.lower().endswith((".png", ".jpg", ".jpeg")):
            images = [Image.open(file_path).convert("RGB")]
        else:
            return {"error": "Unsupported file format"}

        if not images:
            return {"error": "Failed to extract images from document"}

        document_content = []
        total_pages = len(images)
        
        # Initialize Native Processors
        native_pdf = None
        if file_path.lower().endswith(".pdf"):
            native_pdf = PdfNativeProcessor()
        
        # Process in batches
        for start_idx in range(0, total_pages, batch_size):
            end_idx = min(start_idx + batch_size, total_pages)
            batch_images = images[start_idx:end_idx]
            print(f"--- Processing Batch: Pages {start_idx+1} to {end_idx} (Total: {total_pages}) ---")
            
            for i, image in enumerate(batch_images):
                page_abs_idx = start_idx + i
                try:
                    print(f"Processing page {page_abs_idx + 1}/{total_pages}")
                    
                    # --- HYBRID NATIVE FALLBACK (PDF ONLY) ---
                    if native_pdf:
                        try:
                            page_data = native_pdf.process_page(file_path, page_abs_idx)
                            if page_data:
                                print(f"Page {page_abs_idx+1}: Used Native extraction.")
                                document_content.append(page_data)
                                continue # Skip OCR for this page
                        except Exception as ne:
                            print(f"Native page extraction failed, falling back to Vision Path: {ne}")
                    
                    # --- VISION-FIRST STRATEGY (FOR IMAGES ONLY) ---
                    # Only force vision extraction for standalone images (non-PDFs).
                    # Scanned PDF pages will proceed to the Standard OCR Path below which is better for tables/structured data.
                    if not native_pdf:
                        print(f"Page {page_abs_idx+1}: Triggering Vision extraction (Standalone Image)...")
                        full_page_text = self.vlm_engine.analyze_image(image, prompt="")
                        
                        # MOD: If vision-first captures math keywords, force a math extraction too
                        math_triggers = ["differentiation", "integration", "formula", "∫", "dx", "d/dx"]
                        if any(t in full_page_text.lower() for t in math_triggers):
                            print(f"DEBUG: Vision-First detected Math/Calculus. Upgrading to Formula Mode.")
                            image_cv = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
                            formula_res = self.formula_extractor.extract_formula(image_cv, method="auto")
                            if formula_res.get("latex"):
                                full_page_text = f"## Calculus Extraction\n\n$${formula_res['latex']}$$"
                        
                        # Render for UI
                        buffered = io.BytesIO()
                        image.save(buffered, format="PNG")
                        img_base64 = base64.b64encode(buffered.getvalue()).decode('utf-8')
                        
                        document_content.append({
                            "page": page_abs_idx + 1,
                            "image": f"data:image/png;base64,{img_base64}",
                            "width": image.width,
                            "height": image.height,
                            "blocks": [{
                                "type": "text",
                                "content": full_page_text,
                                "bbox": [0, 0, image.width, image.height]
                            }],
                            "full_markdown": full_page_text,
                            "strategy": "vision-first"
                        })
                        continue # Skip standard OCR
                    
                    # --- OCR / LAYOUT PATH ---
                    # Convert PIL to CV2 (BGR) 
                    image_cv = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
                    width, height = image.size
                    
                    # 3. Detect Layout
                    layout = self.layout_analyzer.detect(image_cv)
                    
                    # Advanced Layout Sorting (Columns support)
                    from src.layout import LayoutSorter
                    layout = LayoutSorter.sort_blocks(layout)
                    
                    # Convert image to base64 for frontend display
                    buffered = io.BytesIO()
                    image.save(buffered, format="PNG")
                    img_base64 = base64.b64encode(buffered.getvalue()).decode('utf-8')

                    page_data = {
                        "page": page_abs_idx + 1,
                        "image": f"data:image/png;base64,{img_base64}",
                        "width": width,
                        "height": height,
                        "blocks": [],
                        "full_markdown": "" 
                    }

                    accumulated_md = []
                    temp_blocks = []
                    fig_count = 0 

                    for j, block in enumerate(layout):
                        segment_image = block.crop_image(image_cv)
                        block_type = block.type
                        content = None
                        bbox = block.coordinates
                        
                        # --- HIGH-PRIORITY MATH TRIGGER ---
                        # If the block is labeled as equation OR it's a text block that looks math-like
                        if block_type == "equation":
                            print(f"DEBUG: Equation block detected at {bbox}. Using formula_extractor.")
                            formula_res = self.formula_extractor.extract_formula(segment_image, method="auto")
                            math_latex = formula_res.get("latex", "")
                            if math_latex:
                                temp_blocks.append({
                                    "type": "equation",
                                    "latex": math_latex,
                                    "bbox": bbox
                                })
                                accumulated_md.append(f"$${math_latex}$$")
                                continue

                        # --- NEW: FIGURE/IMAGE SNIPPING ---
                        if block_type in ["figure", "image"]:
                            print(f"DEBUG: Found image/figure at {bbox}. Snipping...")
                            # Snip the piece of the document
                            fig_buffered = io.BytesIO()
                            fig_pil = Image.fromarray(cv2.cvtColor(segment_image, cv2.COLOR_BGR2RGB))
                            fig_pil.save(fig_buffered, format="PNG")
                            fig_base64 = base64.b64encode(fig_buffered.getvalue()).decode('utf-8')
                            
                            temp_blocks.append({
                                "type": "image",
                                "content": f"data:image/png;base64,{fig_base64}",
                                "bbox": bbox,
                                "engine": "layout-snipper"
                            })
                            continue

                        if block_type in ["text", "title", "list", "header", "footer"]:
                            # 1. Recognize Content
                            context_flag = "clean_printed" if block_type in ["title", "header"] else "auto"
                            block_text, block_bboxes = self.text_recognizer.predict_adaptive(segment_image, context_type=context_flag)
                            
                            if not block_text:
                                block_text, _ = self.text_recognizer.predict(segment_image)

                            if block_text:
                                # Add to blocks for Digital Twin
                                x1, y1, x2, y2 = bbox
                                is_table = (block_type == "table")
                                border_style = "border: 1px solid rgba(0,0,0,0.1);" if is_table else ""
                                
                                temp_blocks.append({
                                    "type": "text",
                                    "content": block_text,
                                    "bbox": bbox,
                                    "is_table": is_table,
                                    "style": border_style,
                                    "bold": block_type in ["title", "header"]
                                })
                                accumulated_md.append(block_text)
            
                                # --- TABLE HEURISTIC CHECK ---
                                table_keywords = ["REGD.NO", "NAME", "1Hr", "2Hr", "Total %", "Attendance"]
                                if any(kw.lower() in block_text.lower() for kw in table_keywords) and len(block_text) > 5:
                                    table_html = self.table_extractor.extract_from_image(segment_image)
                                    if "<table>" in table_html:
                                        temp_blocks[-1] = {
                                            "type": "table",
                                            "html": table_html,
                                            "bbox": bbox
                                        }
                                        continue

                                # --- MATH HEURISTIC CHECK ---
                                math_triggers = ["∫", "Σ", "√", "∂", "±", "sin", "cos", "tan", "log", "dx", "dy", "d/dx", "λ", "θ", "π", "="]
                                if any(t in block_text.lower() for t in math_triggers) or self._is_math_heavy(block_text):
                                    formula_result = self.formula_extractor.extract_formula(segment_image, method="auto")
                                    math_content = formula_result.get("latex", "")
                                    if math_content:
                                        temp_blocks[-1] = {
                                            "type": "equation",
                                            "latex": math_content,
                                            "bbox": bbox
                                        }
                                        accumulated_md[-1] = f"$${math_content}$$"
                                        continue # Skip adding the text block again

                        
                        elif block_type == "table":
                            table_html = ""
                            if isinstance(block.res, dict) and 'html' in block.res:
                                table_html = block.res['html']
                            
                            if not table_html or len(table_html) < 20: 
                                table_html = self.table_extractor.extract_from_image(segment_image)

                            temp_blocks.append({
                                "type": "table",
                                "bbox": bbox,
                                "html": table_html
                            })
                            accumulated_md.append("\n" + table_html + "\n")
        
                        elif block_type == "equation":
                            # Use advanced formula extractor with Qwen2.5-VL
                            formula_result = self.formula_extractor.extract_formula(segment_image, method="auto")
                            math_content = formula_result.get("latex", "")
                            
                            # Log extraction method and confidence
                            if formula_result.get("success"):
                                print(f"✓ Formula extracted via {formula_result['method']} (confidence: {formula_result['confidence']:.2f})")
                            else:
                                print(f"✗ Formula extraction failed: {formula_result.get('error', 'Unknown')}")
                            
                            if not math_content: math_content = ""

                            buffered = io.BytesIO()
                            Image.fromarray(cv2.cvtColor(segment_image, cv2.COLOR_BGR2RGB)).save(buffered, format="PNG")
                            crop_base64 = base64.b64encode(buffered.getvalue()).decode('utf-8')

                            temp_blocks.append({
                                "type": "equation",
                                "latex": math_content,
                                "bbox": bbox,
                                "image": f"data:image/png;base64,{crop_base64}"
                            })
                            accumulated_md.append(f"\n$${math_content}$$\n")
                        
                        elif block_type == "figure":
                            fig_count += 1
                            buffered = io.BytesIO()
                            Image.fromarray(cv2.cvtColor(segment_image, cv2.COLOR_BGR2RGB)).save(buffered, format="PNG")
                            crop_base64 = base64.b64encode(buffered.getvalue()).decode('utf-8')

                            description = self.vlm_engine.analyze_image(
                                segment_image, 
                                prompt="describe this image detailedly. if it is a flowchart or graph, provide mermaid.js code."
                            )
                            
                            label = f"Fig {fig_count}: Image"
                            if description and len(description) > 5:
                                 label = f"Fig {fig_count}: {description[:40]}..." 
                            
                            temp_blocks.append({
                                "type": "figure",
                                "bbox": bbox,
                                "image": f"data:image/png;base64,{crop_base64}",
                                "label": label,
                                "content": description
                            })
                            accumulated_md.append(f"\n![{label}](data:image/png;base64,{crop_base64})\n\n> {description}\n")

                    # Merge Logic
                    merged_blocks = []
                    current_text_block = None

                    for b in temp_blocks:
                        if b['type'] in ["text", "title", "list", "header", "footer"]:
                            if current_text_block is None:
                                current_text_block = { "type": "combined_text", "content": b['content'], "bbox": b['bbox'], "sub_blocks": [b] }
                            else:
                                curr_bbox = current_text_block['bbox']
                                new_bbox = b['bbox']
                                v_gap = new_bbox[1] - curr_bbox[3]
                                h_overlap = not (new_bbox[2] < curr_bbox[0] or new_bbox[0] > curr_bbox[2])
                                
                                # STRICT ALIGNMENT CHECK:
                                # Only merge if:
                                # 1. Vertical gap is positive and small (0 <= v_gap < 25). 
                                #    (Negative gap means we jumped UP to a new column -> DO NOT MERGE)
                                # 2. Horizontal separation is small (overlap OR < 50px gap)
                                # 3. Left-Alignment is consistent (within 20px).
                                x_align_diff = abs(new_bbox[0] - curr_bbox[0])
                                
                                if 0 <= v_gap < 25 and (h_overlap or abs(new_bbox[0] - curr_bbox[0]) < 50) and x_align_diff < 20: 
                                    if current_text_block['content'] and b['content']:
                                        current_text_block['content'] += "\n" + b['content']
                                    elif b['content']:
                                        current_text_block['content'] = b['content']
                                    current_text_block['bbox'] = [min(curr_bbox[0], new_bbox[0]), min(curr_bbox[1], new_bbox[1]), max(curr_bbox[2], new_bbox[2]), max(curr_bbox[3], new_bbox[3])]
                                    current_text_block['sub_blocks'].append(b)
                                else:
                                    merged_blocks.append(current_text_block)
                                    current_text_block = { "type": "combined_text", "content": b['content'], "bbox": b['bbox'], "sub_blocks": [b] }
                        else:
                            if current_text_block:
                                merged_blocks.append(current_text_block)
                                current_text_block = None
                            merged_blocks.append(b)
                    
                    if current_text_block:
                        merged_blocks.append(current_text_block)

                    page_data["blocks"] = merged_blocks
                    page_data["full_markdown"] = "\n\n".join(accumulated_md)

                    # --- INTELLIGENT DUAL-AXIS GRID SNAPPING ---
                    # 1. Row Snapping (Y-Axis)
                    if page_data["blocks"]:
                        page_data["blocks"].sort(key=lambda b: b['bbox'][1]) 
                        current_line_y = page_data["blocks"][0]['bbox'][1]
                        y_threshold = 18 # Increased for better capture
                        for block in page_data["blocks"]:
                            if abs(block['bbox'][1] - current_line_y) < y_threshold:
                                block['bbox'][1] = current_line_y
                            else:
                                current_line_y = block['bbox'][1]
                        
                        # 2. Column Snapping (X-Axis)
                        # Identify dominant vertical "lanes"
                        page_data["blocks"].sort(key=lambda b: b['bbox'][0])
                        if page_data["blocks"]:
                            current_lane_x = page_data["blocks"][0]['bbox'][0]
                            x_threshold = 30 # Pixels (Tuned for table columns)
                            for block in page_data["blocks"]:
                                if abs(block['bbox'][0] - current_lane_x) < x_threshold:
                                    block['bbox'][0] = current_lane_x
                                else:
                                    current_lane_x = block['bbox'][0]
                        
                        # Final sort: Reading order (Top-to-Bottom, Left-to-Right)
                        page_data["blocks"].sort(key=lambda b: (b['bbox'][1], b['bbox'][0]))

                    document_content.append(page_data)

                except Exception as e:
                    import traceback
                    print(f"Error processing page {page_abs_idx+1}: {e}")
                    traceback.print_exc()
                    document_content.append({"page": page_abs_idx+1, "blocks": [], "error": str(e)})
            
            # End of batch cleanup
            print(f"--- Cleaning up batch {start_idx}-{end_idx} ---")
            del batch_images
            gc.collect() 
            # if torch.cuda.is_available(): torch.cuda.empty_cache() # Optional if using GPU
            
        page_images = [p.get("image", "") for p in document_content]
        return {
            "status": "success", 
            "data": document_content,
            "pageImages": page_images
        }
