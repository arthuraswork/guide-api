# API Documentation

## Overview
This is a FastAPI-based REST API for managing places with semantic search capabilities. It uses PostgreSQL with pgvector for vector similarity search.

## Base URL
```
http://your-server-address/
```

## Authentication
- **Unsafe methods** (POST, PUT, DELETE, PATCH) require an `X-CSRF-Token` header
- Token must match one of the tokens defined in your `.env` file (`TOKENS="token1,token2"`)
- **Safe methods** (GET, HEAD, OPTIONS) do not require authentication

## Endpoints

### 1. Ping
**GET** `/ping`

Simple health check endpoint.

#### Response
- **Success (200)**: `pong`
- **Failure (400)**: Database connection failed

#### Example
```bash
curl http://localhost:8000/ping
```

---

### 2. Filter Places
**GET** `/filter`

Filter places by various criteria with pagination and sorting.

#### Query Parameters
| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `category` | string | `'any'` | Filter by category |
| `limit` | integer | `100` | Number of results per page |
| `offset` | integer | `0` | Number of results to skip (for pagination) |
| `price_ge` | integer | `0` | Minimum price (greater than or equal) |
| `price_le` | integer | `1000` | Maximum price (less than or equal) |
| `rate_ge` | integer | `0` | Minimum rating (greater than or equal) |
| `rate_le` | integer | `5` | Maximum rating (less than or equal) |
| `orderby` | string | `'price'` | Field to sort by (`price` or `rate`) |
| `sort` | string | `'asc'` | Sort order (`asc` or `desc`) |

#### Example
```bash
curl "http://localhost:8000/filter?category=restaurant&price_ge=10&price_le=50&limit=10&orderby=rate&sort=desc"
```

#### Response
```json
[
  {
    "uid": "123e4567-e89b-12d3-a456-426614174000",
    "title": "Cafe Milano",
    "description": "Italian restaurant with authentic cuisine",
    "category": "restaurant",
    "rate": 4,
    "price": 25,
    "lat": 48.8566,
    "lon": 2.3522,
    "details": {"cuisine": "italian", "vegan": false}
  }
]
```

---

### 3. Get Place Info
**GET** `/info`

Retrieve detailed information about a specific place by its title.

#### Query Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `title` | string | Yes | Exact title of the place |

#### Example
```bash
curl "http://localhost:8000/info?title=Cafe%20Milano"
```

#### Response
```json
{
  "uid": "123e4567-e89b-12d3-a456-426614174000",
  "title": "Cafe Milano",
  "description": "Italian restaurant with authentic cuisine",
  "category": "restaurant",
  "rate": 4,
  "price": 25,
  "lat": 48.8566,
  "lon": 2.3522,
  "details": {"cuisine": "italian", "vegan": false}
}
```

**Note:** Returns `null` if place not found.

---

### 4. Semantic Search
**GET** `/semantic`

Search for places using semantic similarity (vector-based search).

#### Query Parameters
| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `prompt` | string | **Required** | Search query text |
| `category` | string | `'any'` | Filter by category |
| `limit` | integer | `5` | Number of results per page |
| `offset` | integer | `0` | Number of results to skip |
| `orderby` | string | `'price'` | Field to sort by (`price` or `rate`) |
| `sort` | string | `'asc'` | Sort order (`asc` or `desc`) |

#### Example
```bash
curl "http://localhost:8000/semantic?prompt=cozy%20cafe%20with%20good%20coffee&limit=10"
```

#### Response
```json
[
  {
    "Places": {
      "uid": "123e4567-e89b-12d3-a456-426614174000",
      "title": "Coffee House",
      "description": "Cozy place with artisan coffee",
      "category": "cafe",
      "rate": 5,
      "price": 15,
      "lat": 40.7128,
      "lon": -74.0060,
      "details": {"roast": "light", "organic": true}
    },
    "cosine_distance": 0.123456
  }
]
```

---

### 5. Statistics
**GET** `/stat`

Get aggregate statistics grouped by category.

#### Example
```bash
curl http://localhost:8000/stat
```

#### Response
```json
[
  {
    "category": "restaurant",
    "count": 25,
    "avg_price": 34.5,
    "min_price": 10,
    "max_price": 100,
    "avg_rate": 4.2
  },
  {
    "category": "cafe",
    "count": 15,
    "avg_price": 12.8,
    "min_price": 5,
    "max_price": 25,
    "avg_rate": 4.5
  }
]
```

---

### 6. Add Place
**POST** `/add/`

Add a new place to the database. **Requires authentication.**

#### Request Headers
```
X-CSRF-Token: your-token-here
Content-Type: application/json
```

