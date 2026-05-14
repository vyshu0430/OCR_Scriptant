import sys
import types

# 1. SHIM (Crucial for PaddleOCR/PaddleX)
def apply_shim():
    if "langchain" not in sys.modules:
        lg = types.ModuleType("langchain")
        lg.__path__ = []
        sys.modules["langchain"] = lg
    if "langchain.docstore" not in sys.modules:
        ds = types.ModuleType("langchain.docstore")
        ds.__path__ = []
        sys.modules["langchain.docstore"] = ds
        sys.modules["langchain"].docstore = ds
    class Document:
        def __init__(self, page_content="", metadata=None):
            self.page_content = page_content
            self.metadata = metadata or {}
    if "langchain.docstore.document" not in sys.modules:
        dm = types.ModuleType("langchain.docstore.document")
        dm.Document = Document
        sys.modules["langchain.docstore.document"] = dm
        sys.modules["langchain.docstore"].document = dm
    if "langchain.text_splitter" not in sys.modules:
        ts = types.ModuleType("langchain.text_splitter")
        class RC:
            def __init__(self, **k): pass
            def split_text(self, t): return [t]
        ts.RecursiveCharacterTextSplitter = RC
        ts.CharacterTextSplitter = RC
        sys.modules["langchain.text_splitter"] = ts

apply_shim()

from paddleocr import PaddleOCR
import cv2
import numpy as np
import os

def inspect_ocr():
    ocr = PaddleOCR(use_angle_cls=True, lang='en')
    
    # Create a synthetic image with text
    img = np.full((100, 400, 3), 255, dtype=np.uint8)
    cv2.putText(img, "TEST OCR 123", (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 0), 3)
    
    print("Running OCR on synthetic image...")
    res = ocr.ocr(img, cls=True)
    
    print("\nRAW OCR RESULT:")
    print(res)
    
    if res and res[0]:
        print(f"Found {len(res[0])} lines.")
        for i, line in enumerate(res[0]):
            print(f"Line {i}: {line}")

if __name__ == "__main__":
    inspect_ocr()
