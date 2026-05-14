from src.ocr_text import TextRecognizer
import numpy as np
import cv2
import time

def test_ocr():
    print("Initializing TextRecognizer...")
    recognizer = TextRecognizer()
    print("Ready.")
    
    # Create white image with black text
    image = np.full((100, 400, 3), 255, dtype=np.uint8)
    cv2.putText(image, "TEST OCR WORKS", (20, 60), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)
    
    print("Predicting...")
    start = time.time()
    text = recognizer.predict(image)
    print(f"OCR Result: '{text}'")
    print(f"Time: {time.time() - start:.2f}s")

if __name__ == "__main__":
    test_ocr()
