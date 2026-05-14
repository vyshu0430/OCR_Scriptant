"""
Test the clean pipeline
"""

import sys
import os

# Test if clean pipeline works
from clean_pipeline import extract_document

def test_clean_pipeline():
    """Test the clean pipeline with a sample PDF"""
    
    print("=" * 70)
    print("CLEAN PIPELINE TEST")
    print("=" * 70)
    
    # Find a test PDF
    test_pdfs = [
        "test_doc.pdf",
        "PDC(NOTES)_compressed.pdf",
        "temp_M_Resume.pdf"
    ]
    
    pdf_path = None
    for pdf in test_pdfs:
        if os.path.exists(pdf):
            pdf_path = pdf
            break
    
    if not pdf_path:
        print("✗ No test PDF found")
        print(f"  Looking for: {', '.join(test_pdfs)}")
        return False
    
    print(f"\n📄 Testing with: {pdf_path}\n")
    
    try:
        # Extract
        result = extract_document(pdf_path)
        
        # Show results
        print(f"\n{'=' * 70}")
        print("EXTRACTION RESULTS")
        print(f"{'=' * 70}\n")
        
        for page in result["pages"]:
            print(f"📄 Page {page['page_num']}:")
            print(f"   Size: {page['width']}x{page['height']}")
            print(f"   Items: {len(page['content'])}")
            
            for item in page["content"]:
                if item["type"] == "text":
                    preview = item["content"][:60].replace("\n", " ")
                    print(f"   ✓ Text: {preview}...")
                
                elif item["type"] == "formula":
                    print(f"   ✓ Formula: {item['latex'][:60]}...")
                
                elif item["type"] == "table":
                    print(f"   ✓ Table (HTML)")
                
                elif item["type"] == "figure":
                    print(f"   ✓ Figure")
            
            print()
        
        print(f"{'=' * 70}")
        print("✅ TEST PASSED")
        print(f"{'=' * 70}\n")
        
        # Save result
        import json
        output_file = pdf_path.replace(".pdf", "_clean_output.json")
        with open(output_file, "w", encoding="utf-8") as f:
            # Don't save base64 images (too large)
            clean_result = {"pages": []}
            for page in result["pages"]:
                clean_page = {
                    "page_num": page["page_num"],
                    "width": page["width"],
                    "height": page["height"],
                    "content": []
                }
                for item in page["content"]:
                    clean_item = {k: v for k, v in item.items() if k != "image"}
                    clean_page["content"].append(clean_item)
                clean_result["pages"].append(clean_page)
            
            json.dump(clean_result, f, indent=2, ensure_ascii=False)
        
        print(f"💾 Saved to: {output_file}")
        return True
    
    except Exception as e:
        import traceback
        print(f"\n{'=' * 70}")
        print("❌ TEST FAILED")
        print(f"{'=' * 70}")
        print(f"\nError: {e}\n")
        traceback.print_exc()
        return False


if __name__ == "__main__":
    success = test_clean_pipeline()
    sys.exit(0 if success else 1)
