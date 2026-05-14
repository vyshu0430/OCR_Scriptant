# Tech Stack Documentation - DocVision (Scriptant Pro)

This document provides a comprehensive overview of the technologies, frameworks, and libraries used in the DocVision (Scriptant Pro) project.

## 1. Core Frameworks & Runtime

| Layer | Technology | Version | Description |
| :--- | :--- | :--- | :--- |
| **Backend** | [FastAPI](https://fastapi.tiangolo.com/) | `^0.109.0` | High-performance Python web framework for building APIs. |
| **Frontend** | [React](https://reactjs.org/) | `^18.3.1` | UI library for building the web application. |
| **Frontend Build Tool** | [Vite](https://vitejs.dev/) | `^5.4.19` | Next-generation frontend tool for fast development and builds. |
| **Runtime (Backend)** | Python | `^3.10` | Primary programming language for AI and backend services. |
| **Language (Frontend)** | [TypeScript](https://www.typescriptlang.org/) | `^5.8.3` | Typed superset of JavaScript for enhanced developer experience. |

## 2. AI & Document Extraction (The "MinerU" Pipeline)

The project utilizes a state-of-the-art OCR and document parsing pipeline, integrating multiple specialized models.

| Component | Library/Model | Description |
| :--- | :--- | :--- |
| **Layout Detection** | [DocLayout-YOLO](https://github.com/skm-skm/DocLayout-YOLO) | YOLO-based model for identifying document regions (text, tables, images). |
| **Text Recognition** | [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) | Industry-standard OCR for high-accuracy text recognition. |
| **Table Extraction** | [RapidTable](https://github.com/RapidAI/RapidTable) | Specialized model for detecting and reconstructuring table structures. |
| **Formula Recognition** | [UniMERNet](https://github.com/opendatalab/UniMERNet) | High-fidelity LaTeX formula extraction from images/PDFs. |
| **PDF Parsing** | [PyMuPDF (fitz)](https://pymupdf.readthedocs.io/) | Native PDF text and image extraction. |
| **Language Detection** | [fast-langdetect](https://github.com/ZAID-SARTAJ/fast-langdetect) | High-speed language identification for multi-lingual support. |
| **VLM Integration** | [Transformers (HuggingFace)](https://huggingface.co/docs/transformers/index) | Vision-Language Models (e.g., PaliGemma) for semantic understanding. |

## 3. Database & Persistence

| Component | Technology | Description |
| :--- | :--- | :--- |
| **Database** | [PostgreSQL](https://www.postgresql.org/) | Robust relational database for user data and extraction history. |
| **ORM** | [SQLAlchemy](https://www.sqlalchemy.org/) | Python SQL toolkit and Object Relational Mapper. |
| **Migrations** | Custom Scripts | Python-based migration scripts (found in `backend/scratch`). |
| **Caching** | Local memory / OS Temp | Temporary storage for file processing. |

## 4. Frontend Ecosystem

| Category | Library | Description |
| :--- | :--- | :--- |
| **Styling** | [Tailwind CSS](https://tailwindcss.com/) | Utility-first CSS framework for rapid UI development. |
| **UI Components** | [Shadcn UI](https://ui.shadcn.com/) | High-quality, accessible React components built on Radix UI. |
| **State Management** | [TanStack Query](https://tanstack.com/query/latest) | Powerful asynchronous state management for API data. |
| **Animations** | [Framer Motion](https://www.framer.com/motion/) | Production-ready motion library for React. |
| **Form Handling** | [React Hook Form](https://react-hook-form.com/) | Performant forms with validation via [Zod](https://zod.dev/). |
| **Icons** | [Lucide React](https://lucide.dev/) | Beautifully simple, pixel-perfect icons. |

## 5. Security & Middleware

| Feature | Technology | Implementation |
| :--- | :--- | :--- |
| **Authentication** | JWT (JSON Web Tokens) | Secure stateless authentication using `PyJWT`. |
| **Password Hashing** | [bcrypt](https://pypi.org/project/bcrypt/) | Industry-standard password hashing algorithm. |
| **CORS** | FastAPI Middleware | Configured to allow cross-origin requests from the frontend. |
| **Static Files** | FastAPI StaticFiles | Serving frontend assets and legacy app files via `/assets` and `/static`. |

## 6. Development & Testing

| Tool | Usage |
| :--- | :--- |
| **ESLint** | Frontend code linting and quality assurance. |
| **Vitest** | Frontend unit and integration testing. |
| **Pytest** | Backend testing (indicated by `backend/tests` directory). |
| **Uvicorn** | ASGI server for serving the FastAPI application. |
