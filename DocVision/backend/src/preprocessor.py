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
    Apply deskewing, denoising, etc.
    """
    img_cv = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
    return img_cv
