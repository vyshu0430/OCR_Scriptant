import src.shim # Ensure shim is loaded before any Paddle imports
import paddle

# --- CRITICAL FIX: Disable PIR globally at the API level ---
try:
    paddle.set_flags({'FLAGS_enable_pir_api': 0})
    paddle.set_flags({'FLAGS_enable_pir_in_executor': 0})
    print("DEBUG: Paddle PIR API disabled via set_flags")
except Exception as e:
    print(f"DEBUG: Could not set Paddle flags: {e}")

print(">>> Initializing Global AI Engines...")

# Global instances
shared_ocr = None
layout_engine = None

def init_engines():
    """
    Initializes PaddleOCR and PPStructure exactly once.
    This must be called at application startup.
    """
    global shared_ocr, layout_engine
    
    if shared_ocr is not None:
        print("Engines already initialized. Skipping.")
        return

    print("Loading PaddleOCR and PPStructure...")
    
    try:
        from paddleocr import PaddleOCR
        try:
            from paddleocr import PPStructure
        except ImportError:
            # Handle versions
            try:
                from paddleocr import PPStructureV2 as PPStructure
            except ImportError:
                from paddleocr import PPStructureV3 as PPStructure

        # Initialize OCR (Thread-safe? Mostly yes for inference)
        # Initialize OCR (Thread-safe? Mostly yes for inference)
        # This likely triggers the FIRST initialization of paddlex.
        # Absolute Basic Initialization (Ensures 100% startup stability)
        shared_ocr = PaddleOCR(lang='en', use_angle_cls=True)
        
        # --- CRITICAL FIX: Patch paddlex to prevent "already initialized" error ---
        # Now that PaddleOCR has loaded paddlex, we can safely patch it 
        # before PPStructure tries to init it again.
        try:
            import sys
            # Check if paddlex is loaded (it should be)
            pdx_mods = [m for m in sys.modules if 'paddlex.repo_manager.core' in m]
            if pdx_mods:
                import paddlex.repo_manager.core as pdx_core
                
                # Verify if we need to patch
                _orig_init = getattr(pdx_core, "initialize", None)
                if _orig_init:
                    def safe_init(*args, **kwargs):
                        try:
                            _orig_init(*args, **kwargs)
                        except RuntimeError as e:
                            if "already been initialized" in str(e):
                                pass # Ignore re-init
                            else:
                                raise e
                    pdx_core.initialize = safe_init
                    print("DEBUG: Dynamic Patch applied to paddlex.repo_manager.core.initialize")
        except Exception as e:
            print(f"DEBUG: Failed to dynamic patch paddlex: {e}")
        # --------------------------------------------------------------------------

        # --- CRITICAL STABILITY FIX ---
        # PPStructure (Layout Engine) is currently buggy on Windows with Paddle 2.6+ 
        # (PIR attribute errors). We fall back to standard PaddleOCR which is 
        # much more stable and provides the same text detection capabilities.
        try:
            print("Initializing Stable Layout Engine (Standard OCR Detection)...")
            layout_engine = PaddleOCR(lang='en', use_angle_cls=True, show_log=False)
        except Exception as le:
            print(f"Warning: Could not init specialized layout engine: {le}")
            layout_engine = shared_ocr
        
        print(">>> Global AI Engines Ready.")
        
    except Exception as e:
        print(f"CRITICAL: Failed to initialize engines: {e}")
        raise e

def get_ocr_engine():
    return shared_ocr

def get_layout_engine():
    return layout_engine
