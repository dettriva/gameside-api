---
title: Reviews API
description: API reference for game review endpoints
---

# Reviews API

The Reviews API provides endpoints for reading and submitting game reviews. Reading reviews is public; submitting reviews requires authentication.

## Endpoints Overview

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/api/games/<slug>/reviews/` | Get reviews for a game | No |
| GET | `/api/games/reviews/<pk>/` | Get a specific review | No |
| POST | `/api/games/<slug>/reviews/add/` | Submit a review | Yes |

---

## Get Reviews for a Game

Retrieve all reviews for a specific game.

### Request

```
GET /api/games/<slug>/reviews/
```

### Path Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `slug` | string | Yes | Game slug |

### Example

``` bash
curl -X GET "http://localhost:8000/api/games/cyberpunk-2077/reviews/"
```

### Response

**Success (200 OK)**

``` json
[
  {
    "id": 1,
    "rating": 5,
    "comment": "Amazing open world experience! The story is incredible.",
    "game": {
      "id": 1,
      "title": "Cyberpunk 2077",
      "slug": "cyberpunk-2077",
      "description": "An open-world action RPG set in Night City.",
      "cover": "http://localhost:8000/media/games/covers/cyberpunk.jpg",
      "price": "59.99",
      "stock": 100,
      "released_at": "2020-12-10",
      "pegi": "Pegi18",
      "category": { ... },
      "platforms": [ ... ]
    },
    "author": {
      "id": 1,
      "username": "player1",
      "email": "player1@example.com",
      "first_name": "John",
      "last_name": "Doe"
    },
    "created_at": "2024-01-15T10:30:00Z",
    "updated_at": "2024-01-15T10:30:00Z"
  },
  {
    "id": 2,
    "rating": 4,
    "comment": "Great game, had some bugs at launch but mostly fixed now.",
    "game": { ... },
    "author": {
      "id": 2,
      "username": "gamer42",
      "email": "gamer42@example.com",
      "first_name": "Jane",
      "last_name": "Smith"
    },
    "created_at": "2024-01-16T14:20:00Z",
    "updated_at": "2024-01-16T14:20:00Z"
  }
]
```

### Errors

| Status | Error | Cause |
|--------|-------|-------|
| 404 | `Game not found` | No game exists with the given slug |
| 405 | `Method not allowed` | Using non-GET method |

---

## Get a Specific Review

Retrieve a single review by its ID.

### Request

```
GET /api/games/reviews/<pk>/
```

### Path Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `pk` | integer | Yes | Review ID |

### Example

``` bash
curl -X GET "http://localhost:8000/api/games/reviews/1/"
```

### Response

**Success (200 OK)**

``` json
{
  "id": 1,
  "rating": 5,
  "comment": "Amazing open world experience! The story is incredible.",
  "game": {
    "id": 1,
    "title": "Cyberpunk 2077",
    "slug": "cyberpunk-2077",
    "description": "An open-world action RPG set in Night City.",
    "cover": "http://localhost:8000/media/games/covers/cyberpunk.jpg",
    "price": "59.99",
    "stock": 100,
    "released_at": "2020-12-10",
    "pegi": "Pegi18",
    "category": { ... },
    "platforms": [ ... ]
  },
  "author": {
    "id": 1,
    "username": "player1",
    "email": "player1@example.com",
    "first_name": "John",
    "last_name": "Doe"
  },
  "created_at": "2024-01-15T10:30:00Z",
  "updated_at": "2024-01-15T10:30:00Z"
}
```

### Errors

| Status | Error | Cause |
|--------|-------|-------|
| 404 | `Review not found` | No review exists with the given ID |
| 405 | `Method not allowed` | Using non-GET method |

---

## Submit a Review

Add a new review to a game. Requires authentication.

### Request

```
POST /api/games/<slug>/reviews/add/
```

### Path Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `slug` | string | Yes | Game slug |

### Headers

| Header | Value | Required |
|--------|-------|----------|
| `Authorization` | `Bearer <token>` | Yes |
| `Content-Type` | `application/json` | Yes |

### Request Body

| Field | Type | Required | Constraints | Description |
|-------|------|----------|-------------|-------------|
| `rating` | integer | Yes | 1-5 | Rating score |
| `comment` | string | Yes | - | Review text |

### Example

=== "curl"

    ``` bash
    curl -X POST "http://localhost:8000/api/games/cyberpunk-2077/reviews/add/" \
      -H "Authorization: Bearer 550e8400-e29b-41d4-a716-446655440000" \
      -H "Content-Type: application/json" \
      -d '{
        "rating": 5,
        "comment": "Amazing open world experience! The story is incredible."
      }'
    ```

=== "JavaScript"

    ``` javascript
    const response = await fetch(
      'http://localhost:8000/api/games/cyberpunk-2077/reviews/add/',
      {
        method: 'POST',
        headers: {
          'Authorization': 'Bearer 550e8400-e29b-41d4-a716-446655440000',
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          rating: 5,
          comment: 'Amazing open world experience! The story is incredible.'
        })
      }
    );

    const data = await response.json();
    console.log('Review ID:', data.id);
    ```

=== "Python"

    ``` python
    import requests

    response = requests.post(
        'http://localhost:8000/api/games/cyberpunk-2077/reviews/add/',
        headers={
            'Authorization': 'Bearer 550e8400-e29b-41d4-a716-446655440000'
        },
        json={
            'rating': 5,
            'comment': 'Amazing open world experience! The story is incredible.'
        }
    )

    print('Review ID:', response.json()['id'])
    ```

### Response

**Success (201 Created)**

``` json
{
  "id": 3
}
```

### Errors

| Status | Error | Cause |
|--------|-------|-------|
| 400 | `Invalid JSON body` | Request body is not valid JSON |
| 400 | `Missing required fields` | `rating` or `comment` not provided |
| 400 | `Rating is out of range` | Rating is not between 1 and 5 |
| 400 | `Invalid authentication token` | Token format invalid |
| 401 | `Unregistered authentication token` | Token not found |
| 404 | `Game not found` | No game exists with the given slug |

---

## Review Object

### Fields

| Field | Type | Description |
|-------|------|-------------|
| `id` | integer | Unique review identifier |
| `rating` | integer | Rating score (1-5) |
| `comment` | string | Review text |
| `game` | object | Full game object |
| `author` | object | User who wrote the review |
| `created_at` | string | Creation timestamp (ISO 8601) |
| `updated_at` | string | Last update timestamp (ISO 8601) |

### Rating Scale

| Rating | Meaning |
|--------|---------|
| 1 | Very Poor |
| 2 | Poor |
| 3 | Average |
| 4 | Good |
| 5 | Excellent |

### Author Object

| Field | Type | Description |
|-------|------|-------------|
| `id` | integer | User ID |
| `username` | string | Username |
| `email` | string | Email address |
| `first_name` | string | First name |
| `last_name` | string | Last name |

---

## Displaying Reviews

### Calculate Average Rating

To calculate the average rating for a game, fetch all reviews and compute the mean:

=== "JavaScript"

    ``` javascript
    const reviews = await fetch(
      'http://localhost:8000/api/games/cyberpunk-2077/reviews/'
    ).then(r => r.json());

    const avgRating = reviews.length > 0
      ? reviews.reduce((sum, r) => sum + r.rating, 0) / reviews.length
      : 0;

    console.log(`Average: ${avgRating.toFixed(1)} stars`);
    ```

=== "Python"

    ``` python
    import requests

    reviews = requests.get(
        'http://localhost:8000/api/games/cyberpunk-2077/reviews/'
    ).json()

    avg_rating = (
        sum(r['rating'] for r in reviews) / len(reviews)
        if reviews else 0
    )

    print(f"Average: {avg_rating:.1f} stars")
    ```

### Star Display

Convert ratings to visual stars:

``` javascript
function toStars(rating) {
  return '★'.repeat(rating) + '☆'.repeat(5 - rating);
}

console.log(toStars(4)); // "★★★★☆"
```

---

## Related Endpoints

- [Games API](games.md) - Browse games
- [Authentication](../authentication.md) - Get access token for submitting reviews
