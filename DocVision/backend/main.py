import src.shim # MUST BE FIRST
import os

# Bypassing PaddleX & oneDNN issues on Windows
os.environ["DISABLE_MODEL_SOURCE_CHECK"] = "True"
os.environ["PADDLE_PIR_OPTIMIZER"] = "off"
os.environ["FLAGS_use_pir_api"] = "0" 
os.environ["FLAGS_enable_pir_api"] = "0" # Disable PIR globally
os.environ["FLAGS_use_mkldnn"] = "0"      # Disable oneDNN (MKLDNN) to prevent PIR attribute errors
os.environ["FLAGS_allocator_strategy"] = "naive_best_fit"

print(">>> CRITICAL: SRC.SHIM LOADED SUCCESSFULLY <<<")
try:
    from langchain.docstore.document import Document
    print(">>> CRITICAL: LANGCHAIN.DOCSTORE.DOCUMENT VERIFIED <<<")
except ImportError:
    print(">>> CRITICAL: SHIM FAILED TO PATCH LANGCHAIN <<<")

import uvicorn


from fastapi import FastAPI, UploadFile, File
from src.pipeline import DocumentPipeline
import os
import shutil

from contextlib import asynccontextmanager
import asyncio

# Database & Auth Imports
from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session
from src.database import get_db, engine
import src.models as models
import src.schemas as schemas
import src.auth as auth

