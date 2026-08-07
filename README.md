# API для поиска и управления местами

RESTful API сервис для хранения, фильтрации и семантического поиска мест (достопримечательностей, заведений и т.д.) с использованием векторных представлений.

## 🛠 Стек технологий

- **FastAPI** — веб-фреймворк для создания API
- **SQLAlchemy** — ORM для работы с базой данных
- **Transformers** — для генерации векторных эмбеддингов (семантический поиск)
- **PostgreSQL** — база данных
- **pgvector** — расширение для векторного поиска
- **uv** — менеджер пакето

## 📦 Установка и запуск

### Предварительные требования
- Python 3.8+
- PostgreSQL с расширением pgvector
- [uv](https://github.com/astral-sh/uv) — менеджер пакетов

### Установка и запуск
```bash
uv sync
uvicorn run main:app
```

в .env записать
```
AUTH="your_uri"
TOKENS="your_tokens,another_one"

```

### Примеры запросов
```bash
curl -X POST "http://localhost:8000/add/" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Эрмитаж",
    "description": "Художественный музей",
    "category": "музей",
    "rate": 5,
    "price": 500,
    "lat": 59.9398,
    "lon": 30.3146,
    "details": {"exhibits": "3 млн"}
  }'

# Поиск с фильтрацией
GET /filter?category=кафе&rate_ge=4&limit=10&orderby=price&sort=desc

# Семантический поиск
GET /semantic?prompt=тихое место для работы&limit=5

```
