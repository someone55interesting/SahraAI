🧠 Sahra AI

Self-Hosted AI Assistant Backend

FastAPI · PostgreSQL · Ollama · ChromaDB · Redis · ARQ

Sahra AI is an asynchronous Python backend for a self-hosted AI assistant. It combines real-time WebSocket chat, persistent conversations and memory, document-based RAG, web search, YouTube transcript summarization, JWT authentication, vector search, and background task processing.

The project is built around a layered backend architecture with separate API, service, repository, schema, model, database, and core layers.

<p align="center">
</p>

⸻

✨ What It Does

Capability	Description
💬 Real-Time Chat	WebSocket-based AI conversations with streamed responses
🧠 User Memory	Persistent user-specific facts injected into the AI context
📚 Document RAG	Upload PDF, DOCX, and TXT documents and ask questions about them
🔎 Semantic Search	ChromaDB-based vector retrieval using Ollama embeddings
🌐 Web Search	Tavily-powered internet search followed by LLM answer generation
▶️ YouTube	Transcript extraction and AI-powered video summarization
⚡ Background Jobs	Redis + ARQ worker for asynchronous task processing
🔐 Authentication	JWT access tokens and bcrypt password hashing
🚦 Rate Limiting	Request limiting for AI-intensive endpoints
🧪 Async Testing	Pytest, pytest-asyncio, HTTPX, and isolated SQLite tests
🐳 Containerized Environment	Docker Compose setup for API, PostgreSQL, Redis, and worker

⸻

🏗️ Architecture

flowchart TB
    Client[Client / Web Browser]
    Client -->|REST| API[FastAPI API]
    Client -->|WebSocket| WS[WebSocket Chat]
    subgraph Application["Application Layer"]
        API
        WS
        Auth[JWT Authentication]
        Services[Service Layer]
        Repositories[Repository Layer]
    end
    API --> Auth
    API --> Services
    WS --> Services
    Services --> Repositories
    subgraph Storage["Storage"]
        PG[(PostgreSQL)]
        Chroma[(ChromaDB)]
        Redis[(Redis)]
    end
    Repositories --> PG
    Services --> Chroma
    API --> Redis
    subgraph AI["AI & External Services"]
        Ollama[Ollama]
        Tavily[Tavily Search API]
    end
    Services --> Ollama
    Services --> Tavily
    Redis --> Worker[ARQ Worker]

The application separates HTTP/WebSocket handling from business logic and database access, while Redis/ARQ provides a separate execution path for background jobs.

⸻

💬 Real-Time AI Chat

The main chat interface uses WebSockets to maintain a persistent connection between the client and the backend.

The chat workflow includes:

1. Authenticate the user with JWT.
2. Establish a WebSocket connection.
3. Load the conversation and previous messages.
4. Load user-specific memory.
5. Build the AI context.
6. Send the request to Ollama.
7. Stream the generated response back to the client.
8. Persist the conversation and messages.

The repository also contains a lightweight browser client demonstrating the WebSocket streaming flow.

Client
  │
  │ WebSocket
  ▼
FastAPI
  │
  ├── Conversation History ──► PostgreSQL
  │
  ├── User Memory ───────────► PostgreSQL
  │
  └── AI Generation ─────────► Ollama
                                  │
                                  ▼
                           Streamed Response
                                  │
                                  ▼
                               Client

⸻

🧠 Persistent User Memory

Sahra AI stores persistent facts associated with individual users.

Memory records can be managed through the API:

GET     /memory/
POST    /memory/
DELETE  /memory/{memory_id}

During chat, stored memory is available to the assistant as part of the user-specific context.

Database queries scope memory records by the authenticated user’s ID.

⸻

📚 Document RAG

Sahra AI implements a document Retrieval-Augmented Generation pipeline using ChromaDB and Ollama embeddings.

Supported formats

* PDF
* DOCX
* TXT

Ingestion pipeline

flowchart LR
    A[Upload Document] --> B[Text Extraction]
    B --> C[Chunking]
    C --> D[Ollama Embeddings]
    D --> E[(ChromaDB)]

Documents are split into overlapping chunks before being stored in the vector database.

The current implementation uses:

* chunk_size = 1000
* overlap = 200
* nomic-embed-text for embeddings
* persistent ChromaDB storage
* user_id and filename metadata

Question answering

flowchart LR
    Q[User Question] --> S[Semantic Search]
    S --> C[Relevant Chunks]
    C --> P[Context Construction]
    P --> L[Ollama]
    L --> A[Answer + Sources]

Document retrieval is explicitly filtered by user_id, keeping vector search scoped to the authenticated user.

The generated prompt instructs the model to answer from the retrieved document context and explicitly acknowledge when the provided documents do not contain the answer.

⸻

🌐 Web Search

The /search/ endpoint integrates with the Tavily API to retrieve current information from the internet.

User Query
    │
    ▼
