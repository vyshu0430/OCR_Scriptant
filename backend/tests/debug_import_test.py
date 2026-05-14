try:
    from paddleocr import PPStructure
    print("Success: Imported PPStructure (v1/standard)")
except ImportError:
    try:
        from paddleocr import PPStructureV2 as PPStructure
        print("Success: Imported PPStructure (v2)")
    except ImportError:
        try:
             from paddleocr import PPStructureV3 as PPStructure
             print("Success: Imported PPStructure (v3)")
        except ImportError:
            print("FAILURE: Could not import PPStructure")
