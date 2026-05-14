# MinerU Integration Guide

## Overview

DocVision now includes **MinerU**, a production-grade document extraction pipeline that follows a structured 10-step process for maximum accuracy.

## 🔄 The 10-Step Pipeline

### 1️⃣ Document Layout Detection
- **Model**: DocLayout-YOLO
- **Purpose**: Identifies headings, paragraphs, tables, images, footnotes, captions, page numbers
- **Type**: Object Detection (Computer Vision)

### 2️⃣ Text Extraction (Digital PDFs)
- **Libraries**: pdfminer.six, pypdf, pdftext, pypdfium2
- **Purpose**: Direct text extraction from text-based PDFs
- **Type**: Rule-based (no ML)

### 3️⃣ OCR - Text Recognition (Scanned PDFs)
- **Model**: PaddleOCR, PaddleOCR2Pytorch
- **Purpose**: Converts scanned images to text (109 languages)
- **Type**: Deep Learning OCR (CNN + Transformer)

### 4️⃣ Table Detection & Structure
- **Model**: RapidTable, TableStructureRec
- **Purpose**: Extracts tables with rows, columns, headers
- **Type**: Table structure recognition

### 5️⃣ Formula Recognition
- **Model**: UniMERNet
- **Purpose**: Converts math equations to LaTeX
- **Type**: Vision → LaTeX deep learning

### 6️⃣ Image Extraction
- **Logic**: Layout detection + rule-based cropping
- **Purpose**: Extracts images and captions separately

### 7️⃣ Language Detection
- **Library**: fast-langdetect
- **Purpose**: Auto-detects document language for OCR

### 8️⃣ Vision-Language Models (VLM)
- **Models**: Vision-Language Transformers
- **Purpose**: Semantic understanding, reduced hallucinations
- **Backends**: `vlm`, `hybrid`

### 9️⃣ Reading Order & Structure
- **Logic**: Spatial heuristics + ML-assisted ordering
- **Purpose**: Builds logical reading order, sections, hierarchy

### 🔟 Post-processing & Cleaning
- **Logic**: Rule-based filters + frequency heuristics
- **Purpose**: Removes headers, footers, page numbers, noise

---

## 🚀 Usage

### API Endpoint

```http
POST /mineru-parse
Content-Type: multipart/form-data

Parameters:
  - file: PDF file (required)
  - backend: Processing backend (optional, default: "auto")
```

### Backend Options

| Backend | Description | Use Case | Speed |
|---------|-------------|----------|-------|
| `auto` | Automatic selection | General purpose | ⚡⚡⚡ |
| `pdf` | PDF-based extraction | Digital PDFs with text | ⚡⚡⚡⚡ |
| `ocr` | OCR-based | Scanned documents | ⚡⚡ |
| `vlm` | Vision-Language Model | Complex layouts, highest accuracy | ⚡ |
| `hybrid` | Combination of methods | Mixed documents | ⚡⚡ |

### Examples

#### 1. Using cURL (Auto Backend)

```bash
curl -X POST http://localhost:8000/mineru-parse \
  -F "file=@document.pdf"
```

#### 2. Using cURL (Specific Backend)

```bash
# For scanned documents
curl -X POST "http://localhost:8000/mineru-parse?backend=ocr" \
  -F "file=@scanned.pdf"

# For complex academic papers
curl -X POST "http://localhost:8000/mineru-parse?backend=vlm" \
  -F "file=@research_paper.pdf"

# For simple text PDFs (fastest)
curl -X POST "http://localhost:8000/mineru-parse?backend=pdf" \
  -F "file=@report.pdf"
```

#### 3. Using Python

```python
import requests

# Upload file
with open("document.pdf", "rb") as f:
    response = requests.post(
        "http://localhost:8000/mineru-parse",
        files={"file": f},
        params={"backend": "hybrid"}
    )

result = response.json()

if result["status"] == "success":
    print("✓ Extraction successful!")
    print(f"Output folder: {result['output_folder']}")
    print(f"Markdown content: {result['data']['markdown'][:500]}...")
else:
    print(f"✗ Error: {result['error']}")
```

