# Guide API

A FastAPI-based REST API service for managing and searching tourist places with vector similarity and geospatial queries.

## Features

- **CRUD Operations**: Create, read, update, and delete place entries
- **Vector Search**: Semantic similarity search using sentence transformers (multilingual MiniLM)
- **Geospatial Queries**: Find nearest places using PostGIS
- **Filtering & Sorting**: Filter by category, price range, rating, and sort by price or rating
- **Statistics**: Get aggregated statistics per category
- **CSRF Protection**: Token-based authentication for unsafe methods

## Technology Stack

- **Framework**: FastAPI
- **Database**: PostgreSQL with pgvector and PostGIS extensions
- **ORM**: SQLAlchemy (async)
- **Vector Embeddings**: Sentence Transformers (paraphrase-multilingual-MiniLM-L12-v2)
- **Testing**: Pytest
- **Server**: Uvicorn

## Prerequisites

- Python 3.14+
- PostgreSQL with pgvector and PostGIS extensions
- Virtual environment (recommended)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd guide-api
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -e .
```

4. Set up environment variables:
```bash
cp .env.example .env
```

### Environment Variables

```env
HOST=localhost
PORT=8000
TOKENS=your_token_here,another_token_here
AUTH=postgresql+asyncpg://user:password@localhost:5432/database_name
```

- `HOST`: Server host (default: localhost)
- `PORT`: Server port (default: 8000)
- `TOKENS`: Comma-separated list of valid CSRF tokens
- `AUTH`: PostgreSQL async connection string
- `HFOFFLINE`: Set to "True" for offline mode (optional)

## Database Setup

The API automatically initializes the database with required extensions and tables on startup:

- Creates `vector` extension (pgvector)
- Creates `postgis` extension (PostGIS)
- Creates `places` and `vectors` tables

## Running the Application

```bash
python main.py
```

Or with uvicorn directly:
```bash
uvicorn main:app --host localhost --port 8000
```

## API Endpoints

### Authentication

All unsafe methods (POST, DELETE, PUT, PATCH) require an `X-CSRF-Token` header with a valid token from the `TOKENS` environment variable.

### Endpoints

#### Places Management

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/add/` | Add a new place |
| DELETE | `/delete/` | Delete a place by `uid` or `title` |
| GET | `/info` | Get place details by title |

#### Search & Filtering

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/filter` | Filter places by category, price, rating with sorting |
| GET | `/semantic` | Semantic search using vector similarity |
| GET | `/nearst` | Find nearest places by geolocation |

#### List & Statistics

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/list` | List places with pagination and category filter |
| GET | `/stat` | Get aggregated statistics per category |

#### Health Check

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/ping` | Health check endpoint |

## Request Examples

### Add a Place
```json
POST /add/
Headers: X-CSRF-Token: your_token
Body:
{
    "title": "Eiffel Tower",
    "description": "Iconic iron lattice tower in Paris",
    "category": "landmark",
    "rate": 5,
    "price": 25,
    "lat": 48.8584,
    "lon": 2.2945,
    "details": {"built": 1889, "height": 330}
}
```

### Filter Places
```json
GET /filter?category=landmark&limit=5&price_ge=10&price_le=100&orderby=rate&sort=desc
```

### Semantic Search
```json
GET /semantic?prompt=romantic places in paris&limit=5&category=landmark
```

### Find Nearest Places
```json
GET /nearst?lat=48.8584&lon=2.2945&limit=10
```

## Testing

Run the test suite:
```bash
pytest tests/
```

The test suite includes:
- **Inserting Test**: Loads data from `example.jsonl`
- **Selecting Test**: Tests all GET endpoints
- **Deleting Test**: Cleans up test data

**Note**: The test order is configured using pytest-order. Run all tests in sequence:
```bash
pytest -v
```

## Database Schema

### Places Table
| Column | Type | Description |
|--------|------|-------------|
| uid | UUID | Primary key |
| title | String | Place name |
| description | String | Place description |
| category | String | Category (indexed) |
| rate | Integer | Rating 0-5 |
| price | Integer | Price value |
| lat | Double | Latitude |
| lon | Double | Longitude |
| details | JSONB | Additional details |

### Vectors Table
| Column | Type | Description |
|--------|------|-------------|
| uid | UUID | Foreign key to places |
| vector | Vector | Embedding vector (384 dimensions) |

## Project Structure

```
guide-api/
├── src/
│   ├── api/
│   │   └── handlers.py          # API route handlers
│   ├── models/
│   │   └── pydantic_models.py   # Pydantic request/response models
│   ├── storage/
│   │   ├── alchemy.py           # Database configuration
│   │   ├── init.py              # Database initialization
│   │   └── tools.py             # Database operations
│   ├── utils/
│   │   └── consts.py            # Constants
│   └── vectors/
│       └── text2vec.py          # Vector embedding generation
├── tests/
│   ├── deleting_test.py
│   ├── inserting_test.py
│   ├── main_test.py
│   └── selecting_test.py
├── .env                         # Environment variables
├── main.py                      # Application entry point
├── pyproject.toml               # Project dependencies
└── README.md                    # This file
```
