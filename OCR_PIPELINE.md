# The MinerU OCR Pipeline - Deep Dive

This document explains the complex, 10-step document extraction logic implemented in DocVision, which sets it apart from standard OCR solutions.

## 1. Pipeline Overview
The DocVision extraction engine (specifically the `MinerUPipeline`) does not just "read text." It performs a semantic reconstruction of the document using a specialized model ensemble.

## 2. The 10-Step Extraction Process

### Step 1: Document Layout Detection
- **Model**: `DocLayout-YOLO`
- **Logic**: Analyzes the visual structure of the page. It identifies and bounds regions for:
    - Text blocks
    - Tables
    - Figures/Images
    - Mathematical Formulas
    - Headers/Footers
- **Benefit**: Ensures that the reading order is maintained and non-text elements are handled by the correct specialized model.

### Step 2: Native Text Extraction
- **Tools**: `pdfminer.six`, `pypdfium2`
- **Logic**: If the document is a "searchable" PDF, the system extracts the underlying text and font metadata directly. This preserves perfect accuracy for digital-born documents.

### Step 3: OCR - Text Recognition
- **Model**: `PaddleOCR`
- **Logic**: For scanned images or "flattened" PDFs, the system uses PaddleOCR to recognize characters and words. It is optimized for multi-language support (English, Chinese, Hindi, etc.).

### Step 4: Table Detection & Structure Recovery
- **Model**: `RapidTable`
- **Logic**: Detects table borders and cell structures. It converts the visual table into a structured format (HTML or Markdown) while preserving cell alignment and merged cells.

### Step 5: Formula Recognition
- **Model**: `UniMERNet`
- **Logic**: This is a critical feature for scientific documents. It identifies mathematical expressions and converts them into high-quality LaTeX code.

### Step 6: Image Extraction & Cropping
- **Logic**: Figures and diagrams identified in Step 1 are cropped from the original page and saved as high-resolution image assets, with placeholders inserted into the final text.

### Step 7: Language Detection
- **Library**: `fast-langdetect`
- **Logic**: Automatically detects the primary and secondary languages of the document to optimize OCR character sets and post-processing rules.

### Step 8: Vision-Language Model (VLM) Enhancement
- **Models**: PaliGemma / Transformers
- **Logic**: Used in the "VLM" backend mode. It provides semantic context to the extraction, helping to correct OCR errors and describe complex visual elements like charts.

### Step 9: Reading Order & Structure Reconstruction
- **Logic**: Combines the output of all previous steps. It uses spatial heuristics and machine learning to determine the correct linear reading order (e.g., handling multi-column layouts correctly).

### Step 10: Post-processing & Cleaning
- **Logic**: Final cleanup of the output. 
    - Removes duplicate text (headers/footers appearing on every page).
    - Corrects common OCR ligatures.
    - Standardizes the output into a single, clean Markdown file.

## 3. Backend Selection Logic

The pipeline supports multiple "backends" depending on the document type:
- **`auto`**: The system decides the best approach.
- **`pdf`**: Fast, text-only extraction.
- **`ocr`**: Force OCR for all regions (best for low-quality scans).
- **`vlm`**: Maximum accuracy using Vision-Language Models (resource intensive).
- **`hybrid`**: Combines native PDF extraction with OCR for image-based regions.

## 4. Internal Implementation Details
- **Threading**: The pipeline runs in a separate thread (via `loop.run_in_executor`) to prevent blocking the FastAPI event loop during heavy GPU/CPU computation.
- **Artifact Storage**: Extracted assets (images, formulas) are stored in a dedicated directory indexed by a unique `pdf_id`, allowing the frontend to reference them individually.
