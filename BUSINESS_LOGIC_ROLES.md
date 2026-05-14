# Business Logic & Role Permissions - DocVision

This document details the business rules, user tiers, and permission structures implemented in the DocVision platform.

## 1. User Tiers & Plans

DocVision (Scriptant Pro) uses a credit-based monetization model with three distinct plan types:

| Plan Type | Initial Credits | Monthly Reset | Features |
| :--- | :--- | :--- | :--- |
| **Free** | 15 Credits | 15 Credits | Basic OCR, History (20 items), Standard Pipeline. |
| **Pro** | +100 Credits | 100 Credits | Advanced MinerU Pipeline, Unlimited History, Priority Processing. |
| **Business** | +500 Credits | 500 Credits | API Access, VLM Backend enabled, Batch Processing. |

### Credit Deduction Rules
- **Standard OCR**: 1 Credit per document (up to 10 pages).
- **MinerU / Formula Extraction**: 2 Credits per document.
- **VLM-powered Extraction**: 5 Credits per document.
*Note: Credit deduction is currently in "Bypass Mode" for development/testing.*

## 2. Role-Based Permissions

Currently, permissions are tied to the `plan_type` and authentication status.

### **Guest (Unauthenticated)**
- **Permissions**:
    - Access to Landing Page.
    - Limited "Try it now" extraction (limited by IP address tracking in `guest_usage` table).
    - Cannot save history or create collections.

### **Registered User (Free Plan)**
- **Permissions**:
    - Full access to the Dashboard.
    - View/Manage own Extraction History.
    - Create and Manage Collections.
    - Profile management.
    - Base credit limit (15).

### **Pro / Business User**
- **Permissions**:
    - All Registered User permissions.
    - Access to "Advanced" extraction options (VLM, Formula-specific).
    - Increased credit limits.
    - Ability to rename and favorite history items (persistent).

## 3. Core Business Rules

### **Data Privacy & Ownership**
- Extraction data is strictly bound to the `user_id`. One user cannot access another user's extraction history even if they have the `extraction_id`.
- Deleting an account (conceptually) or a collection cascades to associated extraction items.

### **Authentication Security**
- Access is managed via JWT. 
- Tokens are short-lived (expiry controlled in `auth.py`).
- Passwords are never stored in plain text; `bcrypt` salted hashes are used.

### **System Guardrails**
- **Credit Guard**: The system checks if `user.credits > 0` before initiating an expensive AI pipeline (Step found in `main.py` -> `extract_document`).
- **IP Rate Limiting**: Guest usage is tracked in the `guest_usage` table to prevent abuse of the free trial from a single IP address.

## 4. Internal Workflow Rules

1.  **Duplicate Prevention**: Currently, the system allows uploading the same file multiple times, creating new history entries for each.
2.  **File Cleanup**: Uploaded files are saved to a temporary directory and deleted immediately after the AI pipeline completes, regardless of success or failure.
3.  **Graceful Model Loading**: If the AI models are not yet loaded (server just started), the API returns a `503 Service Unavailable` or a custom "loading" status to the frontend.
