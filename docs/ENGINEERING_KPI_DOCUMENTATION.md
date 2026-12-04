# 🚗 AutoCare: Comprehensive Engineering & KPI Technical Documentation

## Executive Overview
**AutoCare** is an enterprise-grade AI-Powered Semantic FAQ Chatbot & Quality Assurance Knowledge Management System tailored for **Maruti Suzuki**'s Mizen Boushi (preventive quality) engineering workflows. 

It provides lightweight, ONNX-accelerated vector embedding search, multi-tiered document and process retrieval, automated PDF structure validation scoring, live knowledge gap analytics, role-based governance, and optional streaming LLM answer synthesis.

This document serves as the **authoritative engineering reference** and **KPI framework** for software engineers, QA leads, and maintainers looking to extend, maintain, or refactor the system.

---

## 1. System & Technical Architecture

```mermaid
graph TD
    Client["🧑‍💻 Frontend Client<br/>(index.html / admin.html)"] -->|REST / Streaming| API["⚡ FastAPI Backend Server<br/>(main.py)"]
    
    subgraph Security & Auth
        API --> Auth["🔐 Authentication & RBAC<br/>(PBKDF2-HMAC-SHA256 + Session Tokens)"]
        Auth --> Users["users.json"]
    end

    subgraph Vector Retrieval Engine
        API --> FastEmbed["🧠 FastEmbed ONNX<br/>(sentence-transformers/all-MiniLM-L6-v2)"]
        FastEmbed --> Cosine["📐 NumPy Cosine Similarity<br/>cos_sim_vector()"]
        Cosine --> KB_FAQ["faqs.json<br/>(55+ Core Q&As)"]
        Cosine --> KB_Docs["documents.json + PDF Store<br/>(Technical Documents)"]
        Cosine --> KB_Proc["autocare_process.json<br/>(Mizen Boushi Guides)"]
    end

    subgraph Knowledge Gap & Audit Analytics
        API --> Audit["📜 audit_log.json"]
        API --> Gaps["📊 unanswered_queries.log"]
        API --> Activity["📈 dashboard_activity.json"]
    end

    subgraph LLM RAG Synthesis
        API -->|Optional| OpenAI["🤖 OpenAI RAG Engine<br/>(gpt-5.6-sol / RAG Streaming)"]
    end
```

### Technical Stack Summary

| Domain | Technology / Library | Purpose & Specification |
|---|---|---|
| **Core Framework** | FastAPI 0.140+ / Uvicorn | High-performance asynchronous REST API server |
| **Embedding Engine** | FastEmbed (ONNX Runtime) | Model: `sentence-transformers/all-MiniLM-L6-v2` (384 dimensions) (~100MB RAM footprint) |
| **Vector Ops** | NumPy | In-memory cosine similarity matrix operations |
| **Document Processing** | PyPDF | PDF text extraction, page parsing, pointer scoring |
| **RAG / LLM Synthesis** | OpenAI API (`gpt-5.6-sol`) | Optional grounded response generation & NDJSON streaming |
| **Authentication** | PBKDF2-HMAC-SHA256 | Password hashing (180,000 iterations) & signed session tokens |
| **Frontend Stack** | Vanilla HTML5 / CSS3 / ES6 JS | Zero-dependency responsive client interfaces |

---

## 2. Key Performance Indicators (KPIs) & Operational Metrics Framework

The AutoCare platform tracks **5 Core Key Performance Indicators (KPIs)** across vector precision, knowledge coverage, compliance scoring, support ticket SLAs, and system performance.

```mermaid
pie title AutoCare KPI Target Matrix
    "Match Confidence >= 0.45" : 90
    "Gap Analytics Logged (<0.45)" : 10
```

### KPI 1: Semantic Search Match Confidence ($S_{cos}$)
* **Definition**: Cosine similarity score between the query embedding vector $\mathbf{q}$ and document/FAQ embedding vector $\mathbf{d}$.
* **Mathematical Formula**:
  $$S_{cos}(\mathbf{q}, \mathbf{d}) = \frac{\mathbf{q} \cdot \mathbf{d}}{\|\mathbf{q}\|_2 \|\mathbf{d}\|_2 + 10^{-9}}$$
* **Operational Thresholds**:
  * $S_{cos} \ge 0.45$: **Valid Match**. High/medium confidence response returned.
  * $S_{cos} < 0.45$: **Confidence Fallback Triggered**. Standard fallback response returned and query automatically logged to `unanswered_queries.log` for knowledge base gap resolution.
* **Target KPI**: **$> 90\%$** of incoming user queries resolved with $S_{cos} \ge 0.45$.

### KPI 2: Knowledge Base Gap & Unanswered Query Rate ($R_{gap}$)
* **Definition**: The percentage of user queries that fail confidence thresholds or receive negative user feedback.
* **Mathematical Formula**:
  $$R_{gap} = \left( \frac{N_{\text{unanswered}} + N_{\text{negative\_feedback}}}{N_{\text{total\_queries}}} \right) \times 100$$
