
print("--- TEST STARTUP ---")
try:
    import src.shim
    print("Shim imported.")
    
    import src.engines
    print("Engines module imported.")
    
    print("Initializing engines...")
    src.engines.init_engines()
    print("Engines initialized.")
    
    err = src.engines.get_ocr_engine()
    if err:
        print("OCR Engine retrieved.")
    else:
        print("OCR Engine is NONE.")

except Exception as e:
    print(f"CRITICAL FAILURE: {e}")
    import traceback
    traceback.print_exc()
