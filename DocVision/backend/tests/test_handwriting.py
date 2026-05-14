import json
from paddleocr import PaddleOCR
import cv2

image_path = r"C:/Users/vyshn/.gemini/antigravity/brain/99bc1e45-876b-4a75-a91f-878c892b9114/uploaded_media_1770093185793.png"

import os
os.environ["FLAGS_enable_pir_api"] = "0"
os.environ["FLAGS_use_mkldnn"] = "0"

def test():
    ocr = PaddleOCR(lang='en')
    print("Running OCR...")
    import sys
    sys.stdout.reconfigure(encoding='utf-8')
    res = ocr.ocr(image_path)
    
    print("Boxes found:", len(res[0]) if res and res[0] else 0)
    if res and res[0]:
        for line in res[0]:
            print(f"Box: {line[0]}, Text: {line[1][0]}, Conf: {line[1][1]}")

if __name__ == "__main__":
    test()
