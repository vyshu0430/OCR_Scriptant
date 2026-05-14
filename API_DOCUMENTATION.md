# API Documentation - DocVision (Scriptant Pro)

This document provides technical details for all REST API endpoints available in the DocVision backend.

## 1. Authentication Endpoints

All endpoints except registration and login require a valid JWT Bearer Token in the `Authorization` header.

### **Register**
- **URL**: `/api/auth/register`
- **Method**: `POST`
- **Payload**:
    ```json
    {
      "full_name": "John Doe",
      "email": "john@example.com",
      "password": "securepassword123"
    }
    ```
- **Response**: `200 OK` with `Token` object.

### **Login**
- **URL**: `/api/auth/login`
- **Method**: `POST`
- **Payload**:
    ```json
    {
      "email": "john@example.com",
      "password": "securepassword123"
    }
    ```
- **Response**: `200 OK` with Access Token and User Info.

### **Get Current User**
- **URL**: `/api/auth/me`
- **Method**: `GET`
- **Header**: `Authorization: Bearer <token>`
- **Response**: `200 OK` with `UserResponse` object.

---

## 2. Document Extraction

### **Extract Document (Standard)**
- **URL**: `/extract`
- **Method**: `POST`
- **Content-Type**: `multipart/form-data`
- **Parameters**: 
    - `file`: UploadFile (PDF/Image)
- **Logic**: Uses the standard `DocumentPipeline` for general OCR. Saves to user history if authenticated.

### **MinerU Advanced Extraction**
- **URL**: `/mineru-parse`
- **Method**: `POST`
- **Query Params**: `backend` (optional: `auto`, `pdf`, `ocr`, `vlm`, `hybrid`)
- **Logic**: Triggers the 10-step MinerU pipeline including layout detection and formula recognition.

---

## 3. History & Collection Management

### **Get Extraction History**
- **URL**: `/api/history`
- **Method**: `GET`
- **Response**: List of the last 20 extraction items for the authenticated user.

### **Delete History Item**
- **URL**: `/api/history/{item_id}`
- **Method**: `DELETE`

### **Update History Item (Rename/Favorite)**
- **URL**: `/api/history/{item_id}`
- **Method**: `PATCH`
- **Payload**: `{ "filename": "new_name.pdf", "is_favorite": true }`

### **Create Collection**
- **URL**: `/api/collections`
- **Method**: `POST`
- **Payload**: `{ "name": "Research Papers" }`

---

## 4. Business & Subscriptions

### **Upgrade Plan**
- **URL**: `/api/auth/upgrade`
- **Method**: `POST`
- **Payload**: `{ "plan_type": "Pro" }`
- **Logic**: Updates `plan_type` in database and adds credits (Pro: +100, Business: +500).

---

## 5. System Schemas (Internal)

| Schema Name | Fields |
| :--- | :--- |
| **Token** | `access_token`, `token_type` |
| **UserResponse** | `id`, `email`, `full_name`, `credits`, `plan_type`, `created_at` |
| **ExtractionHistoryResponse** | `id`, `filename`, `file_type`, `file_size`, `date`, `time`, `data`, `is_favorite` |

---

## 6. Error Handling

The API uses standard HTTP status codes:
- `200`: Success
- `400`: Bad Request (Validation failed or invalid credentials)
- `401`: Unauthorized (Invalid or missing JWT)
- `404`: Not Found (History item or collection doesn't exist)
- `500`: Internal Server Error (AI pipeline failure)
