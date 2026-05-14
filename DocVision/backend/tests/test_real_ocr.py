from src.ocr_text import TextRecognizer
from src.preprocessor import pdf_to_images
import numpy as np
import cv2
import os

def test_real_doc():
    pdf_path = 'temp_M_Resume.pdf'
    if not os.path.exists(pdf_path):
        print(f"Error: {pdf_path} not found")
        return

    print(f"Loading {pdf_path}...")
    images = pdf_to_images(pdf_path)
    if not images:
        print("Failed to load images")
        return

    print("Initializing OCR...")
    recognizer = TextRecognizer()
    
    # Process first page
    img = np.array(images[0])
    img_cv = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
    
    print("Running OCR on whole page...")
    text = recognizer.predict(img_cv)
    
    print("-" * 20)
    print(f"Result (len={len(text)}):")
    print(text[:1000]) # First 1000 chars
    print("-" * 20)

if __name__ == "__main__":
    test_real_doc()
