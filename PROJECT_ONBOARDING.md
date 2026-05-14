# Project Onboarding & Developer Guide - DocVision

Welcome to the DocVision (Scriptant Pro) codebase. This guide will help you understand the project structure and get your development environment ready.

## 1. Project Directory Structure

```text
DocVision/
├── backend/                # FastAPI Application Root
│   ├── src/                # Core Logic (AI Pipelines, Auth, Database)
│   │   ├── models.py       # SQLAlchemy Database Models
│   │   ├── pipeline.py     # Main Document Processing Logic
│   │   ├── mineru_pipeline.py # Advanced 10-step extraction logic
│   │   ├── auth.py         # JWT and Hashing utilities
│   │   └── engines.py      # AI Model Initialization
│   ├── static/             # Legacy App Files (HTML/JS/CSS)
│   ├── main.py             # Entry Point & API Routing
│   └── requirements.txt    # Python Dependencies
├── frontend/               # React SPA Root (Vite + TS)
│   ├── src/
│   │   ├── components/     # UI Components (Shadcn UI)
│   │   ├── pages/          # Application Views
│   │   ├── lib/            # Utilities (API Client, helper functions)
│   │   └── App.tsx         # Main Routing and Layout
│   ├── tailwind.config.ts  # Styling Configuration
│   └── package.json        # Frontend Dependencies
├── scratch/                # Utility & Debugging Scripts
└── README.md               # Quick Start Guide
```

## 2. Local Environment Setup

### Backend (Python)
1.  Navigate to `/backend`.
2.  Create a virtual environment: `python -m venv venv`.
3.  Activate it: `venv\Scripts\activate` (Windows).
4.  Install dependencies: `pip install -r requirements.txt`.
5.  Install MinerU (Required for advanced pipeline):
    `pip install -U "mineru[all]" --extra-index-url https://wheels.paddlepaddle.org.cn/whl/stable/cpu/`
6.  Set up Environment Variables (Create a `.env` file in `/backend`):
    - `DATABASE_URL`: PostgreSQL connection string.
    - `SECRET_KEY`: Random string for JWT signing.
7.  Run the server: `python main.py`.

### Frontend (React)
1.  Navigate to `/frontend`.
2.  Install dependencies: `npm install` or `bun install`.
3.  Start the development server: `npm run dev`.

## 3. Development Workflow

- **Backend Changes**: When modifying AI models in `src/engines.py`, remember that model weights are loaded on startup. Restart the server to apply changes.
- **Frontend Changes**: Vite provides Hot Module Replacement (HMR). Changes to components will reflect instantly.
- **Database Migrations**: We use custom scripts in `backend/scratch` to manage schema changes. Run `python scratch/migrate_db_tables.py` after adding new columns to `models.py`.

## 4. Coding Standards

- **Python**: Follow PEP 8. Use type hints for all API functions and service logic.
- **TypeScript**: Avoid `any`. Define interfaces in `src/types` or within component files for local state.
- **API Communication**: Always use the `lib/api-client.ts` (or equivalent) to ensure JWT headers are attached automatically.

## 5. Troubleshooting Common Issues

- **Model Loading Hangs**: The first run will download several GBs of model weights (PaddleOCR, YOLO, UniMERNet). Ensure a stable internet connection.
- **PostgreSQL Connection Error**: Ensure your PostgreSQL service is running and the credentials in `DATABASE_URL` are correct.
- **MinerU Missing**: If `/mineru-parse` returns a 500 error, ensure `mineru` command is available in your system's PATH.
