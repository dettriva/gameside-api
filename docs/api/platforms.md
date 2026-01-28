---
title: Platforms API
description: API reference for gaming platform endpoints
---

# Platforms API

The Platforms API provides endpoints for browsing gaming platforms (PC, PlayStation, Xbox, etc.).

## Endpoints Overview

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/api/platforms/` | List all platforms | No |
| GET | `/api/platforms/<slug>/` | Get platform details | No |

## List All Platforms

Retrieve a list of all gaming platforms.

### Request

```
GET /api/platforms/
```

### Example

``` bash
curl -X GET "http://localhost:8000/api/platforms/"
```

### Response

**Success (200 OK)**

``` json
[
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
    "description": "Sony PlayStation 5 console",
    "logo": "http://localhost:8000/media/platforms/logos/ps5.png"
  },
  {
    "id": 3,
    "name": "Xbox Series X",
    "slug": "xbox-series-x",
    "description": "Microsoft Xbox Series X console",
    "logo": "http://localhost:8000/media/platforms/logos/xbox.png"
  },
  {
    "id": 4,
    "name": "Nintendo Switch",
    "slug": "nintendo-switch",
    "description": "Nintendo Switch hybrid console",
    "logo": "http://localhost:8000/media/platforms/logos/switch.png"
  }
]
```

### Errors

| Status | Error | Cause |
|--------|-------|-------|
| 405 | `Method not allowed` | Using non-GET method |

---

## Get Platform Details

Retrieve detailed information for a specific platform by its slug.

### Request

```
GET /api/platforms/<slug>/
```

### Path Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `slug` | string | Yes | Unique platform identifier (URL-friendly) |

### Example

``` bash
curl -X GET "http://localhost:8000/api/platforms/playstation-5/"
```

### Response

**Success (200 OK)**

``` json
{
  "id": 2,
  "name": "PlayStation 5",
  "slug": "playstation-5",
  "description": "Sony PlayStation 5 console",
  "logo": "http://localhost:8000/media/platforms/logos/ps5.png"
}
```

### Errors

| Status | Error | Cause |
|--------|-------|-------|
| 404 | `Platform not found` | No platform exists with the given slug |
| 405 | `Method not allowed` | Using non-GET method |

---

## Platform Object

### Fields

| Field | Type | Description |
|-------|------|-------------|
| `id` | integer | Unique identifier |
| `name` | string | Platform display name |
| `slug` | string | URL-friendly identifier |
| `description` | string | Platform description (may be empty) |
| `logo` | string | Absolute URL to platform logo image |

### Logo Field

The `logo` field contains an absolute URL to the platform's logo image:

- Default: `media/platforms/logos/default.png`
- Format: PNG, JPG, or other image formats
- Usage: Display alongside platform name in UI

!!! tip "Displaying Platform Logos"
    ``` html
    <img src="{{ platform.logo }}" alt="{{ platform.name }}" />
    ```

---

## Filtering Games by Platform

To retrieve games available on a specific platform, use the Games API with the `platform` query parameter:

``` bash
curl -X GET "http://localhost:8000/api/games/?platform=pc"
```

See [Games API](games.md) for more details.

---

## Platform-Game Relationship

Games can be available on multiple platforms. When you retrieve a game, the `platforms` field contains an array of all platforms the game supports:

``` json
{
  "title": "Cyberpunk 2077",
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
      "description": "Sony PlayStation 5 console",
      "logo": "http://localhost:8000/media/platforms/logos/ps5.png"
    }
  ]
}
```

---

## Related Endpoints

- [Games API](games.md) - Browse games (filter by platform)
- [Categories API](categories.md) - Browse game categories
