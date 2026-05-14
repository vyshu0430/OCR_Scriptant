from doctr.models import ocr_predictor
from doctr.io import DocumentFile
import cv2
import os

image_path = r"C:/Users/vyshn/.gemini/antigravity/brain/99bc1e45-876b-4a75-a91f-878c892b9114/media__1773724714453.png"

def debug():
    model = ocr_predictor(pretrained=True)
    img = cv2.imread(image_path)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    result = model([img_rgb])
    export = result.export()
    
    print("\n--- Raw DocTR Lines ---")
    page = export['pages'][0]
    for b_idx, block in enumerate(page['blocks']):
        print(f"Block {b_idx}:")
        for l_idx, line in enumerate(block['lines']):
            text = " ".join([w['value'] for w in line['words']])
            print(f"  Line {l_idx}: '{text}' @ y_range: {line['geometry'][0][1]:.3f} - {line['geometry'][1][1]:.3f}")

if __name__ == "__main__":
    debug()
