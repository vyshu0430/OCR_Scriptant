import cv2
import os
import numpy as np
from PIL import Image
import base64
import io

image_path = r"C:/Users/vyshn/.gemini/antigravity/brain/99bc1e45-876b-4a75-a91f-878c892b9114/media__1773724714453.png"

def test_snip():
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # Simple threshold and find contours to identify "objects"
    # This is a heuristic to find things like the "Stylish Writer" logo
    _, thresh = cv2.threshold(gray, 200, 255, cv2.THRESH_BINARY_INV)
    
    # Dilate to join nearby components
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (15, 15))
    dilated = cv2.dilate(thresh, kernel, iterations=2)
    
    contours, _ = cv2.findContours(dilated, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    print(f"Found {len(contours)} potential blobs.")
    
    for i, cnt in enumerate(contours):
        x, y, w, h = cv2.boundingRect(cnt)
        area = w * h
        # Ignore very small blobs (noise) or very thin lines (the handwriting lines)
        # The logo is roughly 100x100 or bigger in that image
        if area > 1000 and w > 40 and h > 40:
            print(f"Candidate {i}: rect={x,y,w,h}, area={area}")
            # In a real app, we'd check if this overlaps with known text boxes
            # If not, it's a "snip"

if __name__ == "__main__":
    test_snip()
