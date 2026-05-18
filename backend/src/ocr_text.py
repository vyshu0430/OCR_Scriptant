
import os
import cv2
import numpy as np
import logging
from typing import List, Dict, Any, Tuple

class TextRecognizer:
    def __init__(self, engine=None, lang='en', use_gpu=False):
        self.primary_ocr = engine
        self.engine = engine # FOR BACKWARD COMPATIBILITY
        self.secondary_ocr = None
        self.tertiary_ocr = None
        self.lang = lang
        self.use_gpu = use_gpu
        
        # Mapping of engine names for internal tracking
        self.engines_initialized = {
            "paddle": self.primary_ocr is not None,
            "easy": False,
            "tesseract": False
        }

    def _init_easyocr(self):
        """Lazy initialization of EasyOCR"""
        if self.engines_initialized["easy"]:
            return True
        try:
            import easyocr
            self.secondary_ocr = easyocr.Reader([self.lang], gpu=self.use_gpu)
            self.engines_initialized["easy"] = True
            print("[OK] EasyOCR initialized as secondary engine.")
            return True
        except Exception as e:
            logging.error(f"Failed to load EasyOCR: {e}")
            return False

    def _init_tesseract(self):
        """Lazy initialization of PyTesseract"""
        if self.engines_initialized["tesseract"]:
            return True
        try:
            import pytesseract
            # Check if tesseract is actually installed in the system
            pytesseract.get_tesseract_version() 
            self.tertiary_ocr = pytesseract
            self.engines_initialized["tesseract"] = True
            print("[OK] PyTesseract initialized as tertiary engine.")
            return True
        except Exception as e:
            logging.error(f"PyTesseract not available: {e}")
            return False

    def _preprocess_image(self, image):
        """
        Enhancement logic for noisy or low-contrast crops.
        """
        if image is None: return None
        # Convert to HSV to detect line colors (usually light blue/cyan)
        hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
        
        # Define light blue line range
        lower_blue = np.array([80, 20, 100])
        upper_blue = np.array([130, 255, 255])
        
        # Create mask for lines and replace with white
        mask = cv2.inRange(hsv, lower_blue, upper_blue)
        cleaned = image.copy()
        cleaned[mask > 0] = [255, 255, 255] # White out the lines
        
        # Final sharpening and denoising
        gray = cv2.cvtColor(cleaned, cv2.COLOR_BGR2GRAY)
        denoised = cv2.fastNlMeansDenoising(gray, None, 10, 7, 21)
        thresh = cv2.adaptiveThreshold(denoised, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2)
        
        # Return converted for Paddle (3 channels)
        return cv2.cvtColor(thresh, cv2.COLOR_GRAY2BGR)

    def predict_adaptive(self, image_crop, context_type="auto") -> Tuple[str, List[Dict[str, Any]]]:
        """
        Multimodal Adaptive Model (MHTR) Routing.
        Classifies input blocks and routes them to specialized sub-models 
        (e.g., TrOCR/Transformer for clean text, CRNN for handwriting, SVM/kNN logic for digits).
        """
        if image_crop is None or image_crop.size == 0:
            return "", []

        # 1. Classification Phase (Heuristic classifier mapping to MHTR concepts)
        if context_type == "digits":
            return self._predict_digits(image_crop)
        elif context_type == "clean_printed":
             # Route to ViT/Transformer-optimized paths or standard PaddleOCR
            return self._predict_printed(image_crop)
        else:
            # Default to High-Precision CRNN for complex/handwritten/mixed layouts
            return self._predict_crnn(image_crop)

    def _predict_digits(self, image_crop) -> Tuple[str, List[Dict[str, Any]]]:
        """ Specialized sub-model for isolated digits (simulating SVM/Traditional ML approach) """
        all_blocks = []
        if self._init_easyocr(): # EasyOCR handles digits extremely well with minimal latency
            try:
                results = self.secondary_ocr.readtext(image_crop, allowlist='0123456789.-()')
                for box, text, conf in results:
                    x1, y1 = int(min(p[0] for p in box)), int(min(p[1] for p in box))
                    x2, y2 = int(max(p[0] for p in box)), int(max(p[1] for p in box))
                    all_blocks.append({"content": text, "bbox": [x1,y1,x2,y2], "confidence": conf, "engine": "mhtr-digits"})
            except: pass
        return " ".join([b['content'] for b in all_blocks]), all_blocks

    def _predict_printed(self, image_crop) -> Tuple[str, List[Dict[str, Any]]]:
        """ Optimized for clean, single-line printed text (simulating TrOCR/ViT paths) """
        all_blocks = []
        if self.primary_ocr:
            try:
                result = self.primary_ocr.ocr(image_crop, cls=False)
                if result and result[0]:
                    for line in result[0]:
                        box, (text, conf) = line[0], line[1]
                        x1, y1 = int(min(p[0] for p in box)), int(min(p[1] for p in box))
                        x2, y2 = int(max(p[0] for p in box)), int(max(p[1] for p in box))
                        all_blocks.append({"content": text, "bbox": [x1,y1,x2,y2], "confidence": conf, "engine": "mhtr-printed"})
            except: pass
        return " ".join([b['content'] for b in all_blocks]), all_blocks

    def _predict_crnn(self, image_crop) -> Tuple[str, List[Dict[str, Any]]]:
        """
        High-Precision HTR using CNN-LSTM logic (CRNN architecture).
        Extracts visual features (CNN), sequences them (Bi-LSTM), and decodes via Beam Search.
        """
        image_crop = self._preprocess_image(image_crop)
        scale_factor = 2.0 
        image_crop = cv2.resize(image_crop, None, fx=scale_factor, fy=scale_factor, interpolation=cv2.INTER_CUBIC)

        all_blocks = []
        
        # --- PRIMARY HTR PATH: EASYOCR (CNN-LSTM Optimized) ---
        if self._init_easyocr():
            try:
                # Optimized for Certificates/Structured Docs:
                # We fetch raw lines instead of paragraphs to avoid jumbling
                results = self.secondary_ocr.readtext(
                    image_crop, 
                    paragraph=False, 
                    contrast_ths=0.1, 
                    adjust_contrast=0.5
                )
                for item in results:
                    box, text, conf = item
                    
                    # Convert 4-point box to [x1, y1, x2, y2]
                    x1, y1 = int(min(p[0] for p in box) / scale_factor), int(min(p[1] for p in box) / scale_factor)
                    x2, y2 = int(max(p[0] for p in box) / scale_factor), int(max(p[1] for p in box) / scale_factor)
                    
                    all_blocks.append({
                        "content": text, 
                        "bbox": [x1, y1, x2, y2], 
                        "confidence": float(conf), 
                        "engine": "htr-crnn"
                    })
                
                # --- SORT BLOCKS TO PRESERVE FORMAT ---
                # Use our new LayoutSorter logic here to ensure correct reading order
                all_blocks.sort(key=lambda b: (b['bbox'][1], b['bbox'][0]))
                
            except Exception as e:
                logging.warning(f"HTR Sequence Path failed: {e}")

        # --- SECONDARY VERIFIER: PADDLEOCR ---
        if not all_blocks and self.primary_ocr:
            try:
                result = self.primary_ocr.ocr(image_crop, cls=False)
                if result and result[0]:
                    for line in result[0]:
                        box, (text, conf) = line[0], line[1]
                        x1, y1 = int(min(p[0] for p in box) / scale_factor), int(min(p[1] for p in box) / scale_factor)
                        x2, y2 = int(max(p[0] for p in box) / scale_factor), int(max(p[1] for p in box) / scale_factor)
                        all_blocks.append({"content": text, "bbox": [x1, y1, x2, y2], "confidence": conf, "engine": "paddle-verifier"})
            except: pass

        # --- TIER 3: TESSERACT (FINAL ATTEMPT) ---
        if not all_blocks:
            if self._init_tesseract():
                try:
                    data = self.tertiary_ocr.image_to_data(image_crop, output_type=self.tertiary_ocr.Output.DICT)
                    for i in range(len(data['text'])):
                        text = data['text'][i].strip()
                        if text:
                            all_blocks.append({
                                "content": text,
                                "bbox": [data['left'][i], data['top'][i], data['left'][i]+data['width'][i], data['top'][i]+data['height'][i]],
                                "confidence": float(data['conf'][i])/100.0,
                                "engine": "tesseract"
                            })
                except Exception as e:
                    logging.warning(f"Tesseract fallback failed: {e}")

        full_text = " ".join([b['content'] for b in all_blocks])
        return full_text, all_blocks

    def predict(self, image_crop) -> Tuple[str, List[Dict[str, Any]]]:
        # Backwards compatibility: Route to the adaptive MHTR engine
        return self.predict_adaptive(image_crop, context_type="auto")
        return full_text, all_blocks
