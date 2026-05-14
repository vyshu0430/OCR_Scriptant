# SHIM FIRST
import sys
import types
if "langchain" not in sys.modules:
    sys.modules["langchain"] = types.ModuleType("langchain")
if "langchain.docstore" not in sys.modules:
    sys.modules["langchain.docstore"] = types.ModuleType("langchain.docstore")
    sys.modules["langchain"].docstore = sys.modules["langchain.docstore"]
class Document:
    def __init__(self, page_content="", metadata=None): pass
sys.modules["langchain.docstore"].document = types.ModuleType("document")
sys.modules["langchain.docstore"].document.Document = Document
sys.modules["langchain"].text_splitter = types.ModuleType("text_splitter")

# INSPECT PADDLEOCR
import os
os.environ["DISABLE_MODEL_SOURCE_CHECK"] = "True"
import paddleocr
print(f"PaddleOCR Version: {paddleocr.__version__}")
print("\nAttributes in paddleocr:")
for x in dir(paddleocr):
    print(f" - {x}")
