import sys
import os
import types

# Shim removed

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__))))

from src.layout import LayoutAnalyzer
from src.ocr_text import TextRecognizer
from src.ocr_math import MathRecognizer

def download_all_models():
    print("Starting model download for offline usage...")

    print("\n[1/3] Downloading PaddleOCR Layout/Structure models...")
    try:
        # Initializing the analyzer triggers download of structure models
        _ = LayoutAnalyzer()
        print("Layout models ready.")
    except Exception as e:
        print(f"Error downloading layout models: {e}")

    print("\n[2/3] Downloading PaddleOCR models...")
    try:
        # Initializing OCR triggers download
        _ = TextRecognizer(lang='en')
        print("PaddleOCR models ready.")
    except Exception as e:
        print(f"Error downloading OCR models: {e}")

    print("\n[3/3] Downloading Pix2Tex models...")
    try:
        # Initializing triggers download
        _ = MathRecognizer()
        print("Math OCR models ready.")
    except Exception as e:
        print(f"Error downloading Math OCR models: {e}")

    print("\n[4/4] Downloading PaliGemma VLM models (Large - ~6GB)...")
    try:
        from src.vlm_engine import VLMEngine
        vlm = VLMEngine()
        vlm.load_model()
        print("VLM models ready.")
    except Exception as e:
        print(f"Error downloading VLM models: {e}")

    print("\n[5/5] Downloading Microsoft Table Transformer (TATR) models...")
    try:
        from transformers import AutoProcessor, TableTransformerForObjectDetection
        tatr_models = [
            "microsoft/table-transformer-detection",
            "microsoft/table-transformer-structure-recognition"
        ]
        for m_name in tatr_models:
            print(f"Downloading {m_name} ...")
            AutoProcessor.from_pretrained(m_name)
            TableTransformerForObjectDetection.from_pretrained(m_name)
        print("Table Transformer models ready.")
    except Exception as e:
        print(f"Error downloading TATR models: {e}")

    print("\n[6/6] Downloading Meta Nougat models...")
    try:
        from huggingface_hub import snapshot_download
        print("Downloading Nougat weights...")
        snapshot_download(repo_id="facebook/nougat-base")
        print("Nougat models ready.")
    except Exception as e:
        print(f"Error downloading Nougat models: {e}")

    print("\nAll models checked/downloaded.")

if __name__ == "__main__":
    download_all_models()
