# SHIM (Simplified for inspection)
import sys
import types

def fake_langchain():
    lg = types.ModuleType("langchain")
    lg.__path__ = []
    sys.modules["langchain"] = lg
    ds = types.ModuleType("langchain.docstore")
    ds.__path__ = []
    sys.modules["langchain.docstore"] = ds
    sys.modules["langchain"].docstore = ds
    dm = types.ModuleType("langchain.docstore.document")
    sys.modules["langchain.docstore.document"] = dm
    sys.modules["langchain.docstore"].document = dm
    sys.modules["langchain"].text_splitter = types.ModuleType("text_splitter")

fake_langchain()

import os
os.environ["DISABLE_MODEL_SOURCE_CHECK"] = "True"

try:
    import paddleocr
    print(f"PaddleOCR Version: {paddleocr.__version__}")
    print("\nTOP LEVEL ATTRIBUTES:")
    print([x for x in dir(paddleocr) if not x.startswith('_')])
    
    # Try common submodules
    try:
        from paddleocr import ppstructure
        print("\nPPSTRUCTURE ATTRIBUTES:")
        print([x for x in dir(ppstructure) if not x.startswith('_')])
    except ImportError:
        print("\nCould not import paddleocr.ppstructure")
        
except Exception as e:
    print(f"Error: {e}")
