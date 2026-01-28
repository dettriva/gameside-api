---
title: Categories API
description: API reference for game category endpoints
---

# Categories API

The Categories API provides endpoints for browsing game categories (genres).

## Endpoints Overview

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/api/categories/` | List all categories | No |
| GET | `/api/categories/<slug>/` | Get category details | No |

## List All Categories

Retrieve a list of all game categories.

### Request

```
GET /api/categories/
```

### Example

``` bash
curl -X GET "http://localhost:8000/api/categories/"
```

### Response

**Success (200 OK)**

``` json
[
  {
    "id": 1,
    "name": "Action",
    "slug": "action",
    "description": "Fast-paced games with combat and reflexes",
    "color": "#ef4444"
  },
  {
    "id": 2,
    "name": "RPG",
    "slug": "rpg",
    "description": "Role-playing games with character progression",
    "color": "#7c3aed"
  },
  {
    "id": 3,
    "name": "Strategy",
    "slug": "strategy",
    "description": "Games requiring tactical thinking and planning",
    "color": "#3b82f6"
  },
  {
    "id": 4,
    "name": "Sports",
    "slug": "sports",
    "description": "Athletic and competitive sports simulations",
    "color": "#22c55e"
  }
]
```

### Errors

| Status | Error | Cause |
|--------|-------|-------|
| 405 | `Method not allowed` | Using non-GET method |

---

## Get Category Details

Retrieve detailed information for a specific category by its slug.

### Request

```
GET /api/categories/<slug>/
```

### Path Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `slug` | string | Yes | Unique category identifier (URL-friendly) |

### Example

``` bash
curl -X GET "http://localhost:8000/api/categories/rpg/"
```

### Response

**Success (200 OK)**

``` json
{
  "id": 2,
  "name": "RPG",
  "slug": "rpg",
  "description": "Role-playing games with character progression",
  "color": "#7c3aed"
}
```

### Errors

| Status | Error | Cause |
|--------|-------|-------|
| 404 | `Category not found` | No category exists with the given slug |
| 405 | `Method not allowed` | Using non-GET method |

---

## Category Object

### Fields

| Field | Type | Description |
|-------|------|-------------|
| `id` | integer | Unique identifier |
| `name` | string | Category display name |
| `slug` | string | URL-friendly identifier |
| `description` | string | Category description (may be empty) |
| `color` | string | Hex color code (e.g., "#7c3aed") |

### Color Field

The `color` field contains a CSS hex color code that can be used for UI styling:

- Format: `#rrggbb` (e.g., `#7c3aed`)
- Default: `#ffffff` (white)

!!! tip "Using Colors in UI"
    Use the category color to create visual distinction in your game catalog:
    ``` css
    .category-badge {
      background-color: var(--category-color);
    }
    ```

---

## Filtering Games by Category

To retrieve games belonging to a specific category, use the Games API with the `category` query parameter:

``` bash
curl -X GET "http://localhost:8000/api/games/?category=rpg"
```

See [Games API](games.md) for more details.

---

## Related Endpoints

- [Games API](games.md) - Browse games (filter by category)
- [Platforms API](platforms.md) - Browse gaming platforms
