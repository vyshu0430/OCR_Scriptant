"""
ADVANCED DOCUMENT EXTRACTION PIPELINE 
Version: Digital-First 3.0
"""

import sys
import types
import os

# 1. SHIM (Crucial)
def apply_shim():
    if "langchain" not in sys.modules:
        lg = types.ModuleType("langchain")
        lg.__path__ = []
        sys.modules["langchain"] = lg
    if "langchain.docstore" not in sys.modules:
        ds = types.ModuleType("langchain.docstore")
        ds.__path__ = []
        sys.modules["langchain.docstore"] = ds
        sys.modules["langchain"].docstore = ds
    class Document:
        def __init__(self, page_content="", metadata=None):
            self.page_content = page_content
            self.metadata = metadata or {}
    if "langchain.docstore.document" not in sys.modules:
        dm = types.ModuleType("langchain.docstore.document")
        dm.Document = Document
        sys.modules["langchain.docstore.document"] = dm
        sys.modules["langchain.docstore"].document = dm
    if "langchain.text_splitter" not in sys.modules:
        ts = types.ModuleType("langchain.text_splitter")
        class RC:
            def __init__(self, **k): pass
            def split_text(self, t): return [t]
        ts.RecursiveCharacterTextSplitter = RC
        ts.CharacterTextSplitter = RC
        sys.modules["langchain.text_splitter"] = ts

apply_shim()
os.environ["DISABLE_MODEL_SOURCE_CHECK"] = "True"

import cv2
import numpy as np
import base64
import io
import re
import fitz # PyMuPDF
from PIL import Image
from typing import Dict, Any, List
import requests

try:
    from langdetect import detect
except:
    def detect(t): return "en"

if sys.platform == "win32":
    import codecs
    # Force UTF-8 for console consistency on Windows
    sys.stdout = codecs.getwriter("utf-8")(sys.stdout.detach())

