from advanced_pipeline import AdvancedPipeline
import os

def debug():
    p = AdvancedPipeline()
    pdf = "test_doc.pdf"
    if not os.path.exists(pdf):
        print("No test_doc.pdf")
        return
    
    result = p.process(pdf)
    print("\nRESULT SUMMARY:")
    for page in result['pages']:
        print(f"Page {page['page']} Blocks: {len(page['blocks'])}")
        for b in page['blocks']:
            print(f"  [{b['type']}] Content Length: {len(b.get('content', ''))}")
            if b.get('content'):
                print(f"    Text: {b['content'][:50]}...")

if __name__ == "__main__":
    debug()
