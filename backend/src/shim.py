
import os
import sys
from types import ModuleType

# --- CRITICAL PADDLE/WINDOWS SHIM ---
# Must be set BEFORE any paddle/cv2 imports
os.environ["FLAGS_use_mkldnn"] = "0"
os.environ["FLAGS_enable_onednn"] = "0"
os.environ["PADDLE_PIR_OPTIMIZER"] = "off"
os.environ["FLAGS_use_new_executor"] = "0" # FORCE LEGACY EXECUTOR
os.environ["DISABLE_MODEL_SOURCE_CHECK"] = "True"
os.environ["FLAGS_allocator_strategy"] = "naive_best_fit"
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE" 
os.environ["OMP_NUM_THREADS"] = "1" # Reduce thread contention on Windows

# ---------------------------------------------------------
# 1. PADDLEX patch removed from here.
# Importing it here caused premature initialization crashes.
# We will check/patch it dynamically in src/engines.py
# ---------------------------------------------------------

# ---------------------------------------------------------
# 2. LANGCHAIN DEPENDENCY FIX (ImportError: No module named langchain.docstore)
# ---------------------------------------------------------

def ensure_module(mod_name):
    if mod_name not in sys.modules:
        sys.modules[mod_name] = ModuleType(mod_name)
    return sys.modules[mod_name]

# Ensure 'langchain' exists
if "langchain" not in sys.modules:
    try:
        import langchain
    except ImportError:
        langchain = ensure_module("langchain")

# Ensure 'langchain.docstore' exists
try:
    import langchain.docstore
except ImportError:
    docstore = ensure_module("langchain.docstore")
    if "langchain" in sys.modules:
        sys.modules["langchain"].docstore = docstore

# Ensure 'langchain.docstore.document' exists
try:
    import langchain.docstore.document
except ImportError:
    doc_mod = ensure_module("langchain.docstore.document")
    if "langchain.docstore" in sys.modules:
        sys.modules["langchain.docstore"].document = doc_mod
        
    class Document:
        def __init__(self, page_content, metadata=None):
            self.page_content = page_content
            self.metadata = metadata or {}
    
    doc_mod.Document = Document
    # Also patch it onto the parent object if needed
    if hasattr(sys.modules.get("langchain.docstore"), "document"):
         sys.modules["langchain.docstore"].document.Document = Document

# Mock langchain.text_splitter
try:
    import langchain.text_splitter
except ImportError:
    ts_mod = ensure_module("langchain.text_splitter")
    if "langchain" in sys.modules:
        sys.modules["langchain"].text_splitter = ts_mod

    class CharacterTextSplitter:
        def __init__(self, **kwargs): pass
        def split_text(self, text): return [text]
    
    class RecursiveCharacterTextSplitter:
        def __init__(self, **kwargs): pass
        def split_text(self, text): return [text]

    ts_mod.CharacterTextSplitter = CharacterTextSplitter
    ts_mod.RecursiveCharacterTextSplitter = RecursiveCharacterTextSplitter

print("DEBUG: src.shim applied fully (LangChain Fix Only).")
