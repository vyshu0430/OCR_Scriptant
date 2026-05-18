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
        
        # --- API KEYS (Loaded from .env) ---
        self.openai_key = os.getenv("OPENAI_API_KEY")
        self.groq_key = os.getenv("GROQ_API_KEY")
        self.gemini_key = os.getenv("GEMINI_API_KEY")
        
        # --- HANDWRITING & MOONDREAM PROMPT ---
        self.SIMPLE_PROMPT = (
            "TRANSCRIBE: Read everything in the image and output the raw text accurately.\n"
            "STRICT: No descriptions. No metadata. Output ONLY the transcribed content."
        )
        
        # --- MATH & FORMULA PROMPT (For high-fidelity spatial extraction) ---
        self.MATH_PROMPT = (
            "You are a professional document digitizer. "
            "Your task is to extract all fields from the image with their exact spatial coordinates.\n"
            "If this is an ID card or structured form:\n"
            "RETURN A JSON ARRAY of blocks. Each block MUST have: \n"
            "- 'type': 'text' or 'formula'\n"
            "- 'content': The exact text content\n"
            "- 'bbox': [ymin, xmin, ymax, xmax] as percentages (0-1000)\n\n"
            "OUTPUT ONLY THE RAW JSON ARRAY. No conversational text."
        )
        
        if self.gemini_key:
            print("VLM Engine: Gemini API enabled (Best for Scientific Formulas)")
        elif self.groq_key:
            print("VLM Engine: Groq API enabled (High-speed Vision)")
        elif self.openai_key:
            print("VLM Engine: OpenAI API enabled")
        else:
            print(f"VLM Engine: Using Local Ollama Model ({self.model_id})")

    def analyze_image(self, image, prompt: str = "caption en", raw_prompt: bool = False) -> str:
        if raw_prompt:
            combined_prompt = prompt
        else:
            vlm_prompt = self.SIMPLE_PROMPT if self.model_id == "moondream" else self.MATH_PROMPT
            combined_prompt = f"{vlm_prompt}\n\nUSER REQUEST: {prompt}" if prompt else vlm_prompt
        
        # 1. Try Groq (Production Model)
        if self.groq_key:
            res = self._analyze_groq(image, combined_prompt, raw_prompt=raw_prompt)
            if "Error" not in res: return res
            print(f"  -> [GROQ FAILED] Falling back to Gemini... Error: {res}")
            
        # 2. Try Gemini (Fallback)
        if self.gemini_key:
            res = self._analyze_gemini(image, combined_prompt, raw_prompt=raw_prompt)
            if "Error" not in res: return res
            print(f"  -> [GEMINI FAILED] Falling back to OpenAI... Error: {res}")
            
        # 3. Try OpenAI
        if self.openai_key:
            return self._analyze_openai(image, combined_prompt, raw_prompt=raw_prompt)
            
        return self._analyze_ollama(image, combined_prompt, raw_prompt=raw_prompt)
        
 
    def _analyze_gemini(self, image, prompt, raw_prompt=False) -> str:
        """Analyze image using Google Gemini (Best for Scientific Vision)"""
        try:
            import google.generativeai as genai
            print("  -> [GEMINI] Processing image...")
            genai.configure(api_key=self.gemini_key)
            model = genai.GenerativeModel('gemini-1.5-flash-latest')
            
            if not isinstance(image, Image.Image):
                image = Image.fromarray(image)
            
            if raw_prompt:
                response = model.generate_content([prompt, image])
            else:
                # Specialized math prompt reinforcement
                math_instruction = "IMPORTANT: Extract all formulas into LaTeX using $$...$$. Preserve integrals and special characters with 100% precision."
                response = model.generate_content([f"{math_instruction}\n\n{prompt}", image])
            return response.text
        except ImportError:
            return "[Gemini Error]: google-generativeai not installed. Run 'pip install google-generativeai'"
        except Exception as e:
            print(f"  -> [GEMINI ERROR]: {e}")
            return f"[Gemini Error]: {str(e)}"
 
    def _analyze_groq(self, image, prompt, raw_prompt=False) -> str:
        """Analyze image using Groq (Llama-3.2-Vision)"""
        print("  -> [GROQ] Processing image...")
        if not isinstance(image, Image.Image):
            image = Image.fromarray(image)
        
        buffered = io.BytesIO()
        image.save(buffered, format="JPEG")
        img_b64 = base64.b64encode(buffered.getvalue()).decode("utf-8")
 
        headers = {
            "Authorization": f"Bearer {self.groq_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": "llama-3.2-90b-vision",
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{img_b64}"}}
                    ]
                }
            ],
            "temperature": 0.1,
            "max_tokens": 1024
        }
        
        try:
            response = requests.post("https://api.groq.com/openai/v1/chat/completions", headers=headers, json=payload)
            if response.status_code == 200:
                return response.json()['choices'][0]['message']['content']
            return f"[Groq Error {response.status_code}]: {response.text}"
        except Exception as e:
            print(f"  -> [GROQ ERROR]: {e}")
            return f"[Groq Error]: {str(e)}"
 
    def _analyze_openai(self, image, prompt, raw_prompt=False) -> str:
        if not isinstance(image, Image.Image):
            image = Image.fromarray(image)
        
        buffered = io.BytesIO()
        image.save(buffered, format="JPEG")
        img_b64 = base64.b64encode(buffered.getvalue()).decode("utf-8")
        
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.openai_key}"
        }
        
        messages = [
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{img_b64}"}}
                ]
            }
        ]
        if not raw_prompt:
            messages.insert(0, {
                "role": "system",
                "content": self.MATH_PROMPT
            })
            
        payload = {
            "model": "gpt-4o",
            "messages": messages,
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
 
    def _analyze_ollama(self, image, prompt, raw_prompt=False) -> str:
        if not isinstance(image, Image.Image):
            image = Image.fromarray(image)
        
        buffered = io.BytesIO()
        image.save(buffered, format="JPEG")
        img_b64 = base64.b64encode(buffered.getvalue()).decode("utf-8")
 
        try:
            full_prompt = prompt if raw_prompt else f"{self.MATH_PROMPT}\n\nUSER REQUEST: {prompt}"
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
