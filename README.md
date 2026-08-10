# 🧠 Sahra AI - Advanced LLM Backend API

![Python](https://img.shields.io/badge/Python-3.11-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-blue.svg)
![Redis](https://img.shields.io/badge/Redis-7-red.svg)
![Docker](https://img.shields.io/badge/Docker-Enabled-blue.svg)

**Sahra AI** is a production-ready, hyper-intelligent AI assistant backend built with **FastAPI**, **PostgreSQL**, and **ChromaDB**. It leverages local LLMs (via **Ollama**) to provide real-time streaming chat, long-term memory, document analysis (RAG), and intelligent YouTube video summarization using Map-Reduce algorithms.

Designed with clean architecture principles (Repository Pattern) and asynchronous programming, this project demonstrates robust backend engineering tailored for modern AI applications.

---

## ✨ Key Features

*   **💬 Real-Time Streaming Chat:** WebSocket-based chat interface supporting chunk-by-chunk LLM response streaming.
*   **🧠 Long-Term Memory System:** AI dynamically learns and retrieves specific facts about the user, injecting them into the context window for highly personalized interactions.
*   **📚 Document AI (RAG):** Upload PDFs, DOCX, and TXT files. The system chunks, embeds (using `nomic-embed-text`), and stores data in **ChromaDB** for accurate, context-aware Q&A.
*   **📺 YouTube Map-Reduce Summarization:** Extracts transcripts and intelligently summarizes long videos. Uses a Map-Reduce approach to bypass LLM context token limits for hours-long content.
*   **🌐 Web-Augmented Search:** Integrates the Tavily API to fetch real-time internet data, effectively eliminating AI hallucinations on current events.
*   **⚙️ Background Task Processing:** Utilizes **Redis** and **ARQ** for handling heavy, long-running AI tasks outside the main API thread.
*   **🛡️ Robust Security & Limiting:** JWT-based authentication, secure bcrypt password hashing, and custom Redis-backed Rate Limiting to prevent API abuse.

## 🛠️ Tech Stack & Architecture

This project strictly adheres to the **Repository Pattern** and a layered architecture (`API` -> `Services` -> `Repositories` -> `Models`), ensuring high testability, separation of concerns, and maintainability.

*   **Framework:** FastAPI (Async)
*   **Database:** PostgreSQL (asyncpg), SQLAlchemy 2.0, Alembic (Migrations)
*   **Vector Database:** ChromaDB
*   **Caching & Queues:** Redis, ARQ
*   **AI Engine:** Ollama (Llama 3.1 8B, Nomic-Embed-Text)
*   **Testing:** Pytest, pytest-asyncio (In-memory SQLite)
*   **Containerization:** Docker, Docker Compose

---

## 🚀 Getting Started

### Prerequisites
*   [Docker](https://www.docker.com/) & Docker Compose
*   [Ollama](https://ollama.ai/) installed and running locally.

### 1. Model Setup (Ollama)
Ensure Ollama is running on your host machine, then pull the required models:
```bash
ollama run llama3.1
ollama pull nomic-embed-text
```

### 2. Environment Variables
Create a `.env` file in the root directory:
```env
PROJECT_NAME="Sahra AI"
DATABASE_URL=postgresql+asyncpg://postgres:password@db:5432/sahra_db
SECRET_KEY=your_super_secret_jwt_key
REDIS_URL=redis://redis:6379/0
OLLAMA_URL=http://host.docker.internal:11434
OLLAMA_MODEL=llama3.1
TAVILY_API_KEY=your_tavily_api_key
```

### 3. Build and Run
Deploy the entire stack (API, PostgreSQL, Redis, Worker) using Docker:
```bash
docker-compose up --build -d
```
*Note: The startup command automatically runs Alembic database migrations.*

### 4. API Documentation
Once running, explore the interactive API documentation (Swagger UI) at:
👉 **`http://localhost:8000/docs`**

---

## 📂 Project Structure

```text
├── src/
│   ├── api/            # API Controllers & WebSocket endpoints
│   ├── core/           # Configs, Security, Exceptions, Logger
│   ├── db/             # Database connection & setup
│   ├── models/         # SQLAlchemy ORM Models
│   ├── repositories/   # Database access layer (Repository Pattern)
│   ├── schemas/        # Pydantic validation models
│   └── services/       # Business logic (RAG, Task Queues, AI interactions)
├── tests/              # Pytest async test suite
├── alembic/            # Database migrations
├── docker-compose.yml  # Multi-container orchestration
└── requirements.txt    # Python dependencies
```

---

## 🧪 Testing
The project includes a comprehensive test suite utilizing an in-memory SQLite database for high-speed, isolated testing.

To run the tests locally:
```bash
pytest -v
```

---

## 💡 Why This Project? (For Recruiters/Engineering Managers)
This project is not a simple wrapper around OpenAI's API. It demonstrates deep technical competency in:
*   **Self-Hosted AI:** Managing local LLMs and Vector Databases, reducing third-party dependency.
*   **Complex Algorithms:** Implementing Map-Reduce logic for handling large context windows.
*   **Asynchronous Python:** Deep understanding of the asyncio event loop, `asyncpg`, WebSockets, and background task queues.
*   **Software Design:** Applying SOLID principles and the Repository Pattern in a FastAPI ecosystem.

---
*Open to work! Feel free to reach out via [LinkedIn] or [Email].*