* **Target KPI**: **$< 5\%$** gap rate.
* **Resolution SLA**: Gaps logged in `unanswered_queries.log` must be reviewed and resolved by QA Admins within **48 hours**.

### KPI 3: PDF Document Compliance & Quality Score ($S_{doc}$)
* **Definition**: Structural quality score computed during PDF document uploading based on mandatory pointer verification.
* **Required Pointers**: `["Introduction", "Methodology", "Results", "Conclusion", "Safety Warning"]` (20 points each).
* **Mathematical Formula**:
  $$S_{doc} = \left( \frac{\text{Count}(\text{Found Pointers})}{5} \right) \times 100$$
* **Quality Gates**:
  * $S_{doc} < 60$: **Rejected Submission**. Document remains in `Draft` state and cannot be submitted for QA Approval.
  * $S_{doc} \ge 60$: **Submission Eligible**. Document can be submitted for approval (`Pending QA Approval`).

### KPI 4: Support Escalation SLA & Overdue Ticket Rate ($R_{overdue}$)
* **Definition**: Open support tickets remaining in `New` or `In Progress` status for $\ge 48$ hours.
* **Overdue Rule**:
  $$\text{Age}_{\text{hours}} = \frac{\text{Current\_Time} - \text{Ticket\_Timestamp}}{3600} \ge 48$$
* **Target KPI**: **0 overdue tickets** ($100\%$ resolved within 48 hours).

### KPI 5: Runtime Latency & Memory Footprint
* **Embedding Inference Latency**: Target **$< 50$ ms** on standard CPU.
* **RAM Memory Footprint**: Target **$< 150$ MB RAM** utilizing FastEmbed ONNX Runtime (vs PyTorch $> 500$ MB).

---

## 3. Data Storage & Schema Specifications

AutoCare uses structured JSON flat-file storage for lightweight portability. All storage operations are thread-safe and isolated in `d:\AutoCare\backend`.

```mermaid
erDiagram
    USERS ||--o{ AUDIT_LOG : actions
    USERS ||--o{ DOCUMENTS : uploads
    DOCUMENTS ||--o{ UPLOADS_FILE : stores
    FAQS ||--o{ UNANSWERED_LOG : gap_matches
    ESCALATIONS }|--|| USERS : assigned_dept
```

### Detailed File Registry

| File Name | Location | Primary Purpose | Key Fields |
|---|---|---|---|
| `faqs.json` | `backend/` | Knowledge Base (Q&A pairs) | `question`, `answer`, `department` |
| `documents.json` | `backend/` | Technical PDF Metadata Library | `id`, `name`, `model`, `team`, `category`, `approval_state`, `score`, `pages` |
| `uploads/` | `backend/uploads/` | Stored PDF Source Files | UUID-prefixed file binaries |
| `escalations.json` | `backend/` | Customer & Support Tickets | `id`, `name`, `email`, `phone`, `query`, `department`, `status`, `timestamp` |
| `users.json` | `backend/` | User Directory & Roles | `id`, `username`, `name`, `role`, `department`, `password_hash`, `active` |
| `admin_settings.json` | `backend/` | Platform Configuration | `models`, `teams`, `categories`, `engineering_upload_requires_qa_approval` |
| `unanswered_queries.log` | `backend/` | Knowledge Gap & Feedback Log | Timestamped log lines (`Unanswered Query` / `Negative Feedback`) |
| `audit_log.json` | `backend/` | Admin Audit Trail (Last 1000) | `id`, `timestamp`, `actor`, `role`, `action`, `target`, `details` |

---

## 4. Role-Based Access Control (RBAC) Architecture

AutoCare enforces strict Role-Based Access Control (RBAC) via FastAPI dependencies (`require_permission`).

```mermaid
graph LR
    User["Request Principal"] --> CheckRole{"Role Check"}
    CheckRole -->|QA Admin| QAAdmin["Full Access (view, upload, admin, approve, configure)"]
    CheckRole -->|QA| QA["QA Access (view, upload)"]
    CheckRole -->|Engineering| Eng["Engineering Access (view, upload)"]
    CheckRole -->|Production| Prod["Production Access (view)"]
    CheckRole -->|Parts Quality| PQ["Parts Quality Access (view)"]
```

### Permission Matrix

| Role | `view` | `upload` | `approve` | `admin` | `configure` | Primary Domain |
|---|:---:|:---:|:---:|:---:|:---:|---|
| **QA Admin** | ✅ | ✅ | ✅ | ✅ | ✅ | Full administrative governance & configuration |
| **QA** | ✅ | ✅ | ❌ | ❌ | ❌ | Quality Assurance review and upload |
| **Engineering** | ✅ | ✅ | ❌ | ❌ | ❌ | Part specifications and technical engineering uploads |
| **Production** | ✅ | ❌ | ❌ | ❌ | ❌ | Assembly & manufacturing process reference |
| **Parts Quality** | ✅ | ❌ | ❌ | ❌ | ❌ | Part defect and inspection procedure reference |

