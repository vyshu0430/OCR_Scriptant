from paddleocr import PPStructureV3, PPStructure
import numpy as np
import cv2
import time

def test_inference():
    print("Testing PPStructure inference...")
    # Create valid dummy image (white background)
    image = np.full((1000, 800, 3), 255, dtype=np.uint8)
    # Add some text
    cv2.putText(image, "Hello World Resume", (100, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)
    
    engine = None
    try:
        print("Initializing PPStructure...")
        # Replicating src/layout.py logic (without show_log which we know fails)
        engine = PPStructure(lang='en', show_log=False) 
        print("Initialization complete.")
    except Exception as e:
        print(f"Init failed with show_log=False: {e}")
        try:
             # Retry logic
             engine = PPStructure(lang='en')
             print("Init retry complete.")
        except Exception as e2:
             print(f"Init retry failed: {e2}")
             return

    if engine:
        print("Running inference...")
        start = time.time()
        try:
            # Replicating call
            if hasattr(engine, '__call__'):
                result = engine(image)
            else:
                result = engine.predict(image)
            print(f"Inference finished in {time.time() - start:.2f}s")
            print(f"Result type: {type(result)}")
            print(f"Result length: {len(result) if result else 0}")
        except Exception as e:
             print(f"Inference CRASHED: {e}")

if __name__ == "__main__":
    test_inference()
