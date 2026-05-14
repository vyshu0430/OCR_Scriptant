# System Architecture Documentation - DocVision

This document outlines the high-level architecture, data flow, and component interactions within the DocVision (Scriptant Pro) system.

## 1. High-Level System Overview

DocVision is built on a decoupled Client-Server architecture. The frontend is a modern SPA (Single Page Application) that communicates with a FastAPI-based backend via RESTful APIs.

```mermaid
graph TD
    User([User / Browser])
    
    subgraph Frontend [Frontend - React/Vite]
        UI[UI Components - Shadcn/Tailwind]
        State[State Management - TanStack Query]
        Router[Routing - React Router]
    end
    
    subgraph Backend [Backend - FastAPI]
        API[REST API Endpoints]
        Auth[Auth Middleware - JWT]
        Pipeline[Document Pipeline - MinerU]
        DB_ORM[ORM - SQLAlchemy]
    end
    
    subgraph Infrastructure
        DB[(PostgreSQL)]
        Models[AI Models - Local/GPU]
    end
    
    User <--> UI
    UI <--> State
    State <--> API
    API <--> Auth
    Auth <--> Pipeline
    Pipeline <--> Models
    Pipeline <--> DB_ORM
    DB_ORM <--> DB
```

## 2. Document Processing Workflow (Data Flow)

The core value proposition of DocVision is its multi-stage extraction pipeline.

```mermaid
sequenceDiagram
    participant U as User
    participant F as Frontend
    participant B as Backend (FastAPI)
    participant P as MinerU Pipeline
    participant M as AI Models
    participant D as Database

    U->>F: Upload PDF/Image
    F->>B: POST /extract (with File & JWT)
    B->>B: Validate Token & Credits
    B->>P: Process Document
    
    rect rgb(240, 240, 240)
        note right of P: 10-Step Extraction Process
        P->>M: Layout Detection (YOLO)
        P->>M: OCR (PaddleOCR)
        P->>M: Formula Extraction (UniMERNet)
        P->>M: Table Recognition (RapidTable)
        P->>P: Reconstruct Reading Order
    end
    
    P-->>B: Return Structured JSON/Markdown
    B->>D: Save to ExtractionHistory
    B-->>F: Return Result Data
    F-->>U: Display Extracted Content
```

## 3. Database Schema Design

The relational schema is designed for multi-tenant (user-based) storage of document history and organization.

```mermaid
erDiagram
    USERS ||--o{ EXTRACTIONS : "owns"
    USERS ||--o{ COLLECTIONS : "owns"
    COLLECTIONS ||--o{ EXTRACTIONS : "contains"
    
    USERS {
        int id PK
        string email UK
        string full_name
        string hashed_password
        int credits
        string plan_type "Free/Pro/Business"
        datetime created_at
    }
    
    EXTRACTIONS {
        int id PK
        string filename
        string file_type
        string file_size
        string date
        string time
        json data "Full Markdown/Layout JSON"
        boolean is_favorite
        int user_id FK
        int collection_id FK
    }
    
    COLLECTIONS {
        int id PK
        string name
        datetime created_at
        int user_id FK
    }
    
    GUEST_USAGE {
        int id PK
        string ip_address UK
        int count
        datetime last_usage
    }
```

## 4. Key Architectural Decisions

1.  **FastAPI Lifespan Events**: AI models are loaded during the backend startup in a separate thread to ensure the server remains responsive while heavy weights are initialized.
2.  **Stateless Auth**: JWT is used for authentication, allowing the backend to scale easily without session state.
3.  **MinerU Orchestration**: Instead of a monolithic OCR model, the system uses a pipeline of specialized "experts" (YOLO for layout, Paddle for text, UniMERNet for math), coordinated by the `MinerUPipeline` class.
4.  **Static Multi-Serving**: The backend serves both the modern React landing page and a legacy "App" interface (`/static`) to maintain backward compatibility during migration.
5.  **Relational Integrity**: Use of PostgreSQL with Foreign Keys ensures that user history and collections are strictly managed and deleted correctly (Cascading logic in API).
