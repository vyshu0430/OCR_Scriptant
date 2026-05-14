import requests
import json
from PIL import Image
import numpy as np
import torch
import cv2

class OllamaMathFixer:
    def __init__(self, model_id="qwen2.5vl:7b"):
        self.model_id = model_id
        self.ollama_url = "http://localhost:11434/api/generate"

    def fix_latex(self, broken_latex: str) -> str:
        """
        Sends broken LaTeX to Ollama for cleanup and semantic correction.
        """
        if not broken_latex or len(broken_latex) < 5:
            return broken_latex

        prompt = f"""
        You are a LaTeX expert.
        Fix the following LaTeX math extracted via OCR. 
        Correct any broken tokens, missing braces, or semantic errors (like repeated primes or misaligned symbols).
        Keep it concise.
        Do NOT add explanations.
        Return ONLY valid LaTeX starting with $ or $$ if appropriate, or just the raw command.

        Broken LaTeX:
        {broken_latex}
        """

        try:
            payload = {
                "model": self.model_id,
                "prompt": prompt,
                "stream": False,
                "options": {"temperature": 0.0}
            }
            response = requests.post(self.ollama_url, json=payload, timeout=30)
            if response.status_code == 200:
                fixed = response.json().get("response", "").strip()
                # Remove markdown wrapping if the model added it
                fixed = fixed.replace("```latex", "").replace("```", "").strip()
                return fixed
            return broken_latex
        except Exception as e:
            print(f"Ollama LaTeX Fixer failed: {e}")
            return broken_latex

class NougatRecognizer:
    # ... (rest of NougatRecognizer remains same)
    def __init__(self):
        self.model = None
        self.processor = None
        self.device = "cuda" if torch.cuda.is_available() else "cpu"

    def _load_model(self):
        if self.model is None:
            try:
                print("Loading Meta Nougat (Advanced Math)...")
                from transformers import NougatProcessor, VisionEncoderDecoderModel
                self.processor = NougatProcessor.from_pretrained("facebook/nougat-base")
                self.model = VisionEncoderDecoderModel.from_pretrained("facebook/nougat-base").to(self.device)
                print("Nougat Ready.")
            except Exception as e:
                print(f"Failed to load Nougat: {e}")

    def predict(self, image_crop):
        try:
            self._load_model()
            if self.model is None: return ""

            if isinstance(image_crop, np.ndarray):
                image = Image.fromarray(cv2.cvtColor(image_crop, cv2.COLOR_BGR2RGB))
            else:
                image = image_crop

            pixel_values = self.processor(image, return_tensors="pt").pixel_values.to(self.device)
            
            with torch.no_grad():
                outputs = self.model.generate(
                    pixel_values,
                    min_length=1,
                    max_new_tokens=256,
                    bad_words_ids=[[self.processor.tokenizer.unk_token_id]],
                )
            
            sequence = self.processor.batch_decode(outputs, skip_special_tokens=True)[0]
            sequence = self.processor.post_process_generation(sequence)
            return sequence
        except Exception as e:
            print(f"Nougat OCR failed: {e}")
            return ""

class MathRecognizer:
    def __init__(self):
        self.pix2tex = None
        self.nougat = NougatRecognizer()
        self.fixer = OllamaMathFixer()

    def _load_pix2tex(self):
        if self.pix2tex is None:
            try:
                print("Loading Math AI (LatexOCR)...")
                from pix2tex.cli import LatexOCR
                self.pix2tex = LatexOCR()
                print("Math AI Ready.")
            except Exception as e:
                print(f"Failed to load Pix2Tex: {e}")

    def _is_complex_region(self, image_crop):
        if isinstance(image_crop, np.ndarray):
             h, w = image_crop.shape[:2]
        else:
             w, h = image_crop.size
        return h > 100

    def predict(self, image_crop):
        """
        Orchestration:
        1. OCR (Nougat or Pix2Tex)
        2. Post-Process (Ollama Fixer for cleaning)
        """
        res = ""
        try:
            # 1. Primary Extraction
            if self._is_complex_region(image_crop):
                print("Complex math detected. Routing to Nougat...")
                res = self.nougat.predict(image_crop)
            else:
                self._load_pix2tex()
                if isinstance(image_crop, np.ndarray):
                    img_pil = Image.fromarray(cv2.cvtColor(image_crop, cv2.COLOR_BGR2RGB))
                else:
                    img_pil = image_crop
                res = self.pix2tex(img_pil)

            # 2. Hybrid Check: If Pix2Tex looks like garbage, retry with Nougat
            if not res or (len(res) > 80 and "array" in res):
                print("Primary OCR unstable. Attempting Nougat Fallback...")
                alt_res = self.nougat.predict(image_crop)
                if len(alt_res) > len(res): res = alt_res

            # 3. CRITICAL: OLLAMA FIX-UP
            # Only fix if the result looks sufficiently complex/broken
            if res and (len(res) > 20 or "^" in res or "\\" in res):
                print(f"Calling Ollama (qwen2.5vl) to clean LaTeX...")
                res = self.fixer.fix_latex(res)

            return res
        except Exception as e:
            print(f"Math OCR orchestration failed: {e}")
            return res
