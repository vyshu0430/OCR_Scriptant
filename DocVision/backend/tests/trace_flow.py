import src.shim
from src.preprocessor import pdf_to_images
from src.pipeline import DocumentPipeline
import numpy as np
import cv2
import os
import traceback

def trace_pipeline():
    print("Initializing Pipeline...")
    try:
        pipeline = DocumentPipeline()
        print("Pipeline Ready.")
    except Exception as e:
        print(f"Init Failed: {e}")
        traceback.print_exc()
        return

    pdf_path = 'temp_M_Resume.pdf'
    if not os.path.exists(pdf_path):
        print("Test PDF missing.")
        return

    print(f"Tracing {pdf_path}...")
    images = pdf_to_images(pdf_path)
    print(f"Pages loaded: {len(images)}")
    
    if images:
        img = np.array(images[0])
        print(f"Image shape: {img.shape}, Sample: {img[0,0]}")
        
        img_cv = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
        
        print("Testing direct OCR on page image...")
        try:
            res = pipeline.text_recognizer.ocr.ocr(img_cv)
            print(f"Raw OCR Result: {res}")
            if res and res[0]:
                print(f"Detected {len(res[0])} lines.")
                print(f"First line: {res[0][0]}")
            else:
                print("OCR returned empty result.")
        except Exception as e:
            print(f"Direct OCR Failed: {e}")
            traceback.print_exc()

if __name__ == "__main__":
    trace_pipeline()
