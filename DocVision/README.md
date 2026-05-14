# Scriptant - Unified Scientific Document Intelligence

Scriptant is a high-performance, offline-capable document extraction and authoring suite designed for scientific and mathematical research. It combines the powerful **Scriptant Engine** (formerly DocVision) with a modern **Scriptant Web** interface.

## 🚀 The Scriptant Suite

Scriptant is composed of two primary products:
1. **Scriptant Web**: A high-fidelity landing page and marketing hub for the Scriptant ecosystem.
2. **Scriptant Pro (App)**: The core document extraction tool for analyzing PDFs, images, and scientific documents.

---

## ✨ Features

- **Full Offline Processing**: No external API keys required. All models run locally on your machine.
- **Intelligent Layout Analysis**: Automatically detects Text, Tables, Equations, and Figures using `PP-Structure`.
- **High-Accuracy OCR**: Powered by PaddleOCR for printed text and handwriting.
- **Scientific Formula Extraction**: Converts complex equations directly into LaTeX using Qwen2.5-VL and Pix2Tex.
- **Structural Table Extraction**: Preserves row/column hierarchies for seamless research data extraction.
- **Multi-Format Support**: Works with PDFs, Images, and DOCX documents.

---

## 🛠️ Project Structure

The project is organized into a unified codebase:

- `/frontend`: The Scriptant Web landing page (React + Vite).
- `/static`: The Scriptant Pro (App) user interface.
- `/src`: The core Scriptant Engine (Python backend).
- `main.py`: The unified entry point serving both the Website and the App.

---

## 🚦 Getting Started

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Prepare the Frontend
The frontend assets are pre-built in `frontend/dist`. To rebuild:
```bash
cd frontend
npm install
npm run build
```

### 3. Start the Scriptant Product
Run the unified server:
```bash
python main.py
```

- **Landing Page**: [http://localhost:8000/](http://localhost:8000/)
- **OCR App**: [http://localhost:8000/app](http://localhost:8000/app)
- **API Docs**: [http://localhost:8000/docs](http://localhost:8000/docs)

---

## 📖 Extraction Logic & Models

For a deep dive into how the AI pipeline works, see the [Scriptant Model Usage Guide](MODEL_USAGE_GUIDE.md).

---

## 📝 License
Proprietary - Scriptant Research & Development.
