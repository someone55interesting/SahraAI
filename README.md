# 🧠 Sahra AI

![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql)
![Redis](https://img.shields.io/badge/Redis-DC382D?style=for-the-badge&logo=redis)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker)
![Ollama](https://img.shields.io/badge/Ollama-white?style=for-the-badge)

**Sahra AI** — это высокоинтеллектуальный AI-ассистент, оптимизированный для абсолютной точности, мультидоменных знаний и работы с различными источниками данных. Проект объединяет мощь локальных LLM с современным бэкендом на FastAPI, предлагая инструменты для умного поиска, анализа документов и работы с видео.

---

## ✨ Ключевые возможности
* 💬 **Продвинутый чат (WebSockets):** Потоковая (streaming) генерация ответов в реальном времени с поддержкой истории и контекста.
  **Как попробовать:** после успешного запуска проекта откройте файл `test_client/index.html` в браузере.
  1. Получите JWT-токен через `POST /auth/login` в Swagger UI (`/docs`).
  2. Скопируйте полученный токен.
  3. Вставьте токен в `test_client/index.html`.
  4. Наблюдайте потоковую генерацию ответа ИИ в реальном времени через WebSocket.
  Также можно изменить системный prompt в коде и самостоятельно посмотреть, как его изменение влияет на поведение и ответы ИИ.
* 🧠 **Долгосрочная память (Memory System):** Нейросеть запоминает ключевые факты о пользователе и персонализирует ответы.
* 📄 **Умный анализ документов (RAG):** Загрузка PDF, DOCX и TXT. ИИ ищет информацию по документам (векторная база ChromaDB) и отвечает строго по контексту, исключая галлюцинации.
* 🎥 **YouTube AI (Map-Reduce):** Умная суммаризация длинных видео. Сервис автоматически бьет длинные видео на чанки и собирает детальный конспект.
* 🌐 **Интеллектуальный веб-поиск:** Интеграция с **Tavily API** позволяет агенту искать актуальные данные в интернете и формировать точные ответы с указанием источников.
* ⚡ **Асинхронность и фоновые задачи:** Тяжелые задачи отправляются в фоновый воркер через **ARQ** и **Redis**.
* 🛡 **Надежная архитектура:** Авторизация по JWT, защита паролей (Bcrypt) и встроенный Rate Limiter для API.

---

## 🛠 Стек технологий

* **Backend:** Python 3.11, FastAPI, SQLAlchemy 2.0, Alembic, Pydantic v2
* **AI & NLP:** Ollama (LLaMA 3.1), ChromaDB, Nomic-Embed-Text
* **Databases:** PostgreSQL (Asyncpg), Redis, SQLite (для быстрых тестов)
* **Background Tasks:** ARQ
* **Infrastructure:** Docker, Docker Compose
* **Other Tools:** PyMuPDF (парсинг PDF), python-docx, WebSockets, Loguru, Tavily Search API

---

## 🚀 Установка и запуск (через Docker)

### 1. Требования
* Установленный **Docker** и **Docker Compose**.
* Установленный локально **Ollama** для запуска нейросетей.

### 2. Подготовка моделей в Ollama
Перед запуском бэкенда скачайте необходимые модели (по умолчанию используется `llama3.1` для текста и `nomic-embed-text` для векторизации):
```bash
ollama run llama3.1
ollama pull nomic-embed-text
```

### 3. Настройка окружения
Клонируйте репозиторий и создайте файл `.env` в корне проекта:

```ini
PROJECT_NAME="Sahra AI"
VERSION="1.0.0"

# Базы данных
DATABASE_URL=postgresql+asyncpg://postgres:password@db:5432/sahra_db
REDIS_URL=redis://redis:6379/0

# Безопасность
SECRET_KEY=supersecretkey_change_in_production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440

# Интеграции
TAVILY_API_KEY=your_tavily_api_key_here
OLLAMA_URL=http://host.docker.internal:11434
OLLAMA_MODEL=llama3.1
```

### 4. Запуск проекта
Поднимите все сервисы (БД, Redis, API, Worker) одной командой:
```bash
docker-compose up -d --build
```
> При старте контейнера `api` миграции Alembic (`alembic upgrade head`) применятся автоматически.

---

## 📚 Структура проекта (Clean Architecture)

```text
├── alembic/                # Миграции базы данных
├── src/                    # Исходный код приложения
│   ├── api/                # Эндпоинты (роутеры) FastAPI
│   ├── core/               # Конфигурация, безопасность, исключения, логгер
│   ├── db/                 # Настройки подключения к БД
│   ├── models/             # SQLAlchemy ORM модели (User, Chat, Memory)
│   ├── repositories/       # Слой работы с БД (CRUD операции)
│   ├── schemas/            # Pydantic схемы для валидации данных (Request/Response)
│   └── services/           # Бизнес-логика (Парсинг, ChromaDB, YouTube, Tavily, ARQ)
├── tests/                  # Pytest автотесты
├── docker-compose.yml      # Конфигурация контейнеров
├── requirements.txt        # Зависимости проекта
└── test_client/            # HTML-клиент для теста WebSocket чата
```

---

## 🔌 Основные API Эндпоинты

Swagger UI со всей документацией доступен по адресу: `http://localhost:8000/docs`

* 🔐 **Auth:** `POST /auth/register`, `POST /auth/login` (JWT авторизация)
* 💬 **Chat:** `GET /chat/conversations`, `WS /chat/ws/{id}` (WebSocket с ИИ)
* 🧠 **Memory:** `GET /memory/`, `POST /memory/` (Управление памятью ИИ)
* 📄 **Documents:** `POST /documents/upload`, `POST /documents/ask` (Загрузка и RAG-вопросы)
* 🎥 **YouTube:** `POST /youtube/summary` (Конспекты видео)
* 🌐 **Search:** `POST /search/` (Поиск по интернету с помощью ИИ)
* ⏳ **Tasks:** `POST /tasks/submit`, `GET /tasks/status/{id}` (Фоновые задачи)

---

## 🧪 Тестирование
В проекте настроен `pytest` с использованием `pytest-asyncio` и SQLite in-memory базой для безопасных и сверхбыстрых тестов.
Для запуска тестов используйте команду:
```bash
pytest tests/ -v
```

---
**Разработано с ❤️ Sahra AI.**
