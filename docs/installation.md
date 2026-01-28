---
title: Installation & Setup
description: How to install and run the GameSide API locally
---

# Installation & Setup

This guide walks you through setting up the GameSide API for local development.

## Requirements

Before you begin, ensure you have the following installed:

| Requirement | Version | Purpose |
|-------------|---------|---------|
| Python | >= 3.14 | Runtime environment |
| uv | Latest | Package manager |

## Dependencies

GameSide uses the following core dependencies:

| Package | Version | Purpose |
|---------|---------|---------|
| Django | >= 6.0 | Web framework |
| django-colorfield | >= 0.14.0 | Color field support for categories |
| Pillow | >= 12.0.0 | Image processing for covers and logos |

### Development Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| django-browser-reload | >= 1.21.0 | Auto-reload during development |
| factory-boy | >= 3.3.3 | Test data factories |
| ipython | >= 9.8.0 | Enhanced interactive shell |
| pytest-django | >= 4.11.1 | Testing framework |

## Installation Steps

### 1. Clone the Repository

``` bash
git clone https://github.com/your-org/gameside.git
cd gameside
```

### 2. Install Dependencies

Using uv (recommended):

``` bash
uv sync
```

This installs all dependencies defined in `pyproject.toml` and creates a virtual environment.

### 3. Apply Database Migrations

``` bash
uv run python manage.py migrate
```

This creates the SQLite database (`db.sqlite3`) and applies all migrations.

### 4. Create a Superuser (Optional)

To access the Django admin panel:

``` bash
uv run python manage.py createsuperuser
```

### 5. Load Sample Data (Optional)

If fixtures are available:

``` bash
uv run python manage.py loaddata fixtures/*.json
```

## Running the API

### Development Server

Start the development server:

``` bash
uv run python manage.py runserver
```

The API will be available at `http://localhost:8000/`.

!!! info "Default Port"
    Django's development server runs on port 8000 by default. To use a different port:
    ``` bash
    uv run python manage.py runserver 0.0.0.0:3000
    ```

### Verify Installation

Test the API is running:

``` bash
curl http://localhost:8000/api/games/
```

You should receive a JSON response (empty array if no games exist yet).

## Project Structure

After installation, your project directory should look like this:

```
gameside/
├── categories/          # Category app
├── games/               # Games and reviews app
├── platforms/           # Platform app
├── orders/              # Order management app
├── users/               # Authentication app
├── shared/              # Shared utilities
├── main/                # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── media/               # Uploaded files
├── tests/               # Test suite
├── factories/           # Test factories
├── fixtures/            # Data fixtures
├── manage.py            # Django CLI
├── pyproject.toml       # Project metadata
├── uv.lock              # Dependency lock file
└── db.sqlite3           # SQLite database
```

## Configuration

### Django Settings

The main configuration file is located at `main/settings.py`. Key settings:

``` python title="main/settings.py"
DEBUG = True                          # Set to False in production
SECRET_KEY = 'your-secret-key'        # Change in production
ALLOWED_HOSTS = []                    # Add your domain in production
TIME_ZONE = 'Atlantic/Canary'         # Server timezone
```

### Database

By default, GameSide uses SQLite for simplicity:

``` python title="main/settings.py"
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

!!! warning "Production Database"
    SQLite is suitable for development only. For production, configure PostgreSQL or another production-grade database.

### Media Files

Uploaded images (game covers, platform logos) are stored in the `media/` directory:

``` python title="main/settings.py"
MEDIA_ROOT = BASE_DIR / 'media'
MEDIA_URL = 'media/'
```

Default images are provided:

- `media/games/covers/default.png` - Default game cover
- `media/platforms/logos/default.png` - Default platform logo

## Running Tests

Execute the test suite:

``` bash
uv run pytest
```

Run specific test files:

``` bash
uv run pytest tests/test_games.py
uv run pytest tests/test_orders.py
```

## Next Steps

- [Architecture Overview](architecture.md) - Understand how the system is designed
- [Authentication Guide](authentication.md) - Learn how to authenticate API requests
- [API Reference](api/games.md) - Explore available endpoints
