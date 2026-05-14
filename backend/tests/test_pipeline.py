import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__))))

from src.pipeline import DocumentPipeline

def test_pipeline():
    print("Testing Pipeline Setup...")
    
    # Check if we have models
    try:
        pipeline = DocumentPipeline()
        print("Pipeline initialized successfully!")
    except Exception as e:
        print(f"Pipeline initialization failed: {e}")
        return

    # Check inputs
    if len(sys.argv) < 2:
        print("Usage: python test_pipeline.py <path_to_pdf_or_image>")
        # Create a dummy run if no file provided?
        return

    file_path = sys.argv[1]
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        return

    result = pipeline.process(file_path)
    print("Result:", result)

if __name__ == "__main__":
    test_pipeline()
