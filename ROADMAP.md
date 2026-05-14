# Mathpix-Level OCR System Roadmap

This document outlines the step-by-step plan to transform `DocVision` into a commercial-grade OCR system comparable to Mathpix, based on the user's provided roadmap.

## 🚀 Current Status (2026-01-27)
- **Phase**: Stage 3 (Math Extraction) & Stage 4 (Initial Tables)
- **Backend**: FastAPI (Implemented)
- **Core OCR**: PaddleOCR (Implemented)
- **Math OCR**: `pix2tex` (LaTeX-OCR) integrated in `src/ocr_math.py`.
- **Layout**: PP-Structure (Implemented in `src/layout.py`).

---

## 📅 Development Phases

### ⭐ STAGE 1 & 2: Core Foundation (✅ COMPLETED)
- [x] **Project Setup**: Python, FastAPI structure.
- [x] **Basic OCR**: Text extraction via PaddleOCR.
- [x] **API Endpoint**: `/extract` endpoint working for PDF/Images.

### ⭐ STAGE 3: Advanced Math Formula Extraction (🔄 IN PROGRESS)
**Goal**: accurately detect and convert math equations to LaTeX.
- [x] **Latex Parser**: Integrated `pix2tex` (LaTeX-OCR).
- [ ] **Formula Detection**: Currently relying on `PP-Structure`.
    - *Action*: Evaluate if `PP-Structure` is sufficient. If not, train/use YOLOv8 for detecting small inline math.
- [ ] **Handwriting Support**: Test `TrOCR` for handwritten math (Future).

### ⭐ STAGE 4: Tables & Diagrams (🔄 IN PROGRESS)
**Goal**: Detect tables and diagrams, converting them to structured formats.
- [x] **Table Extraction**:
    - *Native PDFs*: `Camelot` (Implemented).
    - *Images*: `PP-Structure` Table (Implemented).
- [ ] **Diagram Understanding**:
    - *Current*: `PaliGemma-3b` (VLM) describes figures.
    - *Plan*: Use **YOLOv8** to detect arrows, boxes, and flowcharts for vector reconstruction.

### ⭐ STAGE 5: Layout Reconstruction (High Precision)
**Goal**: "Digital Twin" output that preserves exact formatting.
- [x] **Native PDF Layout**: `PyMuPDF` extraction (Implemented in `pdf_native.py`).
- [ ] **OCR Layout Alignment**: Improve `LayoutSorter` in `src/layout.py` to handle multi-column complex layouts.
- [ ] **Font/Style Matching**: Heuristics to approximate font sizes and weights in output.

### ⭐ STAGE 6: Export Engines
**Goal**: Support multiple output formats.
- [x] **Markdown**: Implemented (`.md`).
- [x] **JSON**: Implemented (`.json`).
- [ ] **Word (.docx)**: Need to build `src/exporters/docx_exporter.py` using `python-docx`.
- [ ] **LaTeX (.tex)**: Need to build `src/exporters/latex_exporter.py`.
- [ ] **HTML**: Need to build `src/exporters/html_exporter.py`.

### ⭐ STAGE 7: Modern Frontend (React + Tailwind)
**Goal**: Professional Web UI.
- [ ] **Initialize React App**: Create `frontend/` directory with Vite + React + Tailwind.
- [ ] **Features**:
    - Drag & Drop Upload
    - Split-screen Preview (Image vs Markdown/LaTeX)
    - Math Editor (MathLive or similar)
    - Export Buttons

### ⭐ STAGE 8: Product Launch Readiness
- [ ] **Database**: Integrate MongoDB/PostgreSQL for user accounts.
- [ ] **Authentication**: User Login/Signup.
- [ ] **Billing**: Stripe Integration.

---

## 🛠️ Immediate Next Steps (To-Do)
1.  **Install Missing Tools**: `ultralytics` (YOLOv8) for diagrams.
2.  **Verify Math OCR**: Test `pix2tex` integration on real math screenshots.
3.  **Build Exporters**: Create the Word and LaTeX export modules.
4.  **Frontend Upgrade**: Switch from vanilla HTML/JS to React.
