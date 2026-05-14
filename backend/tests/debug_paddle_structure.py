try:
    from paddleocr import PPStructure
    print("Imported PPStructure successfully")
except ImportError as e:
    print(f"Failed to import PPStructure: {e}")

try:
    from paddleocr import PPStructureV2
    print("Imported PPStructureV2 successfully")
except ImportError as e:
    print(f"Failed to import PPStructureV2: {e}")

try:
    from paddleocr import PPStructureV3
    print("Imported PPStructureV3 successfully")
    print(f"Type of PPStructureV3: {type(PPStructureV3)}")
except ImportError as e:
    print(f"Failed to import PPStructureV3: {e}")

import paddleocr
print(f"paddleocr dir: {dir(paddleocr)}")
