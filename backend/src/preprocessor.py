import fitz  # PyMuPDF
import numpy as np
import cv2
from PIL import Image

def pdf_to_images(pdf_path: str):
    """
    Convert a PDF file to a list of PIL Images using PyMuPDF.
    """
    images = []
    try:
        doc = fitz.open(pdf_path)
        for page in doc:
            pix = page.get_pixmap(dpi=144)
            img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
            images.append(img)
        doc.close()
        return images
    except Exception as e:
        print(f"Error converting PDF with PyMuPDF: {e}")
        return []

def preprocess_image(image: Image.Image) -> np.ndarray:
    """
    Apply minimal, non-destructive cleaning to handle documents naturally.
    """
    img_cv = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
    
    # 1. Ultra-Light Denoise
    denoised = cv2.fastNlMeansDenoisingColored(img_cv, None, 3, 3, 7, 21)
    
    # 2. Minimal Contrast
    gray = cv2.cvtColor(denoised, cv2.COLOR_BGR2GRAY)
    
    # Return 3-channel (No thresholding to keep it natural)
    final = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
    return final

def correct_orientation(image: Image.Image) -> Image.Image:
    """
    Detects and corrects image orientation using PaddleOCR's angle classifier.
    """
    try:
        from src.engines import get_ocr_engine
        ocr = get_ocr_engine()
        if ocr:
            print("Detecting orientation with PaddleOCR...")
            img_cv = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
            
            # Use a safer call that works with most versions
            # We try to use the ocr() method without det/rec if possible
            # or just handle the exception
            try:
                res = ocr.ocr(img_cv, det=False, rec=False, cls=True)
            except TypeError:
                # Fallback for some specific versions
                res = ocr.ocr(img_cv, cls=True)
            
            if res and isinstance(res, list) and len(res) > 0:
                # Format is usually [[['angle', confidence]]]
                # but if we didn't do det/rec, it might be just the classifier result
                first_res = res[0]
                if isinstance(first_res, list) and len(first_res) > 0:
                    # check if it's the angle tuple
                    if isinstance(first_res[0], tuple) or isinstance(first_res[0], list):
                        angle_label = first_res[0][0]
                        conf = first_res[0][1]
                        
                        if conf > 0.6 and angle_label != '0':
                            angle = int(angle_label)
                            print(f"Rotating image by {angle} degrees (Confidence: {conf:.2f})...")
                            return image.rotate(-angle, expand=True)
    except Exception as e:
        print(f"Paddle orientation detection failed: {e}")
    
    return image
