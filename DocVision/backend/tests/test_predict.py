import src.shim
from paddleocr import PaddleOCR
import numpy as np
import cv2
import os

def test_predict():
    print("Initializing OCR...")
    ocr = PaddleOCR(lang='en')
    
    # Create dummy image
    img = np.ones((100, 300, 3), dtype=np.uint8) * 255
    cv2.putText(img, "Hello World", (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,0), 2)
    
    print("Calling ocr.predict()...")
    try:
        # Based on inspection, predict takes img and some det/rec params
        res = ocr.predict(img)
        print(f"Predict Result Type: {type(res)}")
        print(f"Predict Result: {res}")
    except Exception as e:
        print(f"Predict failed: {e}")

    print("Calling ocr.ocr()...")
    try:
        res = ocr.ocr(img)
        print(f"OCR Result: {res}")
    except Exception as e:
        print(f"OCR failed: {e}")

if __name__ == "__main__":
    test_predict()
