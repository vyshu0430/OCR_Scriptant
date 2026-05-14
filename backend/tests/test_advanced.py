from advanced_pipeline import AdvancedPipeline
import json
import os

def test():
    print("🧪 Testing Advanced Pipeline...")
    
    # Init
    pipeline = AdvancedPipeline()
    
    # Process
    pdf = "test_doc.pdf"
    if not os.path.exists(pdf):
        print("No test PDF found")
        return

    result = pipeline.process(pdf)
    
    # Save
    with open("advanced_output.json", "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)
        
    print(f"✅ Success! Saved to 'advanced_output.json'")
    
    # Stats
    for page in result['pages']:
        print(f"Page {page['page']} ({page['language']}): {len(page['content'])} items")

if __name__ == "__main__":
    test()