Tavily Search
    │
    ▼
Search Results
    │
    ▼
Context Construction
    │
    ▼
Ollama
    │
    ▼
Generated Answer + Sources

The search results are passed to Ollama as context rather than asking the model to generate an answer without external information.

⸻

▶️ YouTube Summarization

The YouTube service retrieves video transcripts using youtube-transcript-api and processes the resulting text for AI summarization.

YouTube URL
    │
    ▼
Video ID
    │
    ▼
Transcript
    │
    ▼
Text Processing
    │
    ▼
Ollama
    │
    ▼
Summary

The service is exposed through the YouTube API module.

⸻

⚡ Background Task Processing

Long-running operations can be delegated from the API to an ARQ worker through Redis.

flowchart LR
    API[FastAPI] -->|enqueue job| Redis[(Redis)]
    Redis --> Worker[ARQ Worker]
    Worker --> Task[Background Task]

The Docker Compose environment runs the API and ARQ worker as separate services.

The application creates an ARQ connection pool during its FastAPI lifespan and uses Redis as the queue infrastructure.

⸻

🔐 Authentication & Security

Authentication is implemented using JWT.

The authentication layer includes:

* user registration
* password hashing with bcrypt
* JWT access tokens
* token expiration
* authenticated FastAPI dependencies
* protected endpoints
* user ownership checks
* user-scoped vector retrieval
* rate limiting on selected AI-heavy endpoints
* centralized application error handling

Passwords are hashed before being stored in PostgreSQL.

The application also uses a centralized AppError exception handler for consistent API error responses.

⸻

🚦 Rate Limiting

Selected AI-intensive endpoints use a Redis-backed rate limiter.

For example, document question answering and web search are currently limited to:

3 requests / 60 seconds

This is implemented through FastAPI dependencies.

⸻

🗄️ Data Layer

The relational data layer uses:

* PostgreSQL
* SQLAlchemy async
* asyncpg
* Alembic
* repository classes

The repository layer separates database access from the API and service layers.

The project contains repositories for application entities such as users, conversations, messages, and memories.

⸻

🧩 Project Structure

sahra-ai/
│
├── alembic/
│   ├── versions/
│   └── env.py
│
├── src/
│   ├── api/
│   │   ├── auth.py
│   │   ├── chat.py
│   │   ├── documents.py
│   │   ├── memory.py
│   │   ├── search.py
│   │   ├── tasks.py
│   │   └── youtube.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   ├── exceptions.py
│   │   ├── logger.py
│   │   └── security.py
│   │
│   ├── db/
│   │   └── database.py
│   │
│   ├── models/
│   │   ├── chat.py
│   │   ├── memory.py
│   │   └── user.py
│   │
│   ├── repositories/
│   │   ├── base.py
│   │   ├── chat_repo.py
│   │   ├── memory_repo.py
│   │   └── user_repo.py
│   │
│   ├── schemas/
│   │   ├── chat.py
│   │   ├── documents.py
│   │   ├── memory.py
│   │   ├── pagination.py
│   │   ├── search.py
│   │   ├── user.py
│   │   └── youtube.py
│   │
│   ├── services/
│   │   ├── document_parser.py
│   │   ├── search.py
│   │   ├── tasks.py
│   │   ├── user_service.py
│   │   ├── vector_db.py
│   │   └── youtube.py
│   │
│   └── main.py
│
├── test_client/
│   └── index.html
│
├── tests/
│   ├── conftest.py
│   └── test_auth.py
│
├── chroma_data/
├── docker-compose.yml
├── Dockerfile
├── alembic.ini
├── pytest.ini
├── requirements.txt
└── README.md

⸻

🛠️ Technology Stack

Layer	Technology
Language	Python 3.11
API Framework	FastAPI
Server	Uvicorn
API Communication	REST + WebSockets
Database	PostgreSQL
Database Driver	asyncpg
ORM	SQLAlchemy
Migrations	Alembic
Authentication	JWT
Password Hashing	bcrypt
LLM Runtime	Ollama
Embeddings	Ollama nomic-embed-text
Vector Database	ChromaDB
Web Search	Tavily
Task Queue	ARQ
Queue / Rate Limiting	Redis
HTTP Client	HTTPX
Logging	Loguru
Document Parsing	PyMuPDF + python-docx
YouTube Transcripts	youtube-transcript-api
Testing	Pytest + pytest-asyncio + HTTPX
Test Database	SQLite + aiosqlite
Containers	Docker + Docker Compose

⸻

📡 API Overview

Authentication

POST /auth/register
POST /auth/login

Chat

WS   /chat/ws/{conversation_id}
GET  /chat/conversations
GET  /chat/conversations/{conversation_id}
GET  /chat/conversations/{conversation_id}/messages

Memory

GET    /memory/
POST   /memory/
DELETE /memory/{memory_id}

Documents / RAG

