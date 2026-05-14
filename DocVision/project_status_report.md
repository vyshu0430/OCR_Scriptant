# DocVision Project Analysis

## 1. Project Description
**DocVision** is an advanced, offline-capable document intelligence system designed to convert complex PDF and DOCX documents into high-fidelity structured data (Markdown/HTML) with deep visual understanding. Unlike standard OCR tools, it employs a **Hybrid Pipeline** that selects the best extraction strategy based on the file content.

### Key Capabilities (Refactored State)
*   **Exact Layout Preservation**: Uses Native extraction for PDFs/DOCX to perfectly map text layers, tables, and lists.
*   **Vision-Language Intelligence**: Integrates **PaliGemma-3b (VLM)** to "see" diagrams, describe them, and generate code (Mermaid.js) for flowcharts.
*   **Robust Table Extraction**: Hybrid engine using **Camelot** (lattice) for digital PDFs and **Paddle Structure** (Vision) for image-based tables.
*   **Scientific & Logical Recognition**:
    *   **Math**: LaTeX extraction via **Pix2Tex**.
    *   **Code**: Syntax-aware formatting with indentation preservation.
    *   **Handwriting**: Specialized OCR configuration.
*   **Memory Safety**: Batched processing prevents OOM crashes on large (20+ page) documents.

### Architecture
1.  **Ingestion**: FastAPI receives file -> `main.py`.
2.  **Routing**: `DocumentPipeline` checks file type (Native PDF/DOCX vs Scanned).
3.  **Processing**:
    *   *Digital*: Uses `PdfNativeProcessor` / `DocxNativeProcessor` (PyMuPDF / python-docx).
    *   *Scanned*: Uses `LayoutAnalyzer` (PPStructure) -> `TextRecognizer` (PaddleOCR).
4.  **Enrichment**:
    *   `VLMEngine` analyzes figures.
    *   `_post_process_code` formats programming blocks.
5.  **Output**: JSON response with Base64 page previews and structured Markdown.

---

## 2. Errors Identified & Resolved
During the refactoring process, the following critical issues were identified and fixed:

### A. Critical Backend Crashes (The "No Change" Loop)
1.  **`ModuleNotFoundError: No module named 'langchain.docstore'`**
    *   **Cause**: The `paddlex` library (used by PaddleOCR) relies on an old version of `langchain`. Modern `langchain` (v0.3+) moved `docstore` to a separate community package, breaking the import.
    *   **Fix**: Created a robust **Shim (`src/shim.py`)** that mocks the missing `langchain.docstore` module structure, tricking PaddleX into loading successfully.

2.  **`RuntimeError: PDX has already been initialized`**
    *   **Cause**: Both `PPStructure` (Layout) and `PaddleOCR` (Text) attempt to initialize the generic PaddleX backend. The second initialization throws a fatal error.
    *   **Fix**: Patched `paddlex.repo_manager.core.initialize` in `src/shim.py` to silently swallow this specific error, allowing shared backend usage.

### B. Functional & Quality Issues
3.  **Broken UI Images (Placeholders)**
    *   **Cause**: The new `PdfNativeProcessor` was extracting text perfectly but was NOT rendering the page image for the frontend to display.
    *   **Fix**: Added `page.get_pixmap()` and Base64 encoding to `PdfNativeProcessor`.

4.  **Memory OOM on Large Files**
    *   **Cause**: The original pipeline processed all pages in one loop, holding all large images in RAM.
    *   **Fix**: Implemented **Batch Processing** (`batch_size=2`) with explicit `gc.collect()` to free memory between pages.

5.  **Loss of Formatting (Bold/Italic)**
    *   **Cause**: The original system converted everything to blocks of plain text via OCR.
    *   **Fix**: Implemented **Native Extraction** using `fitz` (PyMuPDF) and `python-docx` to read font flags directly from the file structure.