#### Request Body
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `title` | string | Yes | Name of the place |
| `description` | string | Yes | Detailed description (used for vector embedding) |
| `category` | string | Yes | Category of the place |
| `rate` | integer | Yes | Rating (0-5) |
| `price` | integer | Yes | Price in local currency |
| `lat` | float | Yes | Latitude coordinate |
| `lon` | float | Yes | Longitude coordinate |
| `details` | object | Yes | Additional metadata as JSON |
| `uid` | UUID | Optional | Auto-generated if not provided |

#### Example
```bash
curl -X POST http://localhost:8000/add/ \
  -H "X-CSRF-Token: your-token-here" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Sushi Palace",
    "description": "Authentic Japanese sushi restaurant with fresh ingredients",
    "category": "restaurant",
    "rate": 5,
    "price": 45,
    "lat": 35.6895,
    "lon": 139.6917,
    "details": {
      "cuisine": "japanese",
      "seating": 50,
      "delivery": true
    }
  }'
```

#### Response
```json
{
  "message": "Sushi Palace inserted"
}
```

## Error Responses

### 403 - Invalid Token
```json
{
  "content": "Invalid X-CSRF token, put correct one on headers",
  "status_code": 403
}
```

### 400 - Database Error
```
pong
```

### 500 - Internal Server Error
Returns standard FastAPI error responses.

## Environment Variables
Create a `.env` file with:
```env
AUTHKEY=postgresql+asyncpg://user:password@localhost:your-db-name
TOKENS=token1,token2
```

## Database Schema

### Places Table
| Column | Type | Description |
|--------|------|-------------|
| uid | UUID | Primary key |
| title | String | Place name |
| description | String | Full description |
| category | String | Category (indexed) |
| rate | Integer | Rating 0-5 |
| price | Integer | Price |
| lat | REAL | Latitude |
| lon | REAL | Longitude |
| details | JSONB | Additional metadata |

### Vectors Table
| Column | Type | Description |
|--------|------|-------------|
| uid | UUID | Foreign key to Places |
| vector | Vector | Embedding vector |

## Setup Instructions

### 1. Install `uv` (if not already installed)
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
# or
pip install uv
```

### 2. Initialize project with `uv`
```bash
# Create new project
uv init

# Or clone existing project and sync dependencies
uv sync
```

### 3. Install dependencies
```bash
# Install all dependencies from pyproject.toml
uv sync

# Or install specific packages
uv add fastapi uvicorn sqlalchemy asyncpg pgvector sentence-transformers python-dotenv
```

### 4. Create `.env` file with required variables
```bash
cp .env.example .env
# Edit .env with your database credentials
```

### 5. Initialize database
```bash
# Database will be automatically created on first startup
uv run uvicorn src.main:app --reload
```

### 6. Run the server

**Development mode with auto-reload:**
```bash
uv run uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

**Production mode:**
```bash
uv run uvicorn src.main:app --host 0.0.0.0 --port 8000 --workers 4
```

### 7. Access API documentation
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Example `pyproject.toml` with `uv`

```toml
[project]
name = "guide-api"
version = "0.1.0"
description = "REST API for tourist guide with semantic search"
authors = [{name = "Your Name", email = "your.email@example.com"}]
readme = "README.md"
requires-python = ">=3.11"
dependencies = [
    "fastapi>=0.115.0",
    "uvicorn[standard]>=0.30.0",
    "sqlalchemy>=2.0.30",
    "asyncpg>=0.29.0",
    "pgvector>=0.2.0",
    "sentence-transformers>=2.7.0",
    "python-dotenv>=1.0.0",
    "pydantic>=2.0.0",
]

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.uv]
dev-dependencies = [
    "pytest>=8.0.0",
    "pytest-asyncio>=0.23.0",
    "httpx>=0.27.0",
]
```

## Development Commands

| Command | Description |
|---------|-------------|
| `uv sync` | Install all dependencies |
| `uv add <package>` | Add a new dependency |
| `uv remove <package>` | Remove a dependency |
| `uv run <script>` | Run a script in the virtual environment |
| `uv pip list` | List installed packages |
| `uv tree` | Show dependency tree |
| `uv lock` | Lock dependencies |
| `uv venv` | Create a virtual environment |

## Testing with `uv`

```bash
# Install dev dependencies
uv sync --dev

# Run tests
uv run pytest tests/

# Run a single test
uv run pytest tests/test_api.py -v
```

## Troubleshooting

### Common issues:

**1. Database connection error:**
```bash
# Check if PostgreSQL is running
pg_isready

# Verify credentials in .env
AUTHKEY=postgresql+asyncpg://user:password@localhost:5432/dbname
```

**2. Model download issues:**
```bash
# The model will be downloaded on first run
# For offline usage, set:
export HF_HUB_OFFLINE=1
```

**3. Dependency conflicts:**
```bash
# Update lock file
uv lock --upgrade

# Re-sync
uv sync --reinstall
```


## License
MIT

## Contributing
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests: `uv run pytest`
5. Submit a pull request