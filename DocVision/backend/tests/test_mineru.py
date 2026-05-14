"""
Test script for MinerU Pipeline Integration
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.dirname(__file__))

from src.mineru_pipeline import MinerUPipeline, process_with_mineru

def test_mineru_installation():
    """Test if MinerU is properly installed"""
    print("=" * 60)
    print("Testing MinerU Installation")
    print("=" * 60)
    
    try:
        pipeline = MinerUPipeline(backend="auto")
        print("✓ MinerU pipeline initialized successfully")
        return True
    except RuntimeError as e:
        print(f"✗ MinerU not installed: {e}")
        print("\nInstall with:")
        print("  uv pip install 'mineru[all]' --system")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False

def test_process_pdf(pdf_path: str, backend: str = "auto"):
    """Test processing a PDF file"""
    print("\n" + "=" * 60)
    print(f"Testing PDF Processing: {pdf_path}")
    print(f"Backend: {backend}")
    print("=" * 60)
    
    if not os.path.exists(pdf_path):
        print(f"✗ File not found: {pdf_path}")
        return False
    
    try:
        result = process_with_mineru(pdf_path, backend=backend)
        
        if result["status"] == "success":
            print("✓ Processing successful!")
            print(f"\nOutput folder: {result['output_path']}")
            
            # Show extracted data summary
            data = result.get("data", {})
            if "markdown" in data:
                md_preview = data["markdown"][:200]
                print(f"\nMarkdown preview:\n{md_preview}...")
            
            if "assets" in data:
                assets = data["assets"]
                print(f"\nExtracted assets:")
                print(f"  - Images: {len(assets.get('images', []))}")
                print(f"  - Tables: {len(assets.get('tables', []))}")
                print(f"  - Formulas: {len(assets.get('formulas', []))}")
            
            return True
        else:
            print(f"✗ Processing failed: {result.get('error')}")
            if "stderr" in result:
                print(f"\nStderr: {result['stderr']}")
            return False
            
    except Exception as e:
        import traceback
        print(f"✗ Error: {e}")
        traceback.print_exc()
        return False

def main():
    """Main test runner"""
    print("\n🧪 MinerU Pipeline Test Suite\n")
    
    # Test 1: Installation
    if not test_mineru_installation():
        print("\n⚠️  Please install MinerU first!")
        return
    
    # Test 2: Find a test PDF
    test_pdfs = [
        "test_doc.pdf",
        "PDC(NOTES)_compressed.pdf",
        "temp_M_Resume.pdf"
    ]
    
    pdf_to_test = None
    for pdf in test_pdfs:
        if os.path.exists(pdf):
            pdf_to_test = pdf
            break
    
    if pdf_to_test:
        # Test with auto backend
        success = test_process_pdf(pdf_to_test, backend="auto")
        
        if success:
            print("\n" + "=" * 60)
            print("✅ All tests passed!")
            print("=" * 60)
            print("\nYou can now use the API endpoint:")
            print(f"  curl -X POST http://localhost:8000/mineru-parse \\")
            print(f"    -F 'file=@{pdf_to_test}'")
        else:
            print("\n" + "=" * 60)
            print("❌ Tests failed")
            print("=" * 60)
    else:
        print("\n⚠️  No test PDF found. Please add a PDF file to test.")
        print("   Looking for: " + ", ".join(test_pdfs))

if __name__ == "__main__":
    main()
