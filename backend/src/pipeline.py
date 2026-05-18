import os
from typing import Dict, Any, List
import gc
import cv2
import numpy as np
import base64
import io
import json
from PIL import Image

from src.preprocessor import pdf_to_images, correct_orientation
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
        is_image_file = file_path.lower().endswith((".png", ".jpg", ".jpeg"))
        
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
            native_pdf = PdfNativeProcessor(
                text_recognizer=self.text_recognizer,
                vlm_engine=self.vlm_engine
            )
        
        # Process in batches
        for start_idx in range(0, total_pages, batch_size):
            end_idx = min(start_idx + batch_size, total_pages)
            batch_images = images[start_idx:end_idx]
            print(f"--- Processing Batch: Pages {start_idx+1} to {end_idx} (Total: {total_pages}) ---")
            
            for i, image in enumerate(batch_images):
                page_abs_idx = start_idx + i
                try:
                    print(f"Processing page {page_abs_idx + 1}/{total_pages}")
                    
                    # --- AUTO ORIENTATION ---
                    image = correct_orientation(image)
                    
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
                    
                    # --- VISION-FIRST STRATEGY (FOR COMPLEX VISUALS) ---
                    # 1. Check if we should use Vision-First (Solution 4)
                    # Triggers for: Handwriting, ID Cards, Certificates, or very complex forms.
                    if self._should_use_vision_first(image, is_image_file=is_image_file):
                        print(f"[VISION-SPATIAL] Page {page_abs_idx+1}: Routing to VLM (Groq/Gemini)...")
                        
                        # Use Groq if available, otherwise Gemini
                        provider = "groq" if self.vlm_engine.groq_key else "gemini"
                        vlm_prompt = (
                            "You are a high-fidelity document digitizer. "
                            "Extract all text, handwriting, and equations from the image.\n\n"
                            "Format your response as a JSON array of objects. "
                            "Each object MUST contain EXACTLY these three keys and no others:\n"
                            "1. \"type\": a string that is either \"text\" (for headings, paragraphs, or lists) or \"formula\" (for LaTeX equations).\n"
                            "2. \"content\": a string containing the exact transcribed text or LaTeX formula of that block.\n"
                            "3. \"bbox\": a list of four integers/floats [ymin, xmin, ymax, xmax] representing coordinates in the image.\n\n"
                            "Example output format:\n"
                            "[\n"
                            "  {\"type\": \"text\", \"content\": \"We Start With Good\", \"bbox\": [100, 50, 200, 950]},\n"
                            "  {\"type\": \"text\", \"content\": \"Because all businesses should be doing something good.\", \"bbox\": [300, 50, 450, 950]}\n"
                            "]\n\n"
                            "CRITICAL: Output ONLY the valid JSON array inside a ```json ... ``` codeblock. No other commentary or extra keys."
                        )
                        full_page_content = self.vlm_engine.analyze_image(image, prompt=vlm_prompt, raw_prompt=True)
                        
                        # Parse the VLM's JSON response
                        blocks = []
                        try:
                            # Clean the output (remove markdown code blocks if present)
                            clean_json = full_page_content.strip()
                            if "```json" in clean_json:
                                clean_json = clean_json.split("```json")[1].split("```")[0].strip()
                            elif "```" in clean_json:
                                clean_json = clean_json.split("```")[1].split("```")[0].strip()
                            
                            # Find first [ and last ] to extract the JSON array safely
                            start_idx = clean_json.find('[')
                            end_idx = clean_json.rfind(']')
                            if start_idx != -1 and end_idx != -1:
                                clean_json = clean_json[start_idx:end_idx+1]
                            
                            vlm_blocks = []
                            try:
                                vlm_blocks = json.loads(clean_json)
                            except Exception as json_err:
                                print(f"  -> [JSON ERROR] Standard json.loads failed: {json_err}. Trying ast.literal_eval...")
                                import ast
                                vlm_blocks = ast.literal_eval(clean_json)
                                
                            for b in vlm_blocks:
                                # Standardize bbox format from different AI models
                                box = b.get('bbox', [0,0,0,0])
                                if len(box) == 4:
                                    ymin, xmin, ymax, xmax = box
                                    
                                    # Normalize box coordinates if they are floats (like 0.28, 0.63)
                                    # Since some models return floats (0 to 1.0) instead of 0 to 1000
                                    if any(isinstance(val, float) and val <= 1.0 for val in box):
                                        ymin, xmin, ymax, xmax = [int(val * 1000) for val in box]
                                        
                                    # Wide line-spanning coordinates for single-column vision layouts
                                    # This guarantees handwriting has full room to expand horizontally without wrapping.
                                    if b.get('type', 'text') in ['text', 'title', 'header']:
                                        xmin = 50
                                        xmax = 950
                                        
                                    # Map 0-1000 coordinates to actual pixel coordinates
                                    px_bbox = [
                                        (xmin / 1000) * image.width,
                                        (ymin / 1000) * image.height,
                                        (xmax / 1000) * image.width,
                                        (ymax / 1000) * image.height
                                    ]
                                    
                                    # Defensive extraction of block content (handles when VLM hallucinates incorrect keys)
                                    content = b.get('content', '')
                                    if not content:
                                        content = b.get('title') or b.get('formula') or b.get('text') or b.get('value') or ''
                                        
                                    if not isinstance(content, str):
                                        content = str(content)
                                        
                                    blocks.append({
                                        "type": b.get('type', 'text'),
                                        "content": content.strip(),
                                        "bbox": px_bbox,
                                        "engine": "vlm-spatial"
                                    })
                            print(f"  -> Successfully parsed {len(blocks)} spatial blocks from VLM.")
                        except Exception as e:
                            print(f"  -> [PARSE ERROR] VLM did not return valid JSON. Running robust regex/line fallback. Error: {e}")
                            
                            # Robust safety fallback: Extract content from dict-like string using regex, or split by line
                            clean_text = full_page_content.strip()
                            import re
                            # Try to extract content values from raw stringified dicts
                            contents = re.findall(r"(?:'content'|\"content\")\s*:\s*(['\"])(.*?)\1", clean_text)
                            if contents:
                                lines = [c[1] for c in contents if c[1].strip()]
                            else:
                                # Normal line splitting
                                lines = [line.strip() for line in clean_text.split('\n') if line.strip() and not line.strip().startswith('[') and not line.strip().startswith(']')]
                            
                            if not lines:
                                lines = [clean_text]
                                
                            num_lines = len(lines)
                            line_height = image.height / (num_lines + 2)
                            for idx, line_val in enumerate(lines):
                                ymin = int(((idx + 1) * line_height) / image.height * 1000)
                                ymax = int(((idx + 1.8) * line_height) / image.height * 1000)
                                xmin = 50
                                xmax = 950
                                
                                px_bbox = [
                                    (xmin / 1000) * image.width,
                                    (ymin / 1000) * image.height,
                                    (xmax / 1000) * image.width,
                                    (ymax / 1000) * image.height
                                ]
                                blocks.append({
                                    "type": "text",
                                    "content": line_val,
                                    "bbox": px_bbox,
                                    "engine": "vlm-line-fallback"
                                })

                        # Render for UI
                        buffered = io.BytesIO()
                        image.save(buffered, format="PNG")
                        img_base64 = base64.b64encode(buffered.getvalue()).decode('utf-8')

                        document_content.append({
                            "page": page_abs_idx + 1,
                            "image": f"data:image/png;base64,{img_base64}",
                            "width": image.width,
                            "height": image.height,
                            "blocks": blocks,
                            "full_markdown": full_page_content,
                            "strategy": "vision-spatial"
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

                    # --- NEW: SMART MATH BLOCK MERGING ---
                    # If nearby text blocks look like math, merge them to avoid fragmentation
                    layout = self._merge_fragmented_math(layout, image_cv)
                    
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
                    
                    # --- SMART LOGO SNIPPER (FALLBACK) ---
                    # If the image is a certificate, the logo is usually in the top corners or top-center.
                    # We'll look for non-text regions later if the layout engine finds nothing.

                    fig_count = 0
                    for j, block in enumerate(layout):
                        segment_image = block.crop_image(image_cv)
                        block_type = block.type
                        bbox = block.coordinates
                        
                        # --- 1. IMAGE/LOGO SNIPPING (HIGHEST PRIORITY) ---
                        if block_type in ["figure", "image", "logo"]:
                            print(f"DEBUG: Found {block_type} at {bbox}. Snipping...")
                            fig_buffered = io.BytesIO()
                            fig_pil = Image.fromarray(cv2.cvtColor(segment_image, cv2.COLOR_BGR2RGB))
                            fig_pil.save(fig_buffered, format="PNG")
                            fig_base64 = base64.b64encode(fig_buffered.getvalue()).decode('utf-8')
                            
                            # Run OCR to extract printed content from the image
                            extracted_text = ""
                            try:
                                if segment_image is not None and segment_image.size > 0:
                                    ocr_text, _ = self.text_recognizer.predict(segment_image)
                                    if ocr_text and ocr_text.strip():
                                        extracted_text = ocr_text.strip()
                            except Exception as ex:
                                print(f"Error running OCR on layout image/logo/figure: {ex}")

                            block_data = {
                                "type": "image",
                                "content": f"data:image/png;base64,{fig_base64}",
                                "bbox": bbox,
                                "engine": "layout-snipper"
                            }
                            if extracted_text:
                                block_data["extracted_text"] = extracted_text
                                block_data["description"] = f"Extracted Text: {extracted_text}"
                                
                            temp_blocks.append(block_data)
                            
                            label = f"Image ({block_type})"
                            if extracted_text:
                                accumulated_md.append(f"\n![{label}](data:image/png;base64,{fig_base64})\n\n> **Extracted Text from Image:** {extracted_text}\n")
                            else:
                                accumulated_md.append(f"\n![{label}](data:image/png;base64,{fig_base64})\n")
                            continue

                        # --- 2. MATH EXTRACTION ---
                        if block_type == "equation":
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

                        # --- 3. TEXT & TABLES ---
                        if block_type in ["text", "title", "list", "header", "footer", "paragraph", "caption", "reference"]:
                            # 1. Recognize Content
                            context_flag = "clean_printed" if block_type in ["title", "header"] else "auto"
                            block_text, block_bboxes = self.text_recognizer.predict_adaptive(segment_image, context_type=context_flag)
                            
                            if not block_text:
                                block_text, _ = self.text_recognizer.predict(segment_image)

                            # --- CRITICAL: MATH/HANDWRITING HEURISTIC CHECK ---
                            # If text contains math symbols, is math-heavy, or is handwritten, upgrade to VLM
                            math_triggers = ["∫", "Σ", "√", "∂", "±", "sin", "cos", "tan", "log", "dx", "dy", "d/dx", "λ", "θ", "π", "=", "Z ", " + c", "k =", "y =", "x ="]
                            
                            # Heuristic: If it has math symbols OR high symbol/number density OR looks handwritten
                            is_math_heavy = self._is_math_heavy(block_text)
                            has_triggers = any(t in block_text.lower() for t in math_triggers)
                            is_handwritten = self.text_recognizer.is_handwritten(segment_image) if hasattr(self.text_recognizer, "is_handwritten") else False
                            
                            # NEW: If the block is very short and has symbols, it's probably an equation
                            is_short_equation = len(block_text.strip()) < 100 and any(c in block_text for c in "+-*/=()[]{}")

                            if has_triggers or is_math_heavy or is_handwritten or is_short_equation:
                                print(f"🚀 [DEEP SCAN] High-Accuracy VLM triggered for block: '{block_text[:30]}...'")
                                formula_result = self.formula_extractor.extract_formula(segment_image, method="auto")
                                math_content = formula_result.get("latex", "")
                                
                                if math_content:
                                    temp_blocks.append({
                                        "type": "equation",
                                        "latex": math_content,
                                        "bbox": bbox
                                    })
                                    accumulated_md.append(f"\n$${math_content}$$\n")
                                    continue # Skip normal text adding

                            if block_text and len(block_text.strip()) > 0:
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
                            elif (bbox[2]-bbox[0]) > 40 and (bbox[3]-bbox[1]) > 40:
                                # FALLBACK: If it's a large block labeled as text but has NO text, snip it as an image
                                print(f"DEBUG: Empty text block at {bbox}. Snipping as image fallback...")
                                fig_buffered = io.BytesIO()
                                fig_pil = Image.fromarray(cv2.cvtColor(segment_image, cv2.COLOR_BGR2RGB))
                                fig_pil.save(fig_buffered, format="PNG")
                                fig_base64 = base64.b64encode(fig_buffered.getvalue()).decode('utf-8')
                                temp_blocks.append({
                                    "type": "image",
                                    "content": f"data:image/png;base64,{fig_base64}",
                                    "bbox": bbox,
                                    "engine": "fallback-snipper"
                                })
            
                                # --- TABLE HEURISTIC CHECK ---
                                table_keywords = ["REGD.NO", "NAME", "1Hr", "2Hr", "Total %", "Attendance", "S.No", "Date", "Description"]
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
                            
                            # Run OCR to extract printed content from the image
                            extracted_text = ""
                            try:
                                if segment_image is not None and segment_image.size > 0:
                                    ocr_text, _ = self.text_recognizer.predict(segment_image)
                                    if ocr_text and ocr_text.strip():
                                        extracted_text = ocr_text.strip()
                            except Exception as ex:
                                print(f"Error running OCR on layout figure block: {ex}")
                            
                            if extracted_text:
                                if description:
                                    description = f"Extracted Text: {extracted_text}\n\nDescription: {description}"
                                else:
                                    description = f"Extracted Text: {extracted_text}"

                            label = f"Fig {fig_count}: Image"
                            if description and len(description) > 5:
                                 label = f"Fig {fig_count}: {description[:40]}..." 
                            
                            temp_blocks.append({
                                "type": "image",
                                "bbox": bbox,
                                "content": f"data:image/png;base64,{crop_base64}",
                                "label": label,
                                "description": description,
                                "extracted_text": extracted_text
                            })
                            accumulated_md.append(f"\n![{label}](data:image/png;base64,{crop_base64})\n\n> {description}\n")

                    # --- 3. SEMANTIC REFINEMENT & MERGING ---
                    # Instead of basic line merging, use the intelligent refiner
                    page_data["blocks"] = self._refine_and_merge_blocks(temp_blocks)
                    # --- SMART FORMAT RECONSTRUCTION ---
                    if page_data["blocks"]:
                        # 1. Row Snapping (Y-Axis)
                        page_data["blocks"].sort(key=lambda b: b['bbox'][1]) 
                        current_line_y = page_data["blocks"][0]['bbox'][1]
                        y_threshold = 20 # Group into lines
                        for block in page_data["blocks"]:
                            if abs(block['bbox'][1] - current_line_y) < y_threshold:
                                block['bbox'][1] = current_line_y
                            else:
                                current_line_y = block['bbox'][1]
                        
                        # 2. Column Snapping (X-Axis)
                        # Identify dominant vertical "lanes"
                        page_data["blocks"].sort(key=lambda b: b['bbox'][0])
                        current_lane_x = page_data["blocks"][0]['bbox'][0]
                        x_threshold = 40 # Pixels
                        for block in page_data["blocks"]:
                            if abs(block['bbox'][0] - current_lane_x) < x_threshold:
                                block['bbox'][0] = current_lane_x
                            else:
                                current_lane_x = block['bbox'][0]
                        
                        # 3. Final sort: Reading order (Top-to-Bottom, Left-to-Right)
                        page_data["blocks"].sort(key=lambda b: (b['bbox'][1], b['bbox'][0]))

                        # --- REBUILD MARKDOWN FROM SORTED BLOCKS ---
                        # This is the ONLY way to ensure Markdown follows the final visual order
                        final_md_lines = []
                        if page_data["blocks"]:
                            current_y = page_data["blocks"][0]['bbox'][1]
                            line_items = []
                            
                            for block in page_data["blocks"]:
                                if block['bbox'][1] != current_y:
                                    # Finish previous line
                                    line_items.sort(key=lambda x: x['bbox'][0])
                                    line_text = " ".join([it.get('content', it.get('latex', '')) for it in line_items if 'content' in it or 'latex' in it])
                                    
                                    # Add any images in this line
                                    for it in line_items:
                                        if it['type'] in ['image', 'figure']:
                                            line_text += f" ![Logo]({it.get('image', it.get('content', ''))})"
                                            
                                    if line_text.strip(): final_md_lines.append(line_text)
                                    line_items = [block]
                                    current_y = block['bbox'][1]
                                else:
                                    line_items.append(block)
                            
                            # Final line
                            line_items.sort(key=lambda x: x['bbox'][0])
                            line_text = " ".join([it.get('content', it.get('latex', '')) for it in line_items if 'content' in it or 'latex' in it])
                            for it in line_items:
                                if it['type'] in ['image', 'figure']:
                                    line_text += f" ![Logo]({it.get('image', it.get('content', ''))})"
                            if line_text.strip(): final_md_lines.append(line_text)
                        
                        page_data["full_markdown"] = "\n\n".join(final_md_lines)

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

    def _should_use_vision_first(self, image, is_image_file=False):
        """
        Determines if we should skip standard OCR and use VLM for the whole page.
        Triggers for: Handwriting, ID Cards, Certificates, or very complex forms.
        """
        # If it's a direct image file upload, always use the VLM to ensure perfect extraction
        if is_image_file:
            print("  -> [PIPELINE] Uploaded file is a direct image. Using VLM Vision-First path for perfect extraction.")
            return True

        # Convert to CV2 for analysis
        image_cv = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
        
        # 1. Check for Photo (High indicator for ID cards/Passports)
        gray = cv2.cvtColor(image_cv, cv2.COLOR_BGR2GRAY)
        face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        faces = face_cascade.detectMultiScale(gray, 1.1, 4)
        if len(faces) > 0:
            print("  -> [DETECTOR] Photo detected. Switching to Vision-First ID Mode.")
            return True
            
        # 2. Heuristic check for potential handwriting or scanned handwritten pages:
        # If the page has high contour complexity and we have Groq/Gemini enabled,
        # we can route scanned/complex documents to VLM for perfect extraction.
        contours, _ = cv2.findContours(cv2.Canny(gray, 50, 150), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        if len(contours) > 800 and (self.vlm_engine.groq_key or self.vlm_engine.gemini_key):
            print(f"  -> [DETECTOR] High visual complexity ({len(contours)} contours) detected. Routing to VLM.")
            return True

        return False

    def _refine_and_merge_blocks(self, blocks):
        """
        Implements Semantic Text Grouping (Solution 1 & 6).
        Merges fragmented boxes into clean lines and paragraphs.
        """
        if not blocks: return []
        
        # 1. Separate by type
        text_blocks = [b for b in blocks if b['type'] in ['text', 'title', 'header', 'footer', 'combined_text']]
        other_blocks = [b for b in blocks if b['type'] not in ['text', 'title', 'header', 'footer', 'combined_text']]
        
        if not text_blocks: return blocks
        
        # 2. Sort by Y then X
        text_blocks.sort(key=lambda b: (b['bbox'][1], b['bbox'][0]))
        
        merged_text = []
        if text_blocks:
            curr = text_blocks[0]
            for next_b in text_blocks[1:]:
                c_box = curr['bbox']
                n_box = next_b['bbox']
                
                # Check horizontal proximity (Line Merging)
                v_overlap = min(c_box[3], n_box[3]) - max(c_box[1], n_box[1])
                h_gap = n_box[0] - c_box[2]
                
                # If on same line (vertical overlap > 40% of height) and close horizontally (gap < 80px)
                height = c_box[3] - c_box[1]
                if v_overlap > (height * 0.4) and h_gap < 80:
                    # Merge into one line
                    new_bbox = [
                        min(c_box[0], n_box[0]),
                        min(c_box[1], n_box[1]),
                        max(c_box[2], n_box[2]),
                        max(c_box[3], n_box[3])
                    ]
                    # Cleanly space out content
                    sep = " " if not curr['content'].endswith("\n") else ""
                    curr['content'] += sep + next_b['content']
                    curr['bbox'] = new_bbox
                    curr['bold'] = curr.get('bold', False) or next_b.get('bold', False)
                
                # Check vertical proximity (Paragraph Merging)
                elif abs(n_box[0] - c_box[0]) < 30 and (n_box[1] - c_box[3]) < 20:
                    # Merge into paragraph
                    new_bbox = [
                        min(c_box[0], n_box[0]),
                        min(c_box[1], n_box[1]),
                        max(c_box[2], n_box[2]),
                        max(c_box[3], n_box[3])
                    ]
                    curr['content'] += "\n" + next_b['content']
                    curr['bbox'] = new_bbox
                else:
                    merged_text.append(curr)
                    curr = next_b
            merged_text.append(curr)
            
        # 3. Filter Noise (Tiny boxes in margins)
        final_text = []
        for b in merged_text:
            width = b['bbox'][2] - b['bbox'][0]
            height = b['bbox'][3] - b['bbox'][1]
            content = b.get('content', '').strip()
            
            # Keep if content is meaningful OR box is large
            if (len(content) > 1 and height > 5) or width > 50:
                final_text.append(b)
        
        return final_text + other_blocks

    def _merge_fragmented_math(self, layout, image_cv):
        """Merges vertically adjacent text blocks that likely belong to the same formula."""
        if not layout: return layout
        
        merged_layout = []
        i = 0
        while i < len(layout):
            curr = layout[i]
            
            # Only attempt merging for text-like blocks
            if curr.type not in ["text", "paragraph", "caption", "equation"]:
                merged_layout.append(curr)
                i += 1
                continue
                
            # Peek ahead to see if next blocks should be merged
            j = i + 1
            while j < len(layout):
                next_block = layout[j]
                if next_block.type not in ["text", "paragraph", "caption", "equation"]:
                    break
                
                # Check vertical distance (if blocks are very close, they might be one formula)
                curr_bbox = curr.coordinates # [x1, y1, x2, y2]
                next_bbox = next_block.coordinates
                
                v_dist = next_bbox[1] - curr_bbox[3]
                h_overlap = min(curr_bbox[2], next_bbox[2]) - max(curr_bbox[0], next_bbox[0])
                
                # If they are vertically close (< 20px) and have horizontal overlap
                if 0 <= v_dist < 20 and h_overlap > 0:
                    # Merge BBox
                    new_bbox = [
                        min(curr_bbox[0], next_bbox[0]),
                        min(curr_bbox[1], next_bbox[1]),
                        max(curr_bbox[2], next_bbox[2]),
                        max(curr_bbox[3], next_bbox[3])
                    ]
                    curr.coordinates = new_bbox
                    # If any part was an equation, the whole thing is an equation
                    if next_block.type == "equation": curr.type = "equation"
                    j += 1
                else:
                    break
            
            merged_layout.append(curr)
            i = j
            
        return merged_layout

    def _is_math_heavy(self, text: str) -> bool:
        if not text: return False
        math_symbols = set("∫Σ√∂±=<>≤≥≈≠αβγδλεθλμπ")
        symbol_count = sum(1 for char in text if char in math_symbols)
        return symbol_count > 0 or len([c for c in text if c.isdigit()]) / (len(text)+1) > 0.4