---

## 5. Complete API Reference & Data Contracts

### 5.1 Authentication & User Management
* **`POST /api/auth/login`**: Authenticates credentials and returns a signed HMAC token.
  * **Payload**: `{"username": "qa_admin", "password": "..."}`
  * **Response**: `{"token": "...", "user": {...}}`
* **`GET /api/admin/users`**: List all users (Requires `admin` permission).
* **`POST /api/admin/users`**: Create a new user account.

### 5.2 Semantic Search & Streaming Chat
* **`POST /chat`**: Synchronous FAQ & Document retrieval endpoint.
  * **Request**:
    ```json
    {
      "query": "What are the rules for DRBFM design review?",
      "history": [{"role": "user", "content": "..."}],
      "model": "Model 1",
      "document_id": "all"
    }
    ```
  * **Response**:
    ```json
    {
      "answer": "...",
      "matched_question": "...",
      "confidence": 0.85,
      "sources": ["..."],
      "citations": [...]
    }
    ```
* **`POST /chat/stream`**: Real-time NDJSON event stream delivering tokens as generated.

### 5.3 PDF Upload & Document Workflow
* **`POST /api/documents/upload`**: Uploads PDF, evaluates compliance score ($S_{doc}$), extracts pages, and creates a draft record.
* **`PUT /api/documents/{id}/submit`**: Transitions document from `Draft` to `Pending QA Approval` (Requires score $\ge 60$).
* **`PUT /api/documents/{id}/approval`**: Updates state to `Approved` or `Rejected` with review comments (Requires `approve` permission).
* **`GET /api/documents/{id}/preview`**: Streams raw PDF binary with `Content-Disposition: inline` for browser viewing.

### 5.4 Support Escalation & Knowledge Gap Analytics
* **`GET /api/unanswered`**: Retrieves parsed unanswered queries and negative feedback events.
* **`POST /api/unanswered/remove`**: Clears a resolved gap entry from `unanswered_queries.log`.
* **`POST /api/escalation`**: Submits user escalation support ticket.
* **`PUT /api/escalation`**: Updates ticket status (`New`, `In Progress`, `Resolved`).

---

## 6. Engineering Modification & Maintenance Guide

### 6.1 How to Replace JSON Persistence with PostgreSQL / Supabase
To migrate from JSON flat files to a relational database:
1. **Schema Migration**:
   - Create tables: `faqs`, `documents`, `escalations`, `users`, `audit_logs`.
   - Install `pgvector` extension in PostgreSQL. Add vector column to `faqs` and `documents`:
     ```sql
     CREATE EXTENSION IF NOT EXISTS vector;
     ALTER TABLE faqs ADD COLUMN embedding vector(384);
     ```
2. **Replace Data Access in `main.py`**:
   - Swap `FAQS` list initialization with SQLAlchemy / AsyncPG query.
   - Vector similarity search can be offloaded directly to Postgres:
     ```sql
     SELECT question, answer, 1 - (embedding <=> :query_vec) AS similarity
     FROM faqs
     ORDER BY similarity DESC
     LIMIT 5;
     ```

### 6.2 How to Upgrade Embedding Models
To switch from `all-MiniLM-L6-v2` (384 dimensions) to another FastEmbed or HuggingFace model (e.g. `BAAI/bge-small-en-v1.5`):
1. Modify line ~222 in `main.py`:
   ```python
   embedding_model = TextEmbedding("BAAI/bge-small-en-v1.5")
   ```
2. Update vector shape initializations in `lightweight_embedding` or fallback functions if dimensions change.
3. Restart server to trigger automatic index re-computation (`encode_texts`).

### 6.3 How to Customize PDF Structure Quality Scoring
To modify or add required document sections:
1. Locate `REQUIRED_POINTERS` in `main.py` (line ~1314):
   ```python
   REQUIRED_POINTERS = ["Introduction", "Methodology", "Results", "Conclusion", "Safety Warning", "DRBFM Matrix"]
   ```
2. Adjust minimum score threshold in `submit_document_for_approval` (line ~1470) as required.

---

## 7. Verification & Deployment Guidelines

### 7.1 Running Locally
```bash
# Backend Execution (Port 8000)
cd backend
pip install -r requirements.txt
python main.py

# Frontend Execution (Port 3000)
cd frontend
python -m http.server 3000
```

### 7.2 Environment Configuration (`.env`)
```env
API_KEY=admin-secret-key
AUTH_SECRET=admin-secret-key
OPENAI_API_KEY=sk-... # Optional for LLM synthesis
OPENAI_MODEL=gpt-5.6-sol
PORT=8000
```

### 7.3 Health Check Verification
Verify system operation by curling the root endpoint:
```bash
curl http://127.0.0.1:8000/
# Expected: {"status": "ok", "message": "AutoCare QA Assistant API is running."}
```

---
*Documentation maintained by Maruti Suzuki AutoCare Core Engineering Team.*
