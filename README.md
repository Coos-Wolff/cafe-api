# Cafe API

A RESTful API for managing cafe locations, built with Flask and SQLAlchemy. Includes a Swagger UI for interactive exploration.

## Features

- Full CRUD for cafe records
- Paginated listing and location search
- Random cafe selection
- Swagger UI at `/apidocs`
- SQLite persistence via SQLAlchemy

## Project Structure

```
day-66-cafe-api/
├── cafeapp/
│   ├── __init__.py        # App factory
│   ├── models.py          # SQLAlchemy Cafe model
│   ├── repository.py      # Database queries
│   ├── service.py         # Business logic
│   ├── routes.py          # Flask Blueprint & route handlers
│   ├── swagger_config.py  # Flasgger schema definitions
│   └── templates/
│       └── index.html     # Home page
├── http/
│   └── cafes.http         # HTTP client test requests
├── instance/              # Created at runtime (holds cafe.db, not committed)
├── run.py                 # Entry point
└── requirements.txt
```

## Getting Started

### Prerequisites

- Python 3.10+ (developed on 3.14)

### Installation

```bash
pip install -r requirements.txt
```

### Running

```bash
python run.py
```

The API will be available at `http://127.0.0.1:5000`.

On first launch the app automatically creates the SQLite database at `instance/cafe.db` via `db.create_all()`, so no manual database setup is required.

## API Endpoints

All cafe endpoints are prefixed with `/cafe`. The Swagger UI is served separately at `/apidocs`.

| Method | Endpoint               | Description                  |
|--------|------------------------|------------------------------|
| GET    | `/cafe/`               | Home page (HTML)             |
| GET    | `/cafe/all`            | List all cafes               |
| GET    | `/cafe/all_pagination` | List cafes with pagination   |
| GET    | `/cafe/random`         | Get a random cafe            |
| GET    | `/cafe/search`         | Search cafes by location     |
| POST   | `/cafe/`               | Create a new cafe            |
| PATCH  | `/cafe/<id>`           | Update a cafe's coffee price |
| DELETE | `/cafe/<id>`           | Delete a cafe                |

### Query Parameters

**`GET /cafe/all_pagination`** and **`GET /cafe/search`**

| Parameter  | Type    | Default | Description              |
|------------|---------|---------|--------------------------|
| `page`     | integer | 1       | Page number              |
| `per_page` | integer | 2       | Results per page         |
| `location` | string  | —       | Location filter (search) |

### Cafe Object

```json
{
  "id": 1,
  "name": "Cafe Central",
  "map_url": "https://maps.example.com/central",
  "img_url": "https://img.example.com/central.jpg",
  "location": "London",
  "seats": "20",
  "has_toilet": true,
  "has_wifi": true,
  "has_sockets": true,
  "can_take_calls": false,
  "coffee_price": "£2.50"
}
```

### Example Requests

**Create a cafe**
```bash
curl -X POST http://127.0.0.1:5000/cafe/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Cafe Central",
    "map_url": "https://maps.example.com/central",
    "img_url": "https://img.example.com/central.jpg",
    "location": "London",
    "seats": "20",
    "has_toilet": true,
    "has_wifi": true,
    "has_sockets": true,
    "can_take_calls": false,
    "coffee_price": "£2.50"
  }'
```

**Search by location**
```bash
curl "http://127.0.0.1:5000/cafe/search?location=London"
```

**Update coffee price**
```bash
curl -X PATCH http://127.0.0.1:5000/cafe/1 \
  -H "Content-Type: application/json" \
  -d '{"coffee_price": "£3.50"}'
```

**Delete a cafe**
```bash
curl -X DELETE http://127.0.0.1:5000/cafe/1
```

## Swagger UI

Interactive API documentation is available at:

```
http://127.0.0.1:5000/apidocs
```
## Architecture

The project uses a layered architecture:

- **Routes** — handles HTTP concerns (request parsing, status codes)
- **Service** — business logic, serialization to dicts
- **Repository** — all database access via SQLAlchemy
- **Models** — SQLAlchemy `Cafe` model with a `to_dict()` helper

The app is created via a factory function (`create_app`) in `cafeapp/__init__.py`, keeping configuration and initialization centralized.

## Dependencies

| Package          | Version  | Purpose                    |
|------------------|----------|----------------------------|
| Flask            | 3.1.3    | Web framework              |
| flask_sqlalchemy | 3.1.1    | SQLAlchemy integration     |
| SQLAlchemy       | 2.0.51   | ORM and query builder      |
| flasgger         | 0.9.7.1  | Swagger UI from docstrings |