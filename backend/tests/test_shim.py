import sys
import os

print(f"Python: {sys.version}")
print("1. Initial LangChain Check:")
try:
    import langchain
    print(f"   [INFO] langchain found: {langchain.__file__}")
    try:
        import langchain.docstore
        print("   [INFO] langchain.docstore found (Native)")
    except ImportError:
        print("   [WARN] langchain.docstore MISSING (Expected for v0.3+)")
except ImportError:
    print("   [INFO] langchain NOT installed")

print("\n2. Applying Shim...")
try:
    import src.shim
    print("   [OK] src.shim imported")
except Exception as e:
    print(f"   [FAIL] src.shim gave error: {e}")

print("\n3. Verifying Patch...")
try:
    import langchain
    import langchain.docstore
    from langchain.docstore.document import Document
    print("   [SUCCESS] from langchain.docstore.document import Document WORKED!")
    d = Document(page_content="test")
    print(f"   [SUCCESS] Document object created: {d}")
except ImportError as e:
    print(f"   [FAIL] Still getting ImportError: {e}")
except Exception as e:
    print(f"   [FAIL] Other error: {e}")

print("\n4. Testing Paddle Import (Simulation)...")
try:
    # Simulate what paddlex does
    from langchain.docstore.document import Document
    print("   [SUCCESS] PaddleX style import passed.")
except Exception as e:
    print(f"   [FAIL] PaddleX style import failed: {e}")
