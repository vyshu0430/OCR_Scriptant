
import sys
import os
import json

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__))))

from src.pipeline import DocumentPipeline

def debug_run():
    if len(sys.argv) < 2:
        print("Usage: python debug_pipeline.py <path>")
        return

    pipeline = DocumentPipeline()
    result = pipeline.process(sys.argv[1])
    
    if result.get('status') == 'success':
        data = result.get('data', [])
        print(f"Number of pages: {len(data)}")
        for i, page in enumerate(data):
            if 'error' in page:
                print(f"Page {i+1} ERROR: {page['error']}")
            
            print(f"Page {i+1} blocks: {len(page.get('blocks', []))}")
            for b_idx, block in enumerate(page.get('blocks', [])):
                b_copy = {k: v for k, v in block.items() if k != 'image' and k != 'sub_blocks'}
                print(f"  Block {b_idx+1}: {b_copy}")
    else:
        print("Pipeline Result Error:", result)

if __name__ == "__main__":
    debug_run()
