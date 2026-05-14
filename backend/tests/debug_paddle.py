import paddleocr
print("Dir of paddleocr:", dir(paddleocr))
try:
    from paddleocr import PPStructure
    print("PPStructure found")
except ImportError:
    print("PPStructure NOT found")

try:
    from paddleocr import PPStructureV2
    print("PPStructureV2 found")
except ImportError:
    print("PPStructureV2 NOT found")
