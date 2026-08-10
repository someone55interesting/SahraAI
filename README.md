# 🤖 Sahra AI — Enterprise Autonomous Multi-Modal AI Backend

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.139-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Redis](https://img.shields.io/badge/Redis-7-DC382D?style=for-the-badge&logo=redis&logoColor=white)](https://redis.io/)
[![Ollama](https://img.shields.io/badge/Ollama-Llama_3.1-000000?style=for-the-badge&logo=ollama&logoColor=white)](https://ollama.ai/)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)

**Sahra AI** is an asynchronous, production-ready backend service designed to power an advanced AI assistant ecosystem. Built on top of **FastAPI**, **SQLAlchemy 2.0 (Async)**, **Ollama (Llama 3.1)**, **ChromaDB**, **Redis**, and **ARQ**, Sahra AI delivers real-time streaming WebSocket chat, multi-document RAG (Retrieval-Augmented Generation), automated long-term memory management, real-time web search integration, YouTube video summarization, and distributed background task processing.

---

## 🌟 Key Features

### 💬 1. Real-Time WebSocket Chat with Live Streaming
* **Bi-directional WebSockets**: Full-duplex communication with real-time token streaming (`[DONE]` signal termination).
* **Dynamic Conversation Title Generation**: Automatically creates short, relevant chat titles based on the first prompt using local LLM inference.
* **Context Preservation**: Seamlessly loads historical messages for continuous context.
* **System Persona Enforcement**: Robust multi-lingual, mathematical, and technical persona prompting (`LaTeX` formulas, code snippets, objective tone).

### 🧠 2. Dynamic Long-Term User Memory
* **Personalized Context Injection**: Stores structured facts about user preferences, identity, and background.
* **Automated System Prompt Enrichment**: User memory facts are dynamically appended to WebSocket system prompts before starting LLM inference.
* **CRUD Management**: Complete REST endpoints to retrieve, add, and delete memory records.

### 📄 3. Vector RAG Document Intelligence
* **Multi-Format Parsing**: Extracts text from `PDF` (PyMuPDF), `DOCX` (`python-docx`), and `TXT` files without keeping temp files.
* **Text Chunking with Overlap**: Chunks documents (`chunk_size=1000`, `overlap=200`) to preserve context boundaries.
* **ChromaDB Vector Store**: Local persistent vector database embedded with `nomic-embed-text` via Ollama.
* **Strict Privacy & Security**: Filtered query mechanics ensuring zero multi-tenant data bleed (`user_id` context scope).
* **Anti-Hallucination Guardrails**: System instructions force the model to answer strictly from provided document excerpts.

### 🎥 4. Map-Reduce YouTube Video Summarizer
* **Transcript Extraction with Smart Timecoding**: Automatically groups transcripts by video length (1 min, 3 min, or 5 min intervals).
* **Map-Reduce Architecture**: Long video transcripts exceeding context windows are split into chunks, summarized individually (Map phase), and merged into a cohesive final summary (Reduce phase).
* **Fault-Tolerant Execution**: Configurable HTTP timeouts for model generation (up to 240s).

### 🌐 5. Web Search AI Integration
* **Tavily AI Integration**: Fetches structured, up-to-date web intelligence and summaries.
* **Grounding & Citation**: Model synthesizes live web data into clean, structured Russian responses with source attribution.

### ⚡ 6. Asynchronous Architecture & Background Queue
* **ARQ Worker Queue**: Offloads heavy AI computational workloads (transcription, multi-page PDF processing) to background Redis workers.
* **Non-Blocking Async Stack**: Fully non-blocking standard with `asyncpg`, `aiohttp`, `httpx`, and `redis-py`.
* **Resilient Rate Limiter**: Token-bucket sliding window rate-limiter over Redis with graceful fallback if Redis goes down.

---

## 🏗️ System Architecture

```mermaid
graph TD
    Client[Client / Web Browser / Frontend]
    
    subgraph FastAPI Application Layer
        API[FastAPI Gateway]
        Auth[JWT / Password Auth]
        WS[WebSocket Stream Engine]
        RAG[RAG Vector Parser]
        Rate[Redis Rate Limiter]
    end
    
    subgraph Data & Storage Layer
        Postgres[(PostgreSQL 15 Database)]
        Redis[(Redis Cache & Message Queue)]
        Chroma[(ChromaDB Vector Store)]
    end
    
    subgraph Execution & Background Layer
        ARQ[ARQ Background Worker]
        Ollama[Ollama LLM Engine - Llama 3.1 / nomic-embed]
        Tavily[Tavily Search API]
    end

    Client -->|HTTP / REST| API
    Client -->|WebSocket| WS
    API --> Rate
    Rate --> Redis
    API --> Auth
    Auth --> Postgres
    
    WS -->|Fetch History & Memory| Postgres
    WS -->|Stream Inference| Ollama
    
    RAG -->|Store Embeddings| Chroma
    RAG -->|Query Vectors| Chroma
    Chroma -->|Text Chunks| Ollama
    
    API -->|Enqueue Heavy Jobs| Redis
    Redis --> ARQ
    
    API -->|Web Search Request| Tavily
```

---

## 📂 Project Structure

```text
sahra-ai/
├── alembic/                      # Database migration scripts & environments
│   ├── versions/                 # Revision scripts (Users, Chat, Memory)
│   └── env.py                    # Async migration setup
├── src/                          # Application source code
│   ├── api/                      # REST & WebSocket Route Controllers
│   │   ├── auth.py               # Registration & JWT Authentication
│   │   ├── chat.py               # WebSocket chat handler & conversation history
│   │   ├── deps.py               # FastAPI Dependencies & RateLimiter
│   │   ├── documents.py          # Document RAG upload & QA
│   │   ├── memory.py             # Long-term memory CRUD
│   │   ├── search.py             # Tavily Web search integration
│   │   ├── tasks.py              # ARQ background task management
│   │   └── youtube.py            # YouTube transcript & summarization
│   ├── core/                     # Core system configurations & settings
│   │   ├── config.py             # Pydantic Settings & environment parsing
│   │   ├── exceptions.py         # AppError custom exception handling
│   │   ├── logger.py             # Loguru structured logging setup
│   │   └── security.py           # Password hashing (Bcrypt) & JWT signing
│   ├── db/                       # Database engine & base models
│   │   └── database.py           # SQLAlchemy async session factory
│   ├── models/                   # SQLAlchemy ORM Data Models
│   │   ├── chat.py               # Conversation & Message entities
│   │   ├── memory.py             # UserMemory entity
│   │   └── user.py               # User & Profile entities
│   ├── repositories/             # Data Access Object (DAO) Pattern
│   │   ├── base.py               # Generic CRUD Repository
│   │   ├── chat.py               # Conversation & Message repos
│   │   ├── memory_repo.py        # User Memory repo
│   │   └── user_repo.py          # User authentication repo
│   ├── schemas/                  # Pydantic Schemas (Request/Response models)
│   │   ├── chat.py               # Chat responses & details
│   │   ├── documents.py          # RAG document schemas
│   │   ├── memory.py             # Memory payload schemas
│   │   ├── pagination.py         # Generic Page[T] pagination builder
│   │   ├── search.py             # Search request/response models
│   │   ├── user.py               # Auth & User DTOs
│   │   └── youtube.py            # YouTube summary models
│   ├── services/                 # Business Logic & External Integrations
│   │   ├── document_parser.py    # Multi-format text extractor (PDF, DOCX, TXT)
│   │   ├── search.py             # Tavily Web Search service
│   │   ├── tasks.py              # ARQ task definitions
│   │   ├── user_service.py       # User management logic
│   │   ├── vector_db.py          # ChromaDB & Ollama Embeddings manager
│   │   └── youtube.py            # Subtitle extractor & timecoding service
│   └── main.py                   # FastAPI Application entry point & Lifespan
├── test_client/                  # Client test interfaces
│   └── index.html                # Tailwind CSS live WebSocket chat UI demo
├── tests/                        # Comprehensive Async Test Suite
│   ├── conftest.py               # Pytest fixtures (In-memory SQLite setup)
│   └── test_auth.py              # Authentication test cases
├── .env                          # Environment configuration variables
├── alembic.ini                   # Alembic configuration file
├── docker-compose.yml            # Multi-container orchestrator configuration
├── Dockerfile                    # Python 3.11 container image builder
├── pytest.ini                    # Pytest settings
└── requirements.txt              # Python project dependencies
```

---

## 🛠️ Tech Stack & Libraries

| Domain | Technology | Description |
| :--- | :--- | :--- |
| **Framework** | [FastAPI](https://fastapi.tiangolo.com/) | Modern, high-performance async Python web framework |
| **Database** | [PostgreSQL 15](https://www.postgresql.org/) | Relational database with async driver (`asyncpg`) |
| **ORM & Migrations** | [SQLAlchemy 2.0](https://www.sqlalchemy.org/) + [Alembic](https://alembic.sqlalchemy.org/) | Async ORM mapping & schema migration management |
| **Cache & Queue** | [Redis 7](https://redis.io/) + [ARQ](https://github.com/samuelcolvin/arq) | High-speed caching, rate limiting, and background task processing |
| **Vector DB (RAG)** | [ChromaDB](https://www.trychroma.com/) | Embeddings vector store for semantic document search |
| **LLM Inference** | [Ollama](https://ollama.ai/) | Local LLM host runner (`llama3.1`, `nomic-embed-text`) |
| **Validation** | [Pydantic v2](https://docs.pydantic.dev/) | Strict data validation & settings management |
| **Auth & Security** | [Bcrypt](https://pypi.org/project/bcrypt/) + [PyJWT](https://pyjwt.readthedocs.io/) | Secure password hashing & JWT token handling |
| **Document Parsing** | [PyMuPDF](https://pymupdf.readthedocs.io/) + [python-docx](https://python-docx.readthedocs.io/) | PDF & Word document text parsing |
| **Testing** | [Pytest](https://docs.pytest.org/) + [pytest-asyncio](https://github.com/pytest-dev/pytest-asyncio) | Asynchronous test framework with SQLite in-memory driver |

---

## 🚀 Getting Started

### Prerequisites

* **Docker** & **Docker Compose** installed.
* **Ollama** running locally or accessible on your network.
  ```bash
  # Pull required models in Ollama
  ollama pull llama3.1
  ollama pull nomic-embed-text
  ```

---

### Quick Start with Docker Compose

1. **Clone the repository**:
   ```bash
   git clone https://github.com/your-username/sahra-ai.git
   cd sahra-ai
   ```

2. **Configure Environment Variables**:
   Create a `.env` file in the root directory:
   ```env
   PROJECT_NAME="Sahra AI"
   VERSION="1.0.0"
   DATABASE_URL="postgresql+asyncpg://postgres:password@db:5432/sahra_db"
   SECRET_KEY="your_super_secret_production_key"
   ALGORITHM="HS256"
   ACCESS_TOKEN_EXPIRE_MINUTES=1440
   REDIS_URL="redis://redis:6379/0"
   OLLAMA_URL="http://host.docker.internal:11434"
   OLLAMA_MODEL="llama3.1"
   TAVILY_API_KEY="tvly-your-tavily-api-key"
   ```

3. **Build and Run Containers**:
   ```bash
   docker-compose up --build -d
   ```

4. **Verify Application Status**:
   * **API Swagger Docs**: Visit `http://localhost:8000/docs`
   * **Health Check**: `curl http://localhost:8000/health`

---

### Manual Local Development Setup

1. **Create Virtual Environment**:
   ```bash
   python3.11 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install Dependencies**:
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

3. **Start Required Services (PostgreSQL & Redis)**:
   ```bash
   docker run -d --name sahra_db -p 5432:5432 -e POSTGRES_USER=postgres -e POSTGRES_PASSWORD=password -e POSTGRES_DB=sahra_db postgres:15-alpine
   docker run -d --name sahra_redis -p 6379:6379 redis:7-alpine
   ```

4. **Run Database Migrations**:
   ```bash
   alembic upgrade head
   ```

5. **Start API Server & ARQ Worker**:
   ```bash
   # Terminal 1: API Server
   uvicorn src.main:app --host 127.0.0.1 --port 8000 --reload

   # Terminal 2: ARQ Worker
   arq src.services.tasks.WorkerSettings
   ```

---

## 📡 API Endpoint Overview

### 🔑 Authentication (`/auth`)
* `POST /auth/register` — Register a new user account.
* `POST /auth/login` — Authenticate user and issue JWT Bearer Access Token.

### 💬 Chat & WebSockets (`/chat`)
* `WS /chat/ws/{conversation_id}?token={jwt_token}` — Real-time bidirectional chat stream. (Set `conversation_id=0` to initialize a new chat session).
* `GET /chat/conversations?page=1&size=20` — Paginated list of user conversation sessions.
* `GET /chat/conversations/{conversation_id}` — Get details of a specific conversation.
* `GET /chat/conversations/{conversation_id}/messages?page=1&size=50` — Infinite-scroll message history pagination.

### 🧠 User Memory (`/memory`)
* `GET /memory/` — List all remembered facts about the active user.
* `POST /memory/` — Add a new fact to the user's permanent memory bank.
* `DELETE /memory/{memory_id}` — Remove a memory fact.

### 📄 Document Intelligence / RAG (`/documents`)
* `POST /documents/upload` — Parse and index a file (`.pdf`, `.docx`, `.txt`) into ChromaDB.
* `POST /documents/ask` — Semantic Q&A over uploaded documents with citations.

### 🎥 YouTube AI (`/youtube`)
* `POST /youtube/summary` — Process YouTube link and produce timestamped summaries via Map-Reduce.

### 🌐 Web Search AI (`/search`)
* `POST /search/` — Live web search synthesis powered by Tavily API.

### ⚡ Background Tasks (`/tasks`)
* `POST /tasks/submit` — Submit heavy background jobs to the ARQ worker queue.
* `GET /tasks/status/{task_id}` — Poll background job execution status and results.

---

## 💻 Live Web Chat Client Demo

Sahra AI comes with a built-in lightweight frontend demo located in `test_client/index.html`.

1. Open `test_client/index.html` in any browser.
2. Obtain a JWT Access Token from Swagger (`/auth/login`).
3. Paste the token into the input field at the top.
4. Experience real-time token streaming and dynamic chat header generation!

---

## 🧪 Running Tests

The test suite uses **SQLite in-memory database (`aiosqlite`)** and **HTTPX AsyncClient** to run isolated, lightning-fast tests without affecting production databases.

```bash
# Run all unit and integration tests
pytest

# Run tests with verbose output
pytest -v
```

---

## 🛡️ Security & Quality Standards

* **Password Protection**: Uses native `bcrypt` direct hashing to eliminate legacy dependencies.
* **Database Isolation**: Foreign key cascades and indexed primary keys across all tables.
* **Custom Exception Handling**: Unified `AppError` response structure with clean status codes.
* **Structured Logging**: Contextual logs powered by `Loguru` with colorized terminal formatting.

---

## 📄 License

This project is open-source software licensed under the **MIT License**.
