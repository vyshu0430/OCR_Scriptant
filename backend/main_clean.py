from fastapi import FastAPI, UploadFile, File
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import os
import shutil
import traceback

from advanced_pipeline import AdvancedPipeline

# Init
try:
    pipeline = AdvancedPipeline()
    print("✅ Pipeline Ready")
except Exception as e:
    print(f"❌ Pipeline Init Failed: {e}")
    traceback.print_exc()
    pipeline = None

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

if os.path.exists("static"):
    app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def home():
    if os.path.exists("static/index.html"):
        return FileResponse('static/index.html')
    return {"status": "ready"}

@app.post("/extract")
async def extract(file: UploadFile = File(...)):
    if not pipeline:
        return JSONResponse(status_code=500, content={"status":"error", "error":"Pipeline Down"})
    
    path = f"tmp_{file.filename}"
    try:
        with open(path, "wb") as f:
            shutil.copyfileobj(file.file, f)
            
        print(f"Processing {file.filename}...")
        result = pipeline.process(path)
        
        # The frontend expects { "status": "success", "data": [ pages ] }
        # AdvancedPipeline.process returns { "pages": [ ... ] }
        return {
            "status": "success",
            "data": result["pages"]
        }
        
    except Exception as e:
        traceback.print_exc()
        return JSONResponse(status_code=500, content={"status":"error", "error":str(e)})
    finally:
        if os.path.exists(path):
            os.remove(path)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
