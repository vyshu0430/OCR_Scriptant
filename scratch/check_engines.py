
import sys
try:
    import paddleocr
    print("✓ PaddleOCR available")
except ImportError:
    print("✗ PaddleOCR missing")

try:
    import easyocr
    print("✓ EasyOCR available")
except ImportError:
    print("✗ EasyOCR missing")

try:
    import pytesseract
    print("✓ PyTesseract (Python lib) available")
except ImportError:
    print("✗ PyTesseract missing")

try:
    import doctr
    print("✓ DocTR available")
except ImportError:
    print("✗ DocTR missing")
