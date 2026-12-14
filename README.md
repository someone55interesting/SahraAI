# SahraAI

SahraAI is a FastAPI backend for an assistant powered by a local Ollama model. It streams chat over WebSockets, stores conversation history in PostgreSQL, and retrieves relevant passages from uploaded documents through ChromaDB.

[React client](https://github.com/someone55interesting/sahra-ai-fronted) · [API](src/api/) · [Services](src/services/)

## Run locally

Start Ollama on the host. Download the chat and embedding models, then configure the backend.

```bash
ollama pull llama3.1
ollama pull nomic-embed-text
cp .env.example .env
# In .env, set SECRET_KEY to a random value, for example from openssl rand -hex 32.
docker compose up --build
```

Open [Swagger UI](http://localhost:8000/docs). The API applies Alembic migrations during startup. Set `TAVILY_API_KEY` in `.env` to enable web search. Set `OLLAMA_URL` if Ollama is running at a different address.

## Try it

1. Register at `POST /auth/register` and get an access token from `POST /auth/login`.
2. Open [the WebSocket test page](test_client/index.html) locally and enter the token to try streaming chat.
3. For document Q&A, upload a TXT, PDF, or DOCX file at `POST /documents/upload`, then send a question to `POST /documents/ask`.

PostgreSQL stores user accounts, conversations, and memory. ChromaDB indexes document excerpts by user. Redis handles rate limiting, and the ARQ worker includes a background-job demo.

## Run tests

The authentication tests use a fresh in-memory SQLite database. From the repository root, with Python 3.12:

```bash
python -m pip install -r requirements-dev.txt
export DATABASE_URL=sqlite+aiosqlite:///:memory:
export SECRET_KEY=local-test-key-only-change-in-live-environments
python -m pytest -q
```
