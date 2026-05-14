try:
    print("Importing paddleocr...")
    from paddleocr import PaddleOCR, PPStructure
    print("PaddleOCR imported.")
except ImportError as e:
    print(f"PaddleOCR failed: {e}")
except Exception as e:
    print(f"PaddleOCR error: {e}")

try:
    print("Importing pix2tex...")
    from pix2tex.cli import LatexOCR
    print("Pix2Tex imported.")
except ImportError as e:
    print(f"Pix2Tex failed: {e}")
except Exception as e:
    print(f"Pix2Tex error: {e}")

try:
    print("Importing modelscope...")
    import modelscope
    print("Modelscope imported.")
except ImportError as e:
    print(f"Modelscope failed: {e}")
except Exception as e:
    print(f"Modelscope error: {e}")
