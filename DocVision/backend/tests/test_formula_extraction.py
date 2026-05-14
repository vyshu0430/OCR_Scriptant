"""
Test Formula Extraction with Different Methods
"""

import sys
import os
import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))

from src.formula_extractor import AdvancedFormulaExtractor


def create_test_formula_image():
    """Create a simple test image with a formula"""
    # Create white background
    img = np.ones((100, 400, 3), dtype=np.uint8) * 255
    
    # Add text (simulating a formula)
    formula_text = "∫₀^∞ e^(-x²) dx = √π/2"
    cv2.putText(
        img,
        formula_text,
        (10, 60),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.0,
        (0, 0, 0),
        2
    )
    
    return img


def test_formula_extraction():
    """Test formula extraction with all methods"""
    print("=" * 70)
    print("FORMULA EXTRACTION TEST")
    print("=" * 70)
    
    # Initialize extractor
    extractor = AdvancedFormulaExtractor()
    
    # Check if we have a real formula image
    test_images = [
        "formula_test.png",
        "equation_sample.png"
    ]
    
    test_image = None
    for img_path in test_images:
        if os.path.exists(img_path):
            test_image = cv2.imread(img_path)
            print(f"\n✓ Using test image: {img_path}")
            break
    
    if test_image is None:
        print("\n⚠ No test formula image found, creating synthetic image...")
        test_image = create_test_formula_image()
        cv2.imwrite("formula_test_synthetic.png", test_image)
        print("✓ Created: formula_test_synthetic.png")
    
    print(f"\nImage shape: {test_image.shape}")
    
    # Test all methods
    methods = ["qwen", "nougat", "pix2tex", "auto"]
    
    for method in methods:
        print(f"\n{'-' * 70}")
        print(f"Testing method: {method.upper()}")
        print(f"{'-' * 70}")
        
        result = extractor.extract_formula(test_image, method=method)
        
        if result["success"]:
            print(f"✓ SUCCESS")
            print(f"  Method used: {result['method']}")
            print(f"  Confidence: {result['confidence']:.2f}")
            print(f"  LaTeX output:")
            print(f"    {result['latex']}")
        else:
            print(f"✗ FAILED")
            print(f"  Error: {result.get('error', 'Unknown error')}")
    
    print(f"\n{'=' * 70}")
    print("TEST COMPLETE")
    print(f"{'=' * 70}")
    
    # Recommendations
    print("\n📋 RECOMMENDATIONS:")
    print("  1. For best results, use method='qwen' (requires Ollama)")
    print("  2. For scanned papers, use method='nougat'")
    print("  3. For simple formulas, use method='pix2tex' (fastest)")
    print("  4. Use method='auto' to try all methods")
    
    print("\n🔧 TROUBLESHOOTING:")
    if not extractor.ollama_available:
        print("  ⚠ Qwen not available:")
        print("     1. Start Ollama: ollama serve")
        print("     2. Pull model: ollama pull qwen2.5vl:7b")
    else:
        print("  ✓ Qwen is ready!")
    
    print("\n💡 TIP: To test with your own formula image:")
    print("     python test_formula_extraction.py path/to/formula.png")


def test_with_custom_image(image_path: str):
    """Test with user-provided image"""
    if not os.path.exists(image_path):
        print(f"✗ Image not found: {image_path}")
        return
    
    print(f"\n📄 Testing with: {image_path}")
    
    image = cv2.imread(image_path)
    if image is None:
        print(f"✗ Failed to load image")
        return
    
    extractor = AdvancedFormulaExtractor()
    
    # Use auto method (tries all)
    result = extractor.extract_formula(image, method="auto")
    
    if result["success"]:
        print(f"\n✓ Extraction successful!")
        print(f"  Method: {result['method']}")
        print(f"  Confidence: {result['confidence']:.2f}")
        print(f"\n📝 LaTeX Output:")
        print(f"  {result['latex']}")
        
        # Save to file
        output_file = image_path.replace(".png", "_latex.txt").replace(".jpg", "_latex.txt")
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(result["latex"])
        print(f"\n💾 Saved to: {output_file}")
    else:
        print(f"\n✗ Extraction failed: {result.get('error')}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        # Test with custom image
        test_with_custom_image(sys.argv[1])
    else:
        # Run full test suite
        test_formula_extraction()