class AdvancedPipeline:
    def __init__(self):
        print("🚀 Initializing Digital-First Advanced Pipeline...")
        self.ocr_engine = None
        self.layout_engine = None
        self.ollama_url = "http://localhost:11434/api/generate"
        self.has_ollama = self._check_ollama()
        self._init_ocr()

    def _check_ollama(self) -> bool:
        try:
            r = requests.get("http://localhost:11434/api/tags", timeout=1)
            return r.status_code == 200
        except: return False

    def _init_ocr(self):
        try:
            from doctr.models import ocr_predictor
            print("Loading DocTR (Handwriting-Capable) for vision fallback...")
            # Works best for complex layouts and varied handwriting
            self.ocr_engine = ocr_predictor(pretrained=True)
        except Exception as e:
            import traceback
            traceback.print_exc()
            print(f"⚠ DocTR failed to load. Error: {e}")
            self.ocr_engine = None

    def process(self, pdf_path: str) -> Dict[str, Any]:
        doc = fitz.open(pdf_path)
        pages_result = []
        
        for i, page in enumerate(doc):
            page_num = i + 1
            print(f"--- Processing Page {page_num} ---")
            
            # 1. Native Digital Extraction - GRANULAR SPANS
            blocks = []
            page_dict = page.get_text("dict")
            
            for b in page_dict["blocks"]:
                if b["type"] == 0: # Text
                    for line in b["lines"]:
                        line_text = ""
                        is_bold = False
                        for span in line["spans"]:
                            line_text += span["text"]
                            if "bold" in span["font"].lower() or span["flags"] & 2:
                                is_bold = True
                        
                        if line_text.strip():
                            blocks.append({
                                "type": "title" if is_bold and len(line_text) < 100 else "text",
                                "bbox": list(line["bbox"]),
                                "content": line_text.strip(),
                                "bold": is_bold
                            })
            
            # 2. Fallback: If page is empty (likely scanned), use OCR
            if not blocks:
                print("  💡 Page likely scanned. Using DocTR OCR...")
                # Matrix 2.0 for high fidelity recognition
                pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))
                img_pil = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
                img_cv = cv2.cvtColor(np.array(img_pil), cv2.COLOR_RGB2BGR)
                blocks = self._ocr_scanned_page(img_cv, pix.width, pix.height)
            
            # Final Cleaning & Lang
            full_text = " ".join([b.get('content', '') for b in blocks if b['type'] in ['text', 'title']])
            lang = "en"
            if len(full_text) > 20: 
                try: lang = detect(full_text[:300])
                except: pass
            
            # Prepare Page Image for Preview
            pix = page.get_pixmap(matrix=fitz.Matrix(1.5, 1.5))
            img_b64 = self._to_b64(Image.frombytes("RGB", [pix.width, pix.height], pix.samples))
            
            pages_result.append({
                "page": page_num,
                "width": page.rect.width,
                "height": page.rect.height,
                "image": img_b64,
                "language": lang,
                "blocks": blocks
            })
            
        doc.close()
        return {"pages": pages_result}

    def _ocr_scanned_page(self, img_cv, w, h):
        if not self.ocr_engine:
            return [{"type": "text", "bbox": [0,0,w,h], "content": "[OCR Not available]"}]
        
        try:
            img_rgb = cv2.cvtColor(img_cv, cv2.COLOR_BGR2RGB)
            result = self.ocr_engine([img_rgb])
            export = result.export()
            
            raw_lines = []
            possible_figures = []
            
            page_data = export['pages'][0]
            for block in page_data['blocks']:
                # Detect if this block looks like a figure instead of text
                # We do this by checking if it has multiple lines or high confidence text
                # Or just use DocTR's detected blocks as separate "snip" candidates
                
                block_lines = []
                for line in block['lines']:
                    text = " ".join([word['value'] for word in line['words']]).strip()
                    if not text or len(text) < 2: continue # Skip noise
                    
                    geom = line['geometry'] # [[x_min, y_min], [x_max, y_max]]
                    # Scale to pixmap units
                    x0, y0 = geom[0][0] * w, geom[0][1] * h
                    x1, y1 = geom[1][0] * w, geom[1][1] * h
                    block_lines.append({"bbox": [x0, y0, x1, y1], "content": text})
                
                if block_lines:
                    raw_lines.extend(block_lines)
                else:
                    # Potential logo/figure block detected by layout
                    b_geom = block['geometry']
                    x0, y0 = b_geom[0][0] * w, b_geom[0][1] * h
                    x1, y1 = b_geom[1][0] * w, b_geom[1][1] * h
                    # Only take snip if it's large enough but not the whole page
                    if 1000 < (x1-x0)*(y1-y0) < (w*h*0.8):
                        possible_figures.append([int(x0), int(y0), int(x1), int(y1)])

            if not raw_lines and not possible_figures: return []

            # Filter UI noise from text
            filtered = []
            for l in raw_lines:
                y_center = (l['bbox'][1] + l['bbox'][3]) / 2 / h
                # Focused content area (ignore very top/very bottom UI)
                if 0.15 < y_center < 0.85:
                    filtered.append(l)
            
            if not filtered and raw_lines: filtered = raw_lines

            # --- SMART LINE MERGER ---
            filtered.sort(key=lambda x: (x['bbox'][1] + x['bbox'][3]) / 2)
            
            merged_blocks = []
            if filtered:
                curr_group = [filtered[0]]
                for i in range(1, len(filtered)):
                    prev = curr_group[-1]
                    curr = filtered[i]
                    py = (prev['bbox'][1] + prev['bbox'][3]) / 2
                    cy = (curr['bbox'][1] + curr['bbox'][3]) / 2
                    h_avg = ((prev['bbox'][3] - prev['bbox'][1]) + (curr['bbox'][3] - curr['bbox'][1])) / 2
                    
                    if abs(py - cy) < h_avg * 0.5: curr_group.append(curr)
                    else:
                        merged_blocks.append(self._merge_line_group(curr_group))
                        curr_group = [curr]
                merged_blocks.append(self._merge_line_group(curr_group))

            # Final blocks collection
            final_blocks = []
            # 1. Add Merged Text
            for b in merged_blocks:
                bx = b['bbox']
                final_blocks.append({
                    "type": "text",
                    "bbox": [int(bx[0]/2), int(bx[1]/2), int(bx[2]/2), int(bx[3]/2)],
                    "content": b['content']
                })
            
            # 2. Add Figure Snips (Requested)
            for i, fb in enumerate(possible_figures):
                # Crop figure from image
                try:
                    # Clip coordinates
                    ix0, iy0, ix1, iy1 = max(0, fb[0]), max(0, fb[1]), min(w, fb[2]), min(h, fb[3])
                    crop = img_cv[iy0:iy1, ix0:ix1]
                    if crop.size > 0:
                        crop_pil = Image.fromarray(cv2.cvtColor(crop, cv2.COLOR_BGR2RGB))
                        buf = io.BytesIO()
                        crop_pil.save(buf, format="PNG")
                        img_b64 = f"data:image/png;base64,{base64.b64encode(buf.getvalue()).decode()}"
                        
                        final_blocks.append({
                            "type": "figure",
                            "bbox": [int(fb[0]/2), int(fb[1]/2), int(fb[2]/2), int(fb[3]/2)],
                            "image": img_b64,
                            "label": f"Snip {i+1}"
                        })
                except: pass

            return final_blocks
        except:
            import traceback
            traceback.print_exc()
            return []

    def _merge_line_group(self, group):
        group.sort(key=lambda x: x['bbox'][0])
        unique_fragments = []
        for i, f in enumerate(group):
            is_redundant = False
            for j, other in enumerate(group):
                if i != j and f['content'] in other['content'] and len(f['content']) < len(other['content']):
                    is_redundant = True
                    break
            if not is_redundant: unique_fragments.append(f)

        if not unique_fragments: unique_fragments = group
        x0 = min(f['bbox'][0] for f in unique_fragments)
        y0 = min(f['bbox'][1] for f in unique_fragments)
        x1 = max(f['bbox'][2] for f in unique_fragments)
        y1 = max(f['bbox'][3] for f in unique_fragments)
        combined_text = " ".join([f['content'] for f in unique_fragments])
        combined_text = " ".join(combined_text.split())
        return {"bbox": [x0, y0, x1, y1], "content": combined_text}

    def _to_b64(self, pil_img):
        buf = io.BytesIO()
        pil_img.save(buf, format="PNG")
        return f"data:image/png;base64,{base64.b64encode(buf.getvalue()).decode()}"
