import sys
import types

# COPY EXACT SHIM
if "langchain" not in sys.modules:
    lg = types.ModuleType("langchain")
    lg.__path__ = []
    sys.modules["langchain"] = lg
if "langchain.docstore" not in sys.modules:
    ds = types.ModuleType("langchain.docstore")
    ds.__path__ = []
    sys.modules["langchain.docstore"] = ds
    sys.modules["langchain"].docstore = ds
class Document:
    def __init__(self, page_content="", metadata=None): pass
if "langchain.docstore.document" not in sys.modules:
    dm = types.ModuleType("langchain.docstore.document")
    dm.Document = Document
    sys.modules["langchain.docstore.document"] = dm
    sys.modules["langchain.docstore"].document = dm
if "langchain.text_splitter" not in sys.modules:
    ts = types.ModuleType("langchain.text_splitter")
    class RC:
        def __init__(self, **k): pass
        def split_text(self, t): return [t]
    ts.RecursiveCharacterTextSplitter = RC
    sys.modules["langchain.text_splitter"] = ts

import os
os.environ["DISABLE_MODEL_SOURCE_CHECK"] = "True"

try:
    import paddleocr
    print("PADDLEOCR DIR:")
    print([x for x in dir(paddleocr) if not x.startswith('_')])
    
    # Check if there is anything that looks like PPStructure
    potential = [x for x in dir(paddleocr) if 'PP' in x or 'Structure' in x]
    print("\nPOTENTIAL CANDIDATES:")
    print(potential)
    
except Exception as e:
    print(f"ERROR: {e}")
