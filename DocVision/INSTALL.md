# Scriptant Installation & Setup Guide

Follow these steps to set up your development environment for the **Scriptant** Unified Scientific Document Intelligence suite.

## 1. System Requirements
- **OS**: Windows (Current), Linux, or Mac.
- **Python**: 3.10 (Recommended) or 3.11.
- **Node.js**: v18+ (For Scriptant Web frontend).
- **Git**: Installed.

## 2. Install External Tools (Manual Steps)
You must install these manually if you haven't already:

1.  **Tesseract OCR**:
    - Download: [UB Mannheim Tesseract](https://github.com/UB-Mannheim/tesseract/wiki)
    - Install and add to your System PATH.
2.  **Poppler** (For PDF processing):
    - Download: [Poppler for Windows](https://github.com/oschwartz10612/poppler-windows/releases)
    - Extract and add `bin/` folder to your System PATH.

## 3. Python Dependencies (Scriptant Engine)
We have consolidated all requirements. Run this command in your terminal:

```bash
pip install -r requirements.txt
```

### Key Packages Included:
- **Core Engine**: `fastapi`, `uvicorn`, `python-multipart`
- **OCR Engine**: `paddlepaddle`, `paddleocr`
- **Mathematical AI**: `pix2tex[gui]` (LaTeX-OCR)
- **Object Detection**: `ultralytics` (YOLOv8)
- **Document Handling**: `pymupdf`, `python-docx`
- **AI/ML Core**: `torch`, `transformers`, `scipy`, `numpy`

## 4. Frontend Setup (Scriptant Web)
The modern Scriptant Web landing page is located in the `/frontend` directory.

To prepare the frontend:
```bash
cd frontend
npm install
npm run build
```
The build assets will be automatically picked up by the backend from `frontend/dist`.

## 5. Running the Unified Product

### Start the Unified Backend API & Web Server
```bash
python main.py
```
- **Scriptant Web**: `http://localhost:8000/`
- **Scriptant Pro App**: `http://localhost:8000/app`
- **Backend API**: `http://localhost:8000/docs`

### Run Extraction via CLI
```bash
python extract.py path/to/document.pdf
```

## 6. Verifying Installation
Run the verify script to check all imports and models:
```bash
python verify_refactor.py
```

---
© 2026 Scriptant Product. All Rights Reserved.