#### 4. Using JavaScript (Fetch API)

```javascript
const formData = new FormData();
formData.append('file', fileInput.files[0]);

const response = await fetch('http://localhost:8000/mineru-parse?backend=auto', {
  method: 'POST',
  body: formData
});

const result = await response.json();

if (result.status === 'success') {
  console.log('Markdown:', result.data.markdown);
  console.log('Images:', result.data.assets.images);
  console.log('Tables:', result.data.assets.tables);
}
```

---

## 📦 Response Format

### Success Response

```json
{
  "status": "success",
  "message": "PDF parsed successfully via MinerU (auto backend)",
  "pdf_id": "uuid-here",
  "output_folder": "mineru_outputs/uuid-here",
  "data": {
    "markdown": "# Document Title\n\nExtracted content...",
    "layout": { ... },
    "assets": {
      "images": ["images/fig1.png", "images/fig2.png"],
      "tables": ["tables/table1.html"],
      "formulas": ["formulas/eq1.tex"]
    }
  },
  "metadata": {
    "pages": 10,
    "language": "en",
    "processing_time": 12.5
  }
}
```

### Error Response

```json
{
  "status": "error",
  "error": "MinerU processing timeout (>5 minutes)",
  "details": { ... }
}
```

---

## 🔧 Configuration

### Environment Variables

```bash
# Optional: Set MinerU cache directory
export MINERU_CACHE_DIR=/path/to/cache

# Optional: Enable debug logging
export MINERU_DEBUG=1
```

### Custom Backend Configuration

Edit `src/mineru_pipeline.py` to customize:

```python
# Adjust timeout (default: 300 seconds)
timeout=600  # 10 minutes for large PDFs

# Change layout model
--layout-model doclayout_yolo_v2

# Disable formula recognition (faster)
--formula-enable false
```

---

## 🆚 MinerU vs Original Pipeline

| Feature | Original Pipeline | MinerU Pipeline |
|---------|------------------|-----------------|
| Layout Detection | PP-Structure | DocLayout-YOLO (better) |
| Table Extraction | Camelot + TATR | RapidTable (faster) |
| Formula Recognition | Pix2Tex + Nougat | UniMERNet (more accurate) |
| Reading Order | Basic sorting | ML-assisted ordering |
| Language Support | Limited | 109 languages |
| Post-processing | Manual | Automatic noise removal |
| VLM Support | Qwen2.5-VL (manual) | Integrated VLM backend |

---

## 🐛 Troubleshooting

### MinerU not found

```bash
# Install MinerU
uv pip install "mineru[all]" --system

# Verify installation
mineru --version
```

### Processing timeout

For large PDFs (>100 pages), increase timeout in `src/mineru_pipeline.py`:

```python
timeout=600  # 10 minutes
```

### Out of memory

Use lighter backend:

```bash
curl -X POST "http://localhost:8000/mineru-parse?backend=pdf" \
  -F "file=@large.pdf"
```

---

## 📊 Performance Tips

1. **Use `pdf` backend for digital PDFs** (10x faster than OCR)
2. **Use `ocr` backend only for scanned documents**
3. **Use `vlm` backend for complex academic papers** (highest accuracy)
4. **Use `hybrid` for mixed documents** (balance of speed and accuracy)
5. **Process in batches** for multiple files

---

## 🔗 Integration with Frontend

Update your frontend to add backend selection:

```html
<select id="backend">
  <option value="auto">Auto (Recommended)</option>
  <option value="pdf">PDF (Fast)</option>
  <option value="ocr">OCR (Scanned)</option>
  <option value="vlm">VLM (Accurate)</option>
  <option value="hybrid">Hybrid (Balanced)</option>
</select>
```

```javascript
const backend = document.getElementById('backend').value;
const response = await fetch(`/mineru-parse?backend=${backend}`, {
  method: 'POST',
  body: formData
});
```

---

## 📚 Additional Resources

- [MinerU Documentation](https://github.com/opendatalab/MinerU)
- [DocLayout-YOLO Paper](https://arxiv.org/abs/2410.12628)
- [UniMERNet Paper](https://arxiv.org/abs/2404.15254)
