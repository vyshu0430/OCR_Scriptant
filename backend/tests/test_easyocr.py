import easyocr
import cv2
import json

image_path = r"C:/Users/vyshn/.gemini/antigravity/brain/99bc1e45-876b-4a75-a91f-878c892b9114/uploaded_media_1770093185793.png"

def test():
    reader = easyocr.Reader(['en'], gpu=True)
    img = cv2.imread(image_path)
    
    # Try different parameters
    print("--- Default ---")
    res1 = reader.readtext(img)
    print("Found:", len(res1))
    for r in res1:
        print(f"Text: '{r[1]}', Conf: {r[2]}")
        
    print("\n--- Adjusted Contrast & Paragraph ---")
    res2 = reader.readtext(img, adjust_contrast=0.5, paragraph=True)
    print("Found:", len(res2))
    for r in res2:
        print(f"Text: '{r[1]}'")
        
    print("\n--- Custom Thresholds ---")
    res3 = reader.readtext(img, width_ths=0.7, text_threshold=0.5, low_text=0.4, link_threshold=0.4)
    print("Found:", len(res3))
    for r in res3:
        print(f"Text: '{r[1]}'")

if __name__ == "__main__":
    test()
