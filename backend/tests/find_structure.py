import paddleocr
import inspect

print("paddleocr attributes:")
print([x for x in dir(paddleocr) if "Structure" in x])

try:
    from paddleocr import PPStructure
    print(f"PPStructure found: {PPStructure}")
except ImportError:
    print("PPStructure not found in top level")

try:
    import paddleocr.ppstructure as mod
    print("paddleocr.ppstructure attributes:")
    print(dir(mod))
except ImportError:
    print("paddleocr.ppstructure not importable")
