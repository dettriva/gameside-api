---
title: Games API
description: API reference for game catalog endpoints
---

# Games API

The Games API provides endpoints for browsing and retrieving game information from the catalog.

## Endpoints Overview

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/api/games/` | List all games | No |
| GET | `/api/games/<slug>/` | Get game details | No |

## List All Games

Retrieve a list of all games in the catalog with optional filtering.

### Request

```
GET /api/games/
```

### Query Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `category` | string | No | Filter by category slug |
| `platform` | string | No | Filter by platform slug |

### Examples

=== "All Games"

    ``` bash
    curl -X GET "http://localhost:8000/api/games/"
    ```

=== "Filter by Category"

    ``` bash
    curl -X GET "http://localhost:8000/api/games/?category=action"
    ```

=== "Filter by Platform"

    ``` bash
    curl -X GET "http://localhost:8000/api/games/?platform=pc"
    ```

=== "Combined Filters"

    ``` bash
    curl -X GET "http://localhost:8000/api/games/?category=rpg&platform=playstation"
    ```

### Response

**Success (200 OK)**

``` json
[
  {
    "id": 1,
    "title": "Cyberpunk 2077",
    "slug": "cyberpunk-2077",
    "description": "An open-world action RPG set in Night City.",
    "cover": "http://localhost:8000/media/games/covers/cyberpunk.jpg",
    "price": "59.99",
    "stock": 100,
    "released_at": "2020-12-10",
    "pegi": "Pegi18",
    "category": {
      "id": 1,
      "name": "RPG",
      "slug": "rpg",
      "description": "Role-playing games",
      "color": "#7c3aed"
    },
    "platforms": [
      {
        "id": 1,
        "name": "PC",
        "slug": "pc",
        "description": "Windows PC gaming",
        "logo": "http://localhost:8000/media/platforms/logos/pc.png"
      },
      {
        "id": 2,
        "name": "PlayStation 5",
        "slug": "playstation-5",
        "description": "Sony PlayStation 5",
        "logo": "http://localhost:8000/media/platforms/logos/ps5.png"
      }
    ]
  },
  {
    "id": 2,
    "title": "The Witcher 3",
    "slug": "the-witcher-3",
    "description": "A story-driven RPG set in a fantasy open world.",
    "cover": "http://localhost:8000/media/games/covers/witcher3.jpg",
    "price": "29.99",
    "stock": 250,
    "released_at": "2015-05-19",
    "pegi": "Pegi18",
    "category": {
      "id": 1,
      "name": "RPG",
      "slug": "rpg",
      "description": "Role-playing games",
      "color": "#7c3aed"
    },
    "platforms": [
      {
        "id": 1,
        "name": "PC",
        "slug": "pc",
        "description": "Windows PC gaming",
        "logo": "http://localhost:8000/media/platforms/logos/pc.png"
      }
    ]
  }
]
```

### Errors

| Status | Error | Cause |
|--------|-------|-------|
| 405 | `Method not allowed` | Using non-GET method |

---

## Get Game Details

Retrieve detailed information for a specific game by its slug.

### Request

```
GET /api/games/<slug>/
```

### Path Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `slug` | string | Yes | Unique game identifier (URL-friendly) |

### Example

``` bash
curl -X GET "http://localhost:8000/api/games/cyberpunk-2077/"
```

### Response

**Success (200 OK)**

``` json
{
  "id": 1,
  "title": "Cyberpunk 2077",
  "slug": "cyberpunk-2077",
  "description": "An open-world action RPG set in Night City.",
  "cover": "http://localhost:8000/media/games/covers/cyberpunk.jpg",
  "price": "59.99",
  "stock": 100,
  "released_at": "2020-12-10",
  "pegi": "Pegi18",
  "category": {
    "id": 1,
    "name": "RPG",
    "slug": "rpg",
    "description": "Role-playing games",
    "color": "#7c3aed"
  },
  "platforms": [
    {
      "id": 1,
      "name": "PC",
      "slug": "pc",
      "description": "Windows PC gaming",
      "logo": "http://localhost:8000/media/platforms/logos/pc.png"
    },
    {
      "id": 2,
      "name": "PlayStation 5",
      "slug": "playstation-5",
      "description": "Sony PlayStation 5",
      "logo": "http://localhost:8000/media/platforms/logos/ps5.png"
    }
  ]
}
```

### Errors

| Status | Error | Cause |
|--------|-------|-------|
| 404 | `Game not found` | No game exists with the given slug |
| 405 | `Method not allowed` | Using non-GET method |

---

## Game Object

### Fields

| Field | Type | Description |
|-------|------|-------------|
| `id` | integer | Unique identifier |
| `title` | string | Game title |
| `slug` | string | URL-friendly identifier |
| `description` | string | Game description (may be empty) |
| `cover` | string | Absolute URL to cover image |
| `price` | string | Price as decimal string (e.g., "59.99") |
| `stock` | integer | Available inventory count |
| `released_at` | string | Release date (ISO 8601 format: YYYY-MM-DD) |
| `pegi` | string | Age rating (see PEGI Ratings below) |
| `category` | object | Category object (may be null) |
| `platforms` | array | Array of platform objects |

### PEGI Ratings

| Value | Description |
|-------|-------------|
| `Pegi3` | Suitable for all ages |
| `Pegi7` | Suitable for ages 7 and above |
| `Pegi12` | Suitable for ages 12 and above |
| `Pegi16` | Suitable for ages 16 and above |
| `Pegi18` | Adults only |

### Category Object

| Field | Type | Description |
|-------|------|-------------|
| `id` | integer | Unique identifier |
| `name` | string | Category name |
| `slug` | string | URL-friendly identifier |
| `description` | string | Category description |
| `color` | string | Hex color code (e.g., "#7c3aed") |

### Platform Object

| Field | Type | Description |
|-------|------|-------------|
| `id` | integer | Unique identifier |
| `name` | string | Platform name |
| `slug` | string | URL-friendly identifier |
| `description` | string | Platform description |
| `logo` | string | Absolute URL to platform logo |

---

## Related Endpoints

- [Reviews API](reviews.md) - Get and submit game reviews
- [Categories API](categories.md) - Browse game categories
- [Platforms API](platforms.md) - Browse gaming platforms
