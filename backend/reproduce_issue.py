
import os
import sys
import cv2
import numpy as np

# Add project root to path
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from src.pipeline import DocumentPipeline
from src.layout import LayoutAnalyzer

def debug_run():
    # Path to the image uploaded by user (found in artifact dir)
    img_path = r"C:\Users\vyshn\.gemini\antigravity\brain\405b1287-8a60-4be8-9d47-7b95f6741870\uploaded_image_1769143794019.png"
    
    if not os.path.exists(img_path):
        print(f"Error: File not found at {img_path}")
        return

    print(f"Processing {img_path}...")
    
    # Initialize Pipeline (this will load engines)
    # We need to mock the global engines or ensure they init correctly
    import src.engines
    src.engines.init_engines()
    
    pipeline = DocumentPipeline()
    
    # Hack to expose intermediate steps? 
    # Or just run process() and see the output blocks structure
    
    result = pipeline.process(img_path)
    
    # Analyze the result
    with open("debug_output.txt", "w", encoding="utf-8") as f:
        if "data" in result:
            page_data = result["data"][0] # Single image
            f.write(f"\n--- Final Blocks Count: {len(page_data['blocks'])} ---\n")
            for i, b in enumerate(page_data['blocks']):
                # Calculate type
                b_type = b.get('type')
                content = b.get('content', '')[:100].replace('\n', '\\n')
                bbox = b.get('bbox')
                f.write(f"Block {i}: Type={b_type}, BBox={bbox}, Content='{content}...'\n")
                
                # Sub-blocks?
                if 'sub_blocks' in b:
                    f.write(f"   -> Contains {len(b['sub_blocks'])} sub-blocks:\n")
                    for sb in b['sub_blocks']:
                        f.write(f"      - ID={sb.get('id')}, BBox={sb.get('bbox')}, Content='{sb.get('content', '')[:30]}...'\n")

if __name__ == "__main__":
    debug_run()
