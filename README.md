# GameSide API

A RESTful API backend for video game e-commerce platforms built with Django 6.0.

## Features

- **Game Catalog** - Browse games with filtering by category and platform
- **Token Authentication** - Secure UUID-based bearer token authentication
- **User Reviews** - Rate games (1-5 stars) and leave comments
- **Order Management** - Full order lifecycle from cart to payment
- **Stock Management** - Automatic inventory tracking

## Quick Start

### Prerequisites

- Python 3.10+
- pip

### Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/gameside-api.git
cd gameside-api
```

2. Create and activate a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. Install dependencies:
```bash
cd gameside
pip install -r requirements.txt
# Or using pyproject.toml:
pip install .
```

4. Run migrations:
```bash
python manage.py migrate
```

5. Create a superuser (optional):
```bash
python manage.py createsuperuser
```

6. Start the development server:
```bash
python manage.py runserver
```

The API is now available at `http://localhost:8000/api/`

## API Endpoints

### Public Endpoints

| Method | Endpoint | Description |
|:------:|----------|-------------|
| `POST` | `/api/auth/` | Obtain authentication token |
| `GET` | `/api/games/` | List all games |
| `GET` | `/api/games/<slug>/` | Get game details |
| `GET` | `/api/games/<slug>/reviews/` | Get game reviews |
| `GET` | `/api/categories/` | List categories |
| `GET` | `/api/platforms/` | List platforms |

### Protected Endpoints

> Requires `Authorization: Bearer <token>` header

| Method | Endpoint | Description |
|:------:|----------|-------------|
| `POST` | `/api/games/<slug>/reviews/add/` | Submit a review |
| `POST` | `/api/orders/add/` | Create order |
| `GET` | `/api/orders/<pk>/` | Get order details |
| `POST` | `/api/orders/<pk>/games/add/` | Add game to order |
| `POST` | `/api/orders/<pk>/status/` | Update order status |
| `POST` | `/api/orders/<pk>/pay/` | Process payment |

## Authentication

1. Obtain a token:
```bash
curl -X POST "http://localhost:8000/api/auth/" \
  -H "Content-Type: application/json" \
  -d '{"username": "player1", "password": "secret123"}'
```

2. Use the token in requests:
```bash
curl -X GET "http://localhost:8000/api/orders/1/" \
  -H "Authorization: Bearer 550e8400-e29b-41d4-a716-446655440000"
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `DJANGO_SECRET_KEY` | Django secret key | Development key (insecure) |
| `DJANGO_DEBUG` | Enable debug mode | `True` |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated allowed hosts | `localhost,127.0.0.1` |

## Project Structure

```
gameside/
├── main/           # Django project settings
├── users/          # Authentication & tokens
├── games/          # Game catalog & reviews
├── categories/     # Game categories
├── platforms/      # Gaming platforms
├── orders/         # Order management
├── shared/         # Common utilities
└── media/          # Uploaded files
```

## Documentation

Full API documentation is available in the `docs/` directory. To build the documentation:

```bash
cd docs
zensical build
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
