try:
    import magic_pdf
    print(f"✓ magic_pdf found (Version: {magic_pdf.__version__ if hasattr(magic_pdf, '__version__') else 'unknown'})")
except ImportError:
    print("✗ magic_pdf not found")

try:
    import pdfminer
    print(f"✓ pdfminer.six found (Version: {pdfminer.__version__})")
except ImportError:
    print("✗ pdfminer.six not found")

try:
    from langdetect import detect
    print("✓ langdetect found")
except ImportError:
    print("✗ langdetect not found")