# Authentication Dependency
def get_current_user(db: Session = Depends(get_db), token: str = None):
    # For now, we manually pass token from header or query
    # In a full app, use OAuth2PasswordBearer
    if not token:
        raise HTTPException(status_code=401, detail="Not authenticated")
    try:
        import jwt
        payload = jwt.decode(token, auth.SECRET_KEY, algorithms=[auth.ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise HTTPException(status_code=401, detail="Invalid token")
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")
    
    user = db.query(models.User).filter(models.User.email == email).first()
    if user is None:
        raise HTTPException(status_code=401, detail="User not found")
    return user

# Try to create tables if they don't exist
try:
    if engine is not None:
        models.Base.metadata.create_all(bind=engine)
        print(">>> PostgreSQL Tables Checked/Created! <<<")
except Exception as e:
    print(f">>> PostgreSQL Not Configured Yet: {e} <<<")

# Global pipeline var
pipeline = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Load models on startup (non-blocking if possible, but here we just do it inside lifespan)
    # Better: Run it in a separate thread/task so uvicorn starts? 
    # For now, let's just make it delayed so import doesn't block, 
    # but lifespan WILL block startup until done.
    # To allow UI to load, we can't block lifespan too long.
    # We'll initialize it in a separate thread.
    global pipeline
    import sys
    print("Server implementation starting...")
    sys.stdout.flush()
    loop = asyncio.get_running_loop()
    loop.run_in_executor(None, init_pipeline)
    yield
    print("Shutting down...")

def init_pipeline():
    global pipeline
    import sys
    print("Loading AI Models in background (this may take 1-2 minutes)...")
    sys.stdout.flush()
    try:
        # 1. Initialize Global Engines FIRST
        print(f"[1/2] Loading Global Engines...")
        sys.stdout.flush()
        import src.engines
        src.engines.init_engines()
        
        # 2. Then create pipeline
        print(f"[2/2] Creating DocumentPipeline...")
        sys.stdout.flush()
        pipeline = DocumentPipeline()
        
        print("\n" + "="*40)
        print("  [OK] SCRIPTANT AI MODELS ARE READY!")
        print("="*40 + "\n")
        sys.stdout.flush()
    except Exception as e:
        print(f"[FAIL] Failed to load pipeline: {e}")
        import traceback
        traceback.print_exc()
        sys.stdout.flush()

app = FastAPI(title="Scriptant Product API", lifespan=lifespan)

# Serve static files
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

# Mount the assets for the Scriptant Landing Page (from frontend build)
# Note: we use /assets prefix as used in the Vite build
app.mount("/assets", StaticFiles(directory="../frontend/dist/assets"), name="assets")

# Mount the static directory for the legacy DocVision App (accessible via /static)
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def read_landing_page():
    """Serve the primary Scriptant Website landing page"""
    return FileResponse('../frontend/dist/index.html')

@app.get("/login")
def read_login_page():
    """Serve the unified Auth page (Sign In / Sign Up)"""
    return FileResponse('static/login.html', headers={"Cache-Control": "no-cache, no-store, must-revalidate"})

@app.get("/app")
def read_ocr_app():
    """Serve the primary Scriptant OCR Application (formerly DocVision)"""
    return FileResponse('static/index.html', headers={"Cache-Control": "no-cache, no-store, must-revalidate"})

@app.get("/pricing")
def read_pricing_page():
    """Serve the Pricing & Plans page"""
    return FileResponse('static/pricing.html', headers={"Cache-Control": "no-cache, no-store, must-revalidate"})

from fastapi import Request

@app.post("/extract")
async def extract_document(
    request: Request,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    token: str = None
):
    global pipeline
    if pipeline is None:
         return {"status": "loading", "error": "AI models are still initializing..."}

    # --- CREDIT GUARD LOGIC ---
    user = None
    print(f">>> Extract Request: Token provided? {'Yes' if token else 'No'}")
    
    if token and token != "null" and token != "undefined":
        try:
            user = get_current_user(db, token)
            print(f">>> Identified User: {user.email} (Credits: {user.credits})")
        except Exception as e:
            print(f">>> Auth Failed for token: {e}")
            user = None

    if user:
        # LOGGED IN USER - Track by Credits in Account
        if user.credits <= 0:
            print(f">>> BLOCKING: User {user.email} out of credits!")
            raise HTTPException(
                status_code=403, 
                detail="Account credits exhausted. Please upgrade your plan for unlimited access!"
            )
        
        # Deduct 1 credit
        user.credits -= 1
        db.commit()
        print(f">>> User {user.email} used 1 credit. Remaining: {user.credits}")

    else:
        # GUEST USER - Track by IP
        client_ip = request.client.host
        if client_ip == "::1": client_ip = "127.0.0.1"
        
        print(f">>> Falling back to Guest Mode for IP: {client_ip}")
        
        guest_usage = db.query(models.GuestUsage).filter(models.GuestUsage.ip_address == client_ip).first()
        if not guest_usage:
            guest_usage = models.GuestUsage(ip_address=client_ip, count=0)
            db.add(guest_usage)
            db.commit()
            db.refresh(guest_usage)
        
        print(f">>> Guest {client_ip} has used {guest_usage.count}/3 credits.")
        
        if guest_usage.count >= 3:
            print(f">>> BLOCKING: Guest IP {client_ip} limit reached!")
            raise HTTPException(
                status_code=403, 
                detail="Guest limit reached (3 extractions). Please Sign Up for unlimited access!"
            )
        
        # Increment count
        guest_usage.count += 1
        db.commit()
    # --- END CREDIT GUARD ---

    temp_file = f"temp_{file.filename}"
    with open(temp_file, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    try:
        loop = asyncio.get_running_loop()
        result = await loop.run_in_executor(None, lambda: pipeline.process(temp_file))
        return result
    except Exception as e:
        import traceback
        traceback.print_exc()
        return {"error": str(e)}
    finally:
        if os.path.exists(temp_file):
            os.remove(temp_file)

@app.get("/download/{filename}")
async def download_file(filename: str):
    # This is a placeholder. Real logic would save the extracted Markdown to a file.
    # We can create a 'downloads' folder.
    # For now, let's just assume the frontend handles JSON-to-File download.
    # But to satisfy the requirement "Provide download option", we can serve a dummy file.
    pass

# --- AUTHENTICATION ROUTES (POSTGRES) ---

@app.post("/api/auth/register", response_model=schemas.Token)
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    hashed_password = auth.get_password_hash(user.password)
    db_user = models.User(email=user.email, full_name=user.full_name, hashed_password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    # Auto-login after register
    access_token = auth.create_access_token(data={"sub": db_user.email})
    return {"access_token": access_token, "token_type": "bearer"}

@app.post("/api/auth/login")
def login(user: schemas.UserLogin, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if not db_user or not auth.verify_password(user.password, db_user.hashed_password):
        raise HTTPException(status_code=400, detail="Invalid credentials")
    
    access_token = auth.create_access_token(data={"sub": db_user.email})
    return {
        "access_token": access_token, 
        "token_type": "bearer",
        "full_name": db_user.full_name,
        "email": db_user.email
    }

@app.get("/api/auth/me")
def get_me(current_user: models.User = Depends(get_current_user)):
    return {
        "email": current_user.email,
        "full_name": current_user.full_name,
        "credits": current_user.credits
    }

@app.put("/api/auth/profile")
def update_profile(
    user_data: schemas.UserUpdate, 
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    current_user.full_name = user_data.full_name
    db.commit()
    db.refresh(current_user)
    return {
        "status": "success",
        "full_name": current_user.full_name
    }

# --- HISTORY ROUTES (POSTGRES) ---

@app.get("/api/history", response_model=list[schemas.ExtractionHistoryResponse])
def get_history(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    history = db.query(models.ExtractionHistory).filter(models.ExtractionHistory.user_id == current_user.id).order_by(models.ExtractionHistory.id.desc()).limit(20).all()
    return history

@app.post("/api/history", response_model=schemas.ExtractionHistoryResponse)
def add_history_item(
    item: schemas.ExtractionHistoryCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    db_item = models.ExtractionHistory(
        filename=item.filename,
        date=item.date,
        time=item.time,
        data=item.data,
        user_id=current_user.id
    )
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

@app.delete("/api/history/{item_id}")
def delete_history_item(
    item_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    db_item = db.query(models.ExtractionHistory).filter(
        models.ExtractionHistory.id == item_id,
        models.ExtractionHistory.user_id == current_user.id
    ).first()
    
    if not db_item:
        raise HTTPException(status_code=404, detail="History item not found")
    
    db.delete(db_item)
    db.commit()
    return {"status": "success", "message": "Item deleted"}

# --- MINERU INTEGRATION (PROPER PIPELINE) ---
from src.mineru_pipeline import MinerUPipeline
import uuid

MINERU_OUTPUT_DIR = "mineru_outputs"
os.makedirs(MINERU_OUTPUT_DIR, exist_ok=True)

# Global MinerU pipeline instances (one per backend type)
mineru_pipelines = {}

def get_mineru_pipeline(backend: str = "auto") -> MinerUPipeline:
    """Get or create MinerU pipeline for specified backend"""
    if backend not in mineru_pipelines:
        print(f"Initializing MinerU pipeline with backend: {backend}")
        mineru_pipelines[backend] = MinerUPipeline(backend=backend)
    return mineru_pipelines[backend]

@app.post("/mineru-parse")
async def parse_pdf_mineru(
    file: UploadFile = File(...),
    backend: str = "auto"  # Query parameter: ?backend=auto|pdf|ocr|vlm|hybrid
):
    """
    MinerU PDF Parsing Endpoint (Complete Pipeline)
    
    Follows the 10-step extraction process:
    1. Document Layout Detection (DocLayout-YOLO)
    2. Text Extraction (pdfminer.six, pypdfium2)
    3. OCR - Text Recognition (PaddleOCR)
    4. Table Detection & Structure (RapidTable)
    5. Formula Recognition (UniMERNet)
    6. Image Extraction
    7. Language Detection (fast-langdetect)
    8. Vision-Language Models (VLM backend)
    9. Reading Order & Structure Reconstruction
    10. Post-processing & Cleaning
    
    Args:
        file: Uploaded PDF file
        backend: Processing backend (auto/pdf/ocr/vlm/hybrid)
    
    Returns:
        JSON with extracted content and metadata
    """
    if not file.filename:
        return {"error": "Empty filename"}

    # Save uploaded file temporarily
    pdf_id = str(uuid.uuid4())
    temp_path = f"temp_{pdf_id}_{file.filename}"
    output_dir = os.path.join(MINERU_OUTPUT_DIR, pdf_id)

    try:
        # Save upload
        with open(temp_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        print(f"📄 Processing: {file.filename}")
        print(f"   Backend: {backend}")
        print(f"   Output: {output_dir}")
        
        # Get pipeline instance
        pipeline = get_mineru_pipeline(backend)
        
        # Process asynchronously (don't block event loop)
        loop = asyncio.get_running_loop()
        result = await loop.run_in_executor(
            None,
            lambda: pipeline.process(temp_path, output_dir)
        )
        
        if result["status"] == "success":
            return {
                "status": "success",
                "message": f"PDF parsed successfully via MinerU ({backend} backend)",
                "pdf_id": pdf_id,
                "output_folder": output_dir,
                "data": result.get("data", {}),
                "metadata": result.get("metadata", {})
            }
        else:
            return {
                "status": "error",
                "error": result.get("error", "Unknown error"),
                "details": result
            }

    except Exception as e:
        import traceback
        traceback.print_exc()
        return {
            "status": "error",
            "error": str(e),
            "traceback": traceback.format_exc()
        }
    finally:
        # Clean up temp file
        if os.path.exists(temp_path):
            os.remove(temp_path)

@app.get("/{filename:path}")
def serve_static_files(filename: str):
    file_path = f"../frontend/dist/{filename}"
    if os.path.exists(file_path) and os.path.isfile(file_path):
        return FileResponse(file_path)
    # If not found, return index.html for SPA routing
    return FileResponse('../frontend/dist/index.html')

if __name__ == "__main__":
    import socket
    hostname = socket.gethostname()
    local_ip = socket.gethostbyname(hostname)
    print("\n" + "="*50)
    print(f"🚀 SCRIPTANT PRO IS LIVE!")
    print(f"🏠 LOCAL:   http://localhost:8000")
    print(f"🌐 NETWORK: http://{local_ip}:8000")
    print("="*50 + "\n")
    uvicorn.run(app, host="0.0.0.0", port=8000)
