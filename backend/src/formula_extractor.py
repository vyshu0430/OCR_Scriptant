"""
Advanced Formula Extraction Module
Combines multiple state-of-the-art models for maximum accuracy:
1. Qwen2.5-VL (Vision-Language Model) - Primary
2. Nougat (Meta) - Fallback for complex equations
3. Pix2Tex - Fallback for simple formulas
4. MinerU's UniMERNet - Via MinerU pipeline
"""

import requests
import json
import base64
import io
from PIL import Image
import numpy as np
import cv2
import torch
from typing import Optional, Dict, Any


class AdvancedFormulaExtractor:
    """
    Multi-model formula extraction with intelligent fallback
    """
    
    def __init__(self):
        self.ollama_url = "http://localhost:11434/api/generate"
        self.qwen_model = "qwen2.5vl:7b"
        
        # Initialize VLM Engine for high-accuracy cloud fallback (Gemini/Groq)
        from src.vlm_engine import VLMEngine
        self.vlm_engine = VLMEngine()
        
        # Lazy loading for heavy models
        self.nougat_model = None
        self.nougat_processor = None
        self.pix2tex_model = None
        
        # Check Ollama availability
        self.ollama_available = self._check_ollama()
    
    def _check_ollama(self) -> bool:
        """Check if Ollama is running and Qwen is available"""
        try:
            response = requests.get("http://localhost:11434/api/tags", timeout=2)
            if response.status_code == 200:
                models = response.json().get("models", [])
                has_qwen = any("qwen" in m.get("name", "").lower() for m in models)
                if has_qwen:
                    print("[OK] Ollama + Qwen2.5-VL detected")
                    return True
                else:
                    print("[!] Ollama running but Qwen not found")
                    print("  Install with: ollama pull qwen2.5vl:7b")
                    return False
        except:
            print("[!] Ollama not running")
            print("  Start with: ollama serve")
            return False
    
    def extract_formula(
        self,
        image_crop: np.ndarray,
        method: str = "auto"
    ) -> Dict[str, Any]:
        """
        Extract formula from image using best available method
        
        Args:
            image_crop: Image containing formula (numpy array)
            method: Extraction method
                - "auto": Try all methods in order of accuracy
                - "qwen": Use Qwen2.5-VL only
                - "nougat": Use Nougat only
                - "pix2tex": Use Pix2Tex only
        
        Returns:
            {
                "latex": "extracted LaTeX code",
                "method": "method used",
                "confidence": 0.0-1.0,
                "success": True/False
            }
        """
        
        if method == "auto":
            # Try methods in order of accuracy
            # 0. High-Accuracy Cloud VLM (Gemini/Groq/OpenAI) if keys are present
            if self.vlm_engine.gemini_key or self.vlm_engine.groq_key or self.vlm_engine.openai_key:
                print(f"DEBUG: Using High-Accuracy VLM API for formula extraction...")
                latex = self.vlm_engine.analyze_image(image_crop, prompt="Extract the formula and convert it to LaTeX ONLY. Use $$ for display math.")
                if latex and not latex.startswith("["): # Check for errors
                    return {
                        "latex": self._clean_latex(latex),
                        "method": "vlm_api",
                        "confidence": 0.98,
                        "success": True
                    }

            # 1. Local Methods
            methods = ["qwen", "nougat", "pix2tex"]
            for m in methods:
                result = self._extract_with_method(image_crop, m)
                if result["success"] and result["latex"].strip():
                    return result
            
            # All methods failed
            return {
                "latex": "",
                "method": "none",
                "confidence": 0.0,
                "success": False,
                "error": "All extraction methods failed"
            }
        else:
            return self._extract_with_method(image_crop, method)
    
    def _extract_with_method(
        self,
        image_crop: np.ndarray,
        method: str
    ) -> Dict[str, Any]:
        """Extract using specific method"""
        
        if method == "qwen":
            return self._extract_with_qwen(image_crop)
        elif method == "nougat":
            return self._extract_with_nougat(image_crop)
        elif method == "pix2tex":
            return self._extract_with_pix2tex(image_crop)
        else:
            return {
                "latex": "",
                "method": method,
                "confidence": 0.0,
                "success": False,
                "error": f"Unknown method: {method}"
            }
    
    def _extract_with_qwen(self, image_crop: np.ndarray) -> Dict[str, Any]:
        """
        Extract formula using Qwen2.5-VL (Most Accurate)
        
        Qwen2.5-VL is a vision-language model that can:
        - Understand mathematical notation visually
        - Generate accurate LaTeX code
        - Handle complex multi-line equations
        - Understand context and semantics
        """
        
        if not self.ollama_available:
            return {
                "latex": "",
                "method": "qwen",
                "confidence": 0.0,
                "success": False,
                "error": "Ollama not available"
            }
        
        try:
            # Convert image to base64
            if isinstance(image_crop, np.ndarray):
                # Convert BGR to RGB
                image_rgb = cv2.cvtColor(image_crop, cv2.COLOR_BGR2RGB)
                pil_image = Image.fromarray(image_rgb)
            else:
                pil_image = image_crop
            
            # Encode to base64
            buffer = io.BytesIO()
            pil_image.save(buffer, format="PNG")
            image_b64 = base64.b64encode(buffer.getvalue()).decode()
            
            # Craft specialized prompt for formula extraction
            prompt = """You are a mathematical OCR expert. 

Analyze this image containing a mathematical formula or equation.

TASK: Extract the mathematical content and convert it to LaTeX code.

RULES:
1. Return ONLY the LaTeX code, nothing else
2. Use proper LaTeX syntax (e.g., \\frac{}{}, \\int, \\sum, etc.)
3. For inline formulas, wrap in $ ... $
4. For display formulas, wrap in $$ ... $$
5. Do NOT add explanations or descriptions
6. If you see subscripts/superscripts, use _ and ^ correctly
7. Preserve all mathematical symbols exactly

Example output format:
$$\\int_{0}^{\\infty} e^{-x^2} dx = \\frac{\\sqrt{\\pi}}{2}$$

Now extract the formula from the image:"""
            
            # Call Ollama API with vision
            payload = {
                "model": self.qwen_model,
                "prompt": prompt,
                "images": [image_b64],
                "stream": False,
                "options": {
                    "temperature": 0.1,  # Low temperature for accuracy
                    "top_p": 0.9
                }
            }
            
            response = requests.post(
                self.ollama_url,
                json=payload,
                timeout=60  # Formulas can take time
            )
            
            if response.status_code == 200:
                result = response.json()
                latex = result.get("response", "").strip()
                
                # Clean up response
                latex = self._clean_latex(latex)
                
                if latex:
                    return {
                        "latex": latex,
                        "method": "qwen",
                        "confidence": 0.9,  # Qwen is very accurate
                        "success": True
                    }
            
            return {
                "latex": "",
                "method": "qwen",
                "confidence": 0.0,
                "success": False,
                "error": f"API returned status {response.status_code}"
            }
            
        except Exception as e:
            print(f"Qwen extraction failed: {e}")
            return {
                "latex": "",
                "method": "qwen",
                "confidence": 0.0,
                "success": False,
                "error": str(e)
            }
    
    def _extract_with_nougat(self, image_crop: np.ndarray) -> Dict[str, Any]:
        """
        Extract formula using Nougat (Meta's Scientific OCR)
        
        Nougat is specialized for academic papers and can handle:
        - Complex mathematical notation
        - Multi-line equations
        - Scientific symbols
        """
        
        try:
            # Lazy load Nougat
            if self.nougat_model is None:
                print("Loading Nougat model (this may take a minute)...")
                from transformers import NougatProcessor, VisionEncoderDecoderModel
                
                self.nougat_processor = NougatProcessor.from_pretrained("facebook/nougat-base")
                device = "cuda" if torch.cuda.is_available() else "cpu"
                self.nougat_model = VisionEncoderDecoderModel.from_pretrained(
                    "facebook/nougat-base"
                ).to(device)
                print("✓ Nougat loaded")
            
            # Convert to PIL
            if isinstance(image_crop, np.ndarray):
                image_rgb = cv2.cvtColor(image_crop, cv2.COLOR_BGR2RGB)
                pil_image = Image.fromarray(image_rgb)
            else:
                pil_image = image_crop
            
            # Additional safety for Nougat configuration (fixes NoneType TypeError)
            try:
                if hasattr(self.nougat_processor, "image_processor"):
                    proc = self.nougat_processor.image_processor
                    if hasattr(proc, "do_crop_margin"):
                        proc.do_crop_margin = False
                    elif hasattr(proc, "config") and "do_crop_margin" in proc.config:
                        proc.config["do_crop_margin"] = False
            except: pass
            
            # Process
            device = "cuda" if torch.cuda.is_available() else "cpu"
            try:
                pixel_values = self.nougat_processor(
                    pil_image,
                    return_tensors="pt"
                ).pixel_values.to(device)
            except Exception as pe:
                print(f"Nougat processor failed: {pe}")
                return {"latex": "", "method": "nougat", "success": False, "error": str(pe)}
            
            # Generate
            with torch.no_grad():
                outputs = self.nougat_model.generate(
                    pixel_values,
                    max_length=512,
                    num_beams=4,
                    early_stopping=True
                )
            
            # Decode
            latex = self.nougat_processor.batch_decode(
                outputs,
                skip_special_tokens=True
            )[0]
            
            latex = self._clean_latex(latex)
            
            if latex:
                return {
                    "latex": latex,
                    "method": "nougat",
                    "confidence": 0.8,
                    "success": True
                }
            
            return {
                "latex": "",
                "method": "nougat",
                "confidence": 0.0,
                "success": False,
                "error": "Empty output"
            }
            
        except Exception as e:
            print(f"Nougat extraction failed: {e}")
            return {
                "latex": "",
                "method": "nougat",
                "confidence": 0.0,
                "success": False,
                "error": str(e)
            }
    
    def _extract_with_pix2tex(self, image_crop: np.ndarray) -> Dict[str, Any]:
        """
        Extract formula using Pix2Tex (Lightweight, fast)
        """
        
        try:
            # Lazy load Pix2Tex
            if self.pix2tex_model is None:
                try:
                    from pix2tex.cli import LatexOCR
                    print("Loading Pix2Tex model...")
                    self.pix2tex_model = LatexOCR()
                    print("✓ Pix2Tex loaded")
                except ImportError:
                    print("[!] Pix2Tex not installed. Use: pip install pix2tex")
                    return {"latex": "", "method": "pix2tex", "success": False, "error": "Module not found"}
            
            # Convert to PIL
            if isinstance(image_crop, np.ndarray):
                image_rgb = cv2.cvtColor(image_crop, cv2.COLOR_BGR2RGB)
                pil_image = Image.fromarray(image_rgb)
            else:
                pil_image = image_crop
            
            # Extract
            latex = self.pix2tex_model(pil_image)
            latex = self._clean_latex(latex)
            
            if latex:
                return {
                    "latex": latex,
                    "method": "pix2tex",
                    "confidence": 0.7,
                    "success": True
                }
            
            return {
                "latex": "",
                "method": "pix2tex",
                "confidence": 0.0,
                "success": False,
                "error": "Empty output"
            }
            
        except Exception as e:
            print(f"Pix2Tex extraction failed: {e}")
            return {
                "latex": "",
                "method": "pix2tex",
                "confidence": 0.0,
                "success": False,
                "error": str(e)
            }
    
    def _clean_latex(self, latex: str) -> str:
        """Clean and normalize LaTeX output"""
        if not latex:
            return ""
        
        # Remove markdown code blocks
        latex = latex.replace("```latex", "").replace("```", "")
        
        # Remove common prefixes/suffixes
        latex = latex.replace("LaTeX:", "").replace("Formula:", "")
        
        # Strip whitespace
        latex = latex.strip()
        
        # Ensure proper wrapping if not already wrapped
        if latex and not (latex.startswith("$") or latex.startswith("\\[")):
            # Check if it's a display formula (has newlines or is long)
            if "\n" in latex or len(latex) > 50:
                latex = f"$$\n{latex}\n$$"
            else:
                latex = f"${latex}$"
        
        return latex


# Convenience function
def extract_formula_from_image(
    image_crop: np.ndarray,
    method: str = "auto"
) -> str:
    """
    Quick formula extraction
    
    Example:
        latex = extract_formula_from_image(formula_crop, method="qwen")
        print(latex)  # $$\\int_{0}^{\\infty} e^{-x^2} dx$$
    """
    extractor = AdvancedFormulaExtractor()
    result = extractor.extract_formula(image_crop, method=method)
    return result.get("latex", "")
