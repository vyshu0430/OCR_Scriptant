import easyocr
import cv2
import os

brain_dir = r"C:/Users/vyshn/.gemini/antigravity/brain/99bc1e45-876b-4a75-a91f-878c892b9114"
images = [
    "media__1773723526068.png",
    "media__1773724714453.png"
]

def test():
    reader = easyocr.Reader(['en'], gpu=False) # Use CPU for stable logs
    for img_name in images:
        path = os.path.join(brain_dir, img_name)
        if not os.path.exists(path):
            print(f"Skipping {img_name}")
            continue
            
        print(f"\n--- Testing {img_name} ---")
        img = cv2.imread(path)
        res = reader.readtext(img, paragraph=False)
        for r in res[:10]: # Just first 10 lines
            print(f"Text: '{r[1]}'")

if __name__ == "__main__":
    test()
