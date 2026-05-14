import torch
import requests
import base64
import os
import io
from PIL import Image
import gc

class VLMEngine:
    def __init__(self, model_id="moondream"):
        self.model_id = model_id
        self.ollama_url = "http://localhost:11434/api/generate"
        self.openai_key = None # DISABLING OpenAI as requested. Using 100% Local VLM.
        
        # --- HANDWRITING & MOONDREAM PROMPT ---
        self.SIMPLE_PROMPT = (
            "TRANSCRIBE: Read everything in the image and output the raw text accurately.\n"
            "STRICT: No descriptions. No metadata. Output ONLY the transcribed content."
        )
        
        # --- MATH & FORMULA PROMPT (For larger models) ---
        self.MATH_PROMPT = (
            "CRITICAL: ANALYZE THE IMAGE COMPLETELY AND EXTRACT ALL FEATURES.\n"
            "1. IDENTIFY AND DESCRIBE ALL GEOMETRIC SHAPES, DIAGRAMS, OR DRAWINGS.\n"
            "2. EXTRACT ALL MATHEMATICAL FORMULAS AND TEXT EXACTLY AS SHOWN.\n"
            "OUTPUT FORMAT: Start with '### Extracted Content' for text/math."
        )
        
        if self.openai_key:
            print(f"VLM Engine configured for OpenAI (GPT-4o) for high-accuracy handwriting/vision.")
        else:
            print(f"VLM Engine configured for Ollama Model: {self.model_id} (LOCAL OFFLINE)")

    def analyze_image(self, image, prompt: str = "caption en") -> str:
        vlm_prompt = self.SIMPLE_PROMPT if self.model_id == "moondream" else self.MATH_PROMPT
        combined_prompt = f"{vlm_prompt}\n\nUSER REQUEST: {prompt}" if prompt else vlm_prompt
        
        if self.openai_key:
            return self._analyze_openai(image, combined_prompt)
        return self._analyze_ollama(image, combined_prompt)

    def _analyze_openai(self, image, prompt) -> str:
        if not isinstance(image, Image.Image):
            image = Image.fromarray(image)
        
        buffered = io.BytesIO()
        image.save(buffered, format="JPEG")
        img_b64 = base64.b64encode(buffered.getvalue()).decode("utf-8")
        
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.openai_key}"
        }
        
        payload = {
            "model": "gpt-4o",
            "messages": [
                {
                    "role": "system",
                    "content": self.MATH_PROMPT
                },
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{img_b64}"}}
                    ]
                }
            ],
            "max_tokens": 1024
        }
        
        try:
            response = requests.post("https://api.openai.com/v1/chat/completions", headers=headers, json=payload)
            if response.status_code == 200:
                result = response.json()
                return result['choices'][0]['message']['content']
            else:
                return f"[OpenAI Error {response.status_code}]: {response.text}"
        except Exception as e:
            return f"[OpenAI Connection Error]: {str(e)}"

    def _analyze_ollama(self, image, prompt) -> str:
        if not isinstance(image, Image.Image):
            image = Image.fromarray(image)
        
        buffered = io.BytesIO()
        image.save(buffered, format="JPEG")
        img_b64 = base64.b64encode(buffered.getvalue()).decode("utf-8")

        try:
            full_prompt = f"{self.MATH_PROMPT}\n\nUSER REQUEST: {prompt}"
            payload = {
                "model": self.model_id,
                "prompt": full_prompt,
                "images": [img_b64],
                "stream": False,
                "options": {"temperature": 0.0, "num_predict": 1024}
            }
            response = requests.post(self.ollama_url, json=payload, timeout=120)
            if response.status_code == 200:
                return response.json().get("response", "[Ollama: Empty Response]")
            return f"[Ollama Error {response.status_code}]: {response.text}"
        except Exception as e:
            return f"[Ollama Connection Error]: {str(e)}"

    def unload(self):
        gc.collect()
        if torch.cuda.is_available():
            torch.cuda.empty_cache()
        print("VLM Model Unloaded.")
