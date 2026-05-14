import sys
import os

print("1. Checking Imports...")
try:
    from src.pipeline import DocumentPipeline
    print("   [OK] Pipeline imported")
    from src.layout import LayoutSorter
    print("   [OK] LayoutSorter imported")
    from src.vlm_engine import VLMEngine
    print("   [OK] VLMEngine imported")
    from src.docx_native import DocxNativeProcessor
    print("   [OK] DocxNativeProcessor imported")
    from src.tables import TableExtractor
    print("   [OK] TableExtractor imported")
except Exception as e:
    print(f"   [FAIL] Import Error: {e}")
    sys.exit(1)

print("\n2. Checking Component Initialization (Lazy Mode)...")
try:
    # Init pipeline (should be fast as it's lazy)
    pipeline = DocumentPipeline()
    print("   [OK] Pipeline initialized")
    
    # Check if helpers are attached
    if isinstance(pipeline.table_extractor, TableExtractor):
        print("   [OK] TableExtractor attached")
    
    if isinstance(pipeline.vlm_engine, VLMEngine):
        print("   [OK] VLMEngine attached")
        
except Exception as e:
    print(f"   [FAIL] Initialization Error: {e}")
    sys.exit(1)

print("\n3. Testing Logic Units...")
# Test Code Formatter
code_sample = "def foo():\n    return 1"
formatted = pipeline._post_process_code(code_sample)
if "```" in formatted:
    print("   [OK] Code Formatter working")
else:
    print(f"   [FAIL] Code Formatter failed: {formatted}")

print("\nVerification Complete. System appears stable.")
