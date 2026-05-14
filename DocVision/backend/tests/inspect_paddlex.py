
try:
    import paddlex
    print(f"Paddlex imported: {paddlex}")
    print(f"Dir: {dir(paddlex)}")
    
    if hasattr(paddlex, "initialize"):
        print(f"paddlex.initialize found: {paddlex.initialize}")
    
    if hasattr(paddlex, "_initialize"):
        print(f"paddlex._initialize found: {paddlex._initialize}")

    import paddlex.repo_manager.core as core
    print(f"core.initialize found: {core.initialize}")

except ImportError:
    print("paddlex not found")
except Exception as e:
    print(f"Error: {e}")
