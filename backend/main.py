import src.shim # MUST BE FIRST
import os
import uuid
import base64
from dotenv import load_dotenv

# Load API keys from .env file
load_dotenv()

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
from fastapi import FastAPI, UploadFile, File, Form, Depends, HTTPException, status, Request
from fastapi.responses import JSONResponse, StreamingResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from src.database import get_db, engine
import io
import src.models as models
import src.schemas as schemas
import src.auth as auth

# Authentication Dependency
from fastapi.security import OAuth2PasswordBearer
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token", auto_error=False)

def get_current_user(db: Session = Depends(get_db), token: str = Depends(oauth2_scheme)):
    if not token:
        return None
    try:
        import jwt
        payload = jwt.decode(token, auth.SECRET_KEY, algorithms=[auth.ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            return None
    except Exception:
        return None
    
    user = db.query(models.User).filter(models.User.email == email).first()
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

@app.get("/products/{product_name}")
def read_product_page(product_name: str):
    """Serve product sub-pages — React Router handles the actual rendering"""
    return FileResponse('../frontend/dist/index.html')

@app.get("/use-cases/{case_name}")
def read_use_case_page(case_name: str):
    """Serve use case sub-pages — React Router handles the actual rendering"""
    return FileResponse('../frontend/dist/index.html')

@app.get("/features/{feature_name}")
def read_feature_page(feature_name: str):
    """Serve feature sub-pages — React Router handles the actual rendering"""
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
    token: str = Depends(oauth2_scheme)
):
    global pipeline
    if pipeline is None:
         return {"status": "loading", "error": "AI models are still initializing..."}

    # --- CREDIT GUARD LOGIC (ACTIVATED) ---
    user = None
    if token and token != "null" and token != "undefined":
        try:
            user = get_current_user(db, token)
        except Exception:
            user = None
    
    if user:
        if user.credits <= 0:
            raise HTTPException(status_code=403, detail="Insufficient credits")
        user.credits -= 1
        db.commit()
    else:
        # IP based guest limit
        client_ip = request.client.host
        guest = db.query(models.GuestUsage).filter(models.GuestUsage.ip_address == client_ip).first()
        if not guest:
            guest = models.GuestUsage(ip_address=client_ip, count=0)
            db.add(guest)
            db.commit()
            db.refresh(guest)
        if guest.count >= 3:
            raise HTTPException(status_code=403, detail="Guest limit reached (3 extractions). Please Sign Up for unlimited access!")
        guest.count += 1
        db.commit()
    # --- END CREDIT GUARD ---

    import tempfile
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as buffer:
        shutil.copyfileobj(file.file, buffer)
        temp_file = buffer.name
    
    try:
        loop = asyncio.get_running_loop()
        result = await loop.run_in_executor(None, lambda: pipeline.process(temp_file))
        
        # --- SAVE TO HISTORY ---
        if user and "error" not in result:
            from datetime import datetime
            now = datetime.now()
            
            # Extract file type and size
            file_ext = file.filename.split('.')[-1].upper() if '.' in file.filename else 'DOC'
            file.file.seek(0, os.SEEK_END)
            size_bytes = file.file.tell()
            file.file.seek(0)
            file_size_str = f"{(size_bytes / (1024 * 1024)):.2f} MB" if size_bytes > 1024*1024 else f"{(size_bytes / 1024):.1f} KB"

            new_history = models.ExtractionHistory(
                filename=file.filename,
                file_type=file_ext,
                file_size=file_size_str,
                date=now.strftime("%Y-%m-%d"),
                time=now.strftime("%H:%M:%S"),
                data=result,
                user_id=user.id
            )
            db.add(new_history)
            db.commit()
            print(f">>> Saved extraction to history for {user.email}")
        # --- END SAVE TO HISTORY ---

        # Add history info to result
        if user and "error" not in result:
            result["history_id"] = new_history.id
            result["filename"] = new_history.filename
            result["status"] = "success"
            result["credits"] = user.credits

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

    # Create Welcome Notification
    welcome_notif = models.Notification(
        title="Welcome to Scriptant AI! 🚀",
        message=f"Hi {db_user.full_name}, we're glad to have you. You have {db_user.credits} free credits to start extracting!",
        type="success",
        user_id=db_user.id
    )
    db.add(welcome_notif)
    db.commit()

    return {"access_token": access_token, "token_type": "bearer"}

@app.post("/api/auth/login")
def login(user: schemas.UserLogin, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if not db_user or not auth.verify_password(user.password, db_user.hashed_password):
        raise HTTPException(status_code=400, detail="Invalid credentials")
    
    access_token = auth.create_access_token(data={"sub": db_user.email})
    
    # Check if user has any notifications, if not, create a welcome one (for existing users)
    existing_notif = db.query(models.Notification).filter(models.Notification.user_id == db_user.id).first()
    if not existing_notif:
        welcome_notif = models.Notification(
            title="Welcome to Scriptant AI! 🚀",
            message=f"Hi {db_user.full_name or 'there'}, we're glad to have you. You have {db_user.credits} free credits to start extracting!",
            type="success",
            user_id=db_user.id
        )
        db.add(welcome_notif)
        db.commit()

    return {
        "access_token": access_token, 
        "token_type": "bearer",
        "full_name": db_user.full_name,
        "email": db_user.email,
        "credits": db_user.credits,
        "plan_type": db_user.plan_type,
        "username": db_user.username,
        "bio": db_user.bio,
        "location": db_user.location,
        "website": db_user.website,
        "phone_number": db_user.phone_number,
        "gender": db_user.gender,
        "dob": db_user.dob,
        "avatar_url": db_user.avatar_url
    }

@app.post("/api/auth/reset-password")
def reset_password(data: dict, db: Session = Depends(get_db)):
    email = data.get("email")
    new_password = data.get("password")
    
    if not email or not new_password:
        raise HTTPException(status_code=400, detail="Missing email or password")
        
    db_user = db.query(models.User).filter(models.User.email == email).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
        
    db_user.hashed_password = auth.get_password_hash(new_password)
    db.commit()
    return {"message": "Password updated successfully"}

@app.post("/api/auth/profile")
def update_profile(data: dict, db: Session = Depends(get_db), token: str = Depends(oauth2_scheme)):
    user = get_current_user(db, token)
    if not user:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    # Update fields
    if "full_name" in data: user.full_name = data["full_name"]
    if "username" in data: user.username = data["username"]
    if "bio" in data: user.bio = data["bio"]
    if "location" in data: user.location = data["location"]
    if "website" in data: user.website = data["website"]
    if "phone_number" in data: user.phone_number = data["phone_number"]
    if "gender" in data: user.gender = data["gender"]
    if "dob" in data: user.dob = data["dob"]
    
    db.commit()
    db.refresh(user)
    
    return {
        "status": "success",
        "full_name": user.full_name,
        "username": user.username,
        "bio": user.bio,
        "location": user.location,
        "website": user.website,
        "phone_number": user.phone_number,
        "gender": user.gender,
        "dob": user.dob
    }

@app.post("/api/auth/upload-avatar")
async def upload_avatar(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    token: str = Depends(oauth2_scheme)
):
    user = get_current_user(db, token)
    if not user:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    # Create directory if not exists
    avatar_dir = "static/uploads/avatars"
    os.makedirs(avatar_dir, exist_ok=True)
    
    # Secure filename
    file_ext = file.filename.split('.')[-1]
    file_name = f"avatar_{user.id}.{file_ext}"
    file_path = os.path.join(avatar_dir, file_name)
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    # Update DB
    user.avatar_url = f"/static/uploads/avatars/{file_name}"
    db.commit()
    
    return {"status": "success", "avatar_url": user.avatar_url}

@app.delete("/api/auth/delete-account")
def delete_user_account(db: Session = Depends(get_db), token: str = Depends(oauth2_scheme)):
    user = get_current_user(db, token)
    if not user:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    db.delete(user)
    db.commit()
    
    return {"status": "success", "message": "Account deleted successfully"}

@app.get("/api/auth/me", response_model=schemas.UserResponse)
def get_me(current_user: models.User = Depends(get_current_user)):
    return current_user

@app.post("/api/auth/upgrade")
def upgrade_plan(
    plan_data: dict,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    plan_type = plan_data.get("plan_type")
    
    plan_credits = {
        "Basic": 75,
        "Premium": 120,
        "Pro": 500
    }
    
    if plan_type not in plan_credits:
        raise HTTPException(status_code=400, detail="Invalid plan type")
        
    current_user.plan_type = plan_type
    current_user.credits += plan_credits[plan_type]
    db.commit()
    db.refresh(current_user)
    
    return {
        "status": "success",
        "message": f"Upgraded to {plan_type}",
        "new_plan": current_user.plan_type,
        "new_credits": current_user.credits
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

# --- NOTIFICATION ROUTES ---

@app.get("/api/notifications", response_model=list[schemas.NotificationResponse])
def get_notifications(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    if not current_user:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    return db.query(models.Notification).filter(
        models.Notification.user_id == current_user.id
    ).order_by(models.Notification.created_at.desc()).limit(50).all()

@app.post("/api/notifications/{notif_id}/read")
def mark_notification_read(
    notif_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    if not current_user:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    notif = db.query(models.Notification).filter(
        models.Notification.id == notif_id,
        models.Notification.user_id == current_user.id
    ).first()
    
    if not notif:
        raise HTTPException(status_code=404, detail="Notification not found")
    
    notif.is_read = True
    db.commit()
    return {"status": "success"}

@app.post("/api/notifications/admin-broadcast")
def admin_broadcast(
    data: dict,
    db: Session = Depends(get_db)
):
    # In a real app, check if current_user is admin
    # For now, anyone can broadcast for testing
    title = data.get("title", "System Update")
    message = data.get("message", "New features have been added!")
    
    users = db.query(models.User).all()
    for user in users:
        notif = models.Notification(
            title=title,
            message=message,
            type="system",
            user_id=user.id
        )
        db.add(notif)
    
    db.commit()
    return {"status": "success", "reached_users": len(users)}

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

@app.patch("/api/history/{item_id}", response_model=schemas.ExtractionHistoryResponse)
def update_history_item(
    item_id: int,
    item_update: schemas.ExtractionHistoryUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    db_item = db.query(models.ExtractionHistory).filter(
        models.ExtractionHistory.id == item_id,
        models.ExtractionHistory.user_id == current_user.id
    ).first()
    
    if not db_item:
        raise HTTPException(status_code=404, detail="History item not found")
    
    if item_update.filename is not None:
        db_item.filename = item_update.filename
    if item_update.is_favorite is not None:
        db_item.is_favorite = item_update.is_favorite
    if item_update.collection_id is not None:
        db_item.collection_id = item_update.collection_id
        
    db.commit()
    db.refresh(db_item)
    return db_item

# --- COLLECTION ROUTES ---

@app.get("/api/collections", response_model=list[schemas.CollectionResponse])
def get_collections(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    return db.query(models.Collection).filter(models.Collection.user_id == current_user.id).all()

@app.post("/api/collections", response_model=schemas.CollectionResponse)
def create_collection(
    collection: schemas.CollectionCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    db_collection = models.Collection(name=collection.name, user_id=current_user.id)
    db.add(db_collection)
    db.commit()
    db.refresh(db_collection)
    return db_collection

@app.delete("/api/collections/{collection_id}")
def delete_collection(
    collection_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    db_collection = db.query(models.Collection).filter(
        models.Collection.id == collection_id,
        models.Collection.user_id == current_user.id
    ).first()
    
    if not db_collection:
        raise HTTPException(status_code=404, detail="Collection not found")
    
    # Unset collection_id for all items in this collection
    db.query(models.ExtractionHistory).filter(models.ExtractionHistory.collection_id == collection_id).update({models.ExtractionHistory.collection_id: None})
    
    db.delete(db_collection)
    db.commit()
    return {"status": "success", "message": "Collection deleted"}

import re as _re

def _sanitize_text(text: str) -> str:
    """Remove NULL bytes and XML-incompatible control characters from text."""
    if not text:
        return ""
    # Remove null bytes
    text = text.replace('\x00', '')
    # Remove control characters except tab, newline, carriage return
    text = _re.sub(r'[\x01-\x08\x0b\x0c\x0e-\x1f\x7f]', '', text)
    return text.strip()

from docx import Document as DocxDocument
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

@app.post("/api/download/docx")
async def download_docx(data: dict):
    """
    Generate a professional Word document from extraction data.
    """
    doc = DocxDocument()
    
    # 1. Add Title
    filename_title = data.get("filename", "DocVision Extraction")
    title = doc.add_heading(_sanitize_text(filename_title) or 'DocVision - Smart Extraction', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    pages = data.get("data", [])
    for page_idx, page in enumerate(pages):
        # Page Break
        if page_idx > 0:
            doc.add_page_break()
            
        doc.add_heading(f'Page {page.get("page", page_idx+1)}', level=1)
        
        blocks = page.get("blocks", [])
        for block in blocks:
            b_type = block.get("type", "text")
            content = _sanitize_text(block.get("content", "") or "")
            
            try:
                if b_type in ["image", "figure"]:
                    try:
                        img_val = block.get("image") or block.get("content") or ""
                        if "," in img_val:
                            header, encoded = img_val.split(",", 1)
                        else:
                            encoded = img_val
                            
                        image_data = base64.b64decode(encoded)
                        image_stream = io.BytesIO(image_data)
                        doc.add_picture(image_stream, width=Inches(5.0))
                        last_p = doc.paragraphs[-1]
                        last_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        
                        # Add Caption/Extracted text
                        desc = _sanitize_text(block.get("description") or block.get("extracted_text") or "")
                        label = _sanitize_text(block.get("label") or "")
                        if not label and b_type == "image":
                            label = f"Image ({block.get('engine', 'extracted')})"
                            
                        if label:
                            lbl_p = doc.add_paragraph()
                            lbl_run = lbl_p.add_run(label)
                            lbl_run.bold = True
                            lbl_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                            
                        if desc and desc != label:
                            desc_p = doc.add_paragraph()
                            desc_run = desc_p.add_run(desc)
                            desc_run.italic = True
                            desc_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    except Exception as ie:
                        print(f"Word Image Error: {ie}")
                        doc.add_paragraph("[Image could not be embedded]")
                elif b_type == "table":
                    # Add table label then the content (markdown table or text)
                    label_p = doc.add_paragraph()
                    label_run = label_p.add_run("[ TABLE ]")
                    label_run.bold = True
                    if content:
                        # Write table content line by line
                        for line in content.split("\n"):
                            clean_line = _sanitize_text(line)
                            if clean_line:
                                doc.add_paragraph(clean_line)
                else:
                    # Text / Header / Title
                    if not content:
                        continue
                    is_bold = block.get("bold", False) or b_type in ["title", "header"]
                    p = doc.add_paragraph()
                    run = p.add_run(content)
                    if is_bold:
                        run.bold = True
                    if b_type == "title":
                        run.font.size = Pt(16)
                    elif b_type == "header":
                        run.font.size = Pt(14)
            except Exception as block_err:
                print(f"Word block error (skipping): {block_err}")
                continue
                
    # Save to buffer
    target_stream = io.BytesIO()
    doc.save(target_stream)
    target_stream.seek(0)
    
    # Use provided filename or default
    provided_filename = data.get("filename", "DocVision_Export")
    base_filename = provided_filename.rsplit('.', 1)[0] if '.' in provided_filename else provided_filename
    out_filename = f"{base_filename}.docx"

    return StreamingResponse(
        target_stream,
        media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        headers={
            "Content-Disposition": f'attachment; filename="{out_filename}"',
            "Access-Control-Expose-Headers": "Content-Disposition"
        }
    )

# --- MINERU INTEGRATION (PROPER PIPELINE) ---
from src.mineru_pipeline import MinerUPipeline
import uuid

import tempfile
MINERU_OUTPUT_DIR = os.path.join(tempfile.gettempdir(), "mineru_outputs")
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

    # Save uploaded file temporarily to OS temp directory
    pdf_id = str(uuid.uuid4())
    output_dir = os.path.join(MINERU_OUTPUT_DIR, pdf_id)

    try:
        # Save upload to tempfile
        import tempfile
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as buffer:
            shutil.copyfileobj(file.file, buffer)
            temp_path = buffer.name
        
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
    print(f"[LIVE] SCRIPTANT PRO IS LIVE!")
    print(f"[LOCAL] LOCAL:   http://localhost:8000")
    print(f"[NET] NETWORK: http://{local_ip}:8000")
    print("="*50 + "\n")
    uvicorn.run(app, host="0.0.0.0", port=8000)
