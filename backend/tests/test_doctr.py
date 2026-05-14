import os
import cv2
import json
from doctr.io import DocumentFile
from doctr.models import ocr_predictor

image_path = r"C:/Users/vyshn/.gemini/antigravity/brain/99bc1e45-876b-4a75-a91f-878c892b9114/uploaded_media_1770093185793.png"

def test():
    print("Loading DocTR Predictor...")
    # Using PyTorch backend as installed via doctr[pytorch]
    model = ocr_predictor(pretrained=True)
    
    print("Reading Image...")
    doc = DocumentFile.from_images([image_path])
    
    print("Running OCR...")
    result = model(doc)
    
    print("\n--- DocTR Results ---")
    json_output = result.export()
    
    # Iterate through blocks, lines, words
    for page in json_output['pages']:
        print(f"Page size: {page['dimensions']}")
        for block in page['blocks']:
            for line in block['lines']:
                line_text = " ".join([word['value'] for word in line['words']])
                print(f"Line: {line_text}")

if __name__ == "__main__":
    test()