POST /documents/upload
POST /documents/ask

Web Search

POST /search/

YouTube

POST /youtube/summary

Background Tasks

POST /tasks/submit
GET  /tasks/status/{task_id}

Interactive API documentation is available through FastAPI’s Swagger UI:

http://localhost:8000/docs

⸻

🖥️ WebSocket Demo Client

The repository includes a minimal browser-based WebSocket client:

test_client/index.html

The client connects to the chat WebSocket using a JWT token and displays streamed assistant responses as they arrive.

This provides a simple way to manually test the real-time chat backend without a separate frontend application.

⸻

🧪 Testing

The test suite uses an isolated asynchronous SQLite database instead of the production PostgreSQL database.

The testing setup includes:

* pytest
* pytest-asyncio
* httpx.AsyncClient
* ASGITransport
* SQLAlchemy async engine
* dependency overrides for the FastAPI database session
* in-memory SQLite with aiosqlite

Run the tests with:

pytest -v

Example:

pytest tests/test_auth.py -v

⸻

🐳 Docker Compose

The project includes a Docker Compose environment with separate services for:

┌─────────────────────┐
│      FastAPI        │
│        API          │
└──────────┬──────────┘
           │
           ├──────────────► PostgreSQL
           │
           └──────────────► Redis
                              │
                              ▼
                       ┌─────────────┐
                       │ ARQ Worker  │
                       └─────────────┘

PostgreSQL and Redis include health checks.

The API service waits for both dependencies and runs:

alembic upgrade head

before starting Uvicorn.

ChromaDB data is persisted through the mounted chroma_data directory.

⸻

🚀 Getting Started

Prerequisites

* Python 3.11
* Docker
* Docker Compose
* Ollama
* A configured Ollama model
* Tavily API key for web search functionality

1. Clone

git clone https://github.com/<your-username>/sahra-ai.git
cd sahra-ai

2. Configure environment

Create a .env file:

DATABASE_URL=postgresql+asyncpg://postgres:password@db:5432/sahra_db
REDIS_URL=redis://redis:6379/0
SECRET_KEY=change_me
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440
OLLAMA_URL=http://host.docker.internal:11434
OLLAMA_MODEL=your-model
TAVILY_API_KEY=your-api-key

Do not commit real credentials or API keys.

3. Start the infrastructure

docker compose up --build

The Compose configuration starts:

* PostgreSQL
* Redis
* FastAPI
* ARQ worker

4. Configure Ollama

Make sure Ollama is running and the model configured in OLLAMA_MODEL is available.

For example:

ollama pull llama3.1

The project also uses:

nomic-embed-text

for document embeddings.

5. Open the API

After startup:

Swagger UI
http://localhost:8000/docs

⸻

🔧 Configuration

The application configuration is controlled through environment variables.

Variable	Purpose
DATABASE_URL	PostgreSQL connection string
REDIS_URL	Redis connection string
SECRET_KEY	JWT signing secret
ALGORITHM	JWT signing algorithm
ACCESS_TOKEN_EXPIRE_MINUTES	JWT expiration
OLLAMA_URL	Ollama API address
OLLAMA_MODEL	LLM model used for generation
TAVILY_API_KEY	Tavily API credential

⸻

🧱 Engineering Approach

The project focuses on practical backend engineering patterns around AI workloads:

* asynchronous Python I/O
* FastAPI dependency injection
* REST API design
* WebSocket communication
* layered application architecture
* repository-based database access
* SQLAlchemy async sessions
* database migrations with Alembic
* local LLM inference
* vector embeddings and semantic retrieval
* user-scoped RAG
* external API integration
* Redis-backed background processing
* centralized error handling
* structured logging
* isolated asynchronous API tests
* Dockerized development environment

The goal is to keep AI functionality integrated with conventional backend engineering rather than treating the application as a thin LLM API wrapper.

⸻

📌 Project Status

Functional development / portfolio project.

The repository currently contains the backend implementation, authentication system, persistent chat and memory, document RAG, vector storage, web search integration, YouTube processing, Redis/ARQ background infrastructure, Docker configuration, WebSocket demo client, database migrations, and automated tests.

The project is intended to demonstrate practical experience building an asynchronous Python backend around AI and retrieval workloads.

⸻

⚠️ Production Considerations

This repository is a development/portfolio project rather than a claim of production deployment readiness.

A production deployment would additionally require appropriate:

* secret management
* HTTPS and secure network configuration
* production CORS configuration
* database credentials and access policies
* monitoring and metrics
* CI/CD
* logging and observability infrastructure
* resource limits for LLM workloads
* broader integration and end-to-end test coverage
* deployment-specific hardening

⸻

📄 License

No license is currently specified in the repository.

⸻

<p align="center">
  <strong>Sahra AI</strong><br>
  A modular asynchronous backend for self-hosted AI, retrieval, memory, and background processing.
</p>