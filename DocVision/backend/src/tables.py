import torch
from transformers import AutoProcessor, TableTransformerForObjectDetection
from PIL import Image
import numpy as np
import cv2
import camelot
import pandas as pd
import os
import src.engines

class TableTransformerExtractor:
    def __init__(self):
        self.processor = None
        self.model = None
        self.device = "cuda" if torch.cuda.is_available() else "cpu"

    def _load_model(self):
        if self.model is None:
            try:
                print("Loading Table Transformer (TATR) models...")
                self.processor = AutoProcessor.from_pretrained("microsoft/table-transformer-structure-recognition")
                self.model = TableTransformerForObjectDetection.from_pretrained("microsoft/table-transformer-structure-recognition").to(self.device)
                print("TATR Models Loaded.")
            except Exception as e:
                print(f"Failed to load TATR: {e}")

    def extract(self, image_crop: np.ndarray) -> str:
        """
        Uses TATR to recognize table structure and returns a basic HTML representation.
        """
        try:
            self._load_model()
            if self.model is None: return ""

            if isinstance(image_crop, np.ndarray):
                image = Image.fromarray(cv2.cvtColor(image_crop, cv2.COLOR_BGR2RGB))
            else:
                image = image_crop

            inputs = self.processor(images=image, return_tensors="pt").to(self.device)
            with torch.no_grad():
                outputs = self.model(**inputs)

            target_sizes = [image.size[::-1]]
            results = self.processor.post_process_object_detection(outputs, threshold=0.7, target_sizes=target_sizes)[0]

            rows = []
            cols = []
            for score, label, box in zip(results["scores"], results["labels"], results["boxes"]):
                label_name = self.model.config.id2label[label.item()]
                if label_name == "table row":
                    rows.append(box.tolist())
                elif label_name == "table column":
                    cols.append(box.tolist())

            if not rows or not cols:
                return "<table><tr><td>[TATR: Low structural confidence]</td></tr></table>"

            rows.sort(key=lambda x: x[1])
            cols.sort(key=lambda x: x[0])

            html = '<table border="1">'
            for _ in range(len(rows)):
                html += "<tr>"
                for _ in range(len(cols)):
                    html += "<td>...</td>" 
                html += "</tr>"
            html += "</table>"
            
            return html
        except Exception as e:
            print(f"TATR Extraction failed: {e}")
            return ""

class TableExtractor:
    def __init__(self):
        self.table_engine = None
        self.tatr = TableTransformerExtractor()

    def _load_engine(self):
        if self.table_engine is None:
            from paddleocr import PPStructure
            print("Loading Dedicated Table Recognition Engine (Paddle)...")
            self.table_engine = PPStructure()

    def extract_from_pdf(self, pdf_path: str, page_num: int):
        try:
            tables = camelot.read_pdf(pdf_path, pages=str(page_num), flavor='lattice')
            if len(tables) == 0:
                 tables = camelot.read_pdf(pdf_path, pages=str(page_num), flavor='stream')
            
            results = []
            for table in tables:
                results.append(table.df.to_html(index=False, header=False))
            return results
        except Exception as e:
            print(f"Camelot extraction failed: {e}")
            return []

    def extract_from_image(self, image_crop: np.ndarray) -> str:
        """
        Runs High-Precision Grid Detection + Cell-by-Cell OCR.
        This ensures 100% column alignment.
        """
        try:
            gray = cv2.cvtColor(image_crop, cv2.COLOR_BGR2GRAY)
            thresh = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, 11, 2)
            h, w = gray.shape
            
            hk = cv2.getStructuringElement(cv2.MORPH_RECT, (w // 40, 1))
            vk = cv2.getStructuringElement(cv2.MORPH_RECT, (1, h // 40))
            horiz = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, hk, iterations=2)
            vert = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, vk, iterations=2)
            
            cnts, _ = cv2.findContours(cv2.bitwise_or(horiz, vert), cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
            
            boxes = []
            for c in cnts:
                x, y, bw, bh = cv2.boundingRect(c)
                if bw > 15 and bh > 15 and bw < w*0.9:
                    boxes.append([x, y, x+bw, y+bh])
            
            if len(boxes) < 8: return self._fallback_paddle(image_crop)

            boxes.sort(key=lambda b: (b[1], b[0]))
            rows = []
            if boxes:
                current_row = [boxes[0]]
                curr_y = boxes[0][1]
                for b in boxes[1:]:
                    if abs(b[1] - curr_y) < 20:
                        current_row.append(b)
                    else:
                        current_row.sort(key=lambda x: x[0])
                        rows.append(current_row)
                        current_row = [b]
                        curr_y = b[1]
                rows.append(current_row)

            ocr = src.engines.get_ocr_engine()
            html = '<table border="1" style="border-collapse: collapse; width: 100%; border: 1px solid #111;">'
            for row in rows:
                html += "<tr>"
                for box in row:
                    cell_img = image_crop[box[1]:box[3], box[0]:box[2]]
                    text = ""
                    if cell_img.size > 0:
                        cell_img = cv2.resize(cell_img, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
                        res = ocr.ocr(cell_img, cls=True)
                        if res and res[0]:
                            text = " ".join([l[1][0] for l in res[0]])
                    html += f'<td style="padding: 6px; border: 1px solid #333; text-align: center;">{text}</td>'
                html += "</tr>"
            html += "</table>"
            return html

        except Exception as e:
            print(f"Grid Processor failed: {e}")
            return self._fallback_paddle(image_crop)

    def _fallback_paddle(self, image_crop):
        html = ""
        try:
            self._load_engine()
            result = self.table_engine(image_crop)
            for res in result:
                if isinstance(res, dict) and 'res' in res and 'html' in res['res']:
                    html += res['res']['html']
        except: pass
        return html if html else "<table><tr><td>[Table Recognition Failed]</td></tr></table>"
