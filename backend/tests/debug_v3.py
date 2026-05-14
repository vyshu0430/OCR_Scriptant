try:
    from paddleocr import PPStructureV3
    print("Imported PPStructureV3 successfully")
    print("Class methods/attributes:")
    print(dir(PPStructureV3))
    
    # Check if handle is callable
    if hasattr(PPStructureV3, '__call__'):
        print("__call__ exists")
    else:
        print("__call__ does NOT exist")
        
except ImportError as e:
    print(f"Failed to import PPStructureV3: {e}")
