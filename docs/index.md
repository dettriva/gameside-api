---
title: Home
description: Complete API reference for the GameSide video game store backend
---

# GameSide API

**A RESTful API backend for video game e-commerce platforms.**

GameSide provides endpoints for managing games, categories, platforms, user reviews, and order processing with secure payment handling.

---

<div class="grid cards" markdown>

-   :video_game: **Game Catalog**

    ---

    Browse games with filtering by category and platform. Includes pricing, stock, PEGI ratings, and cover images.

    [:octicons-arrow-right-24: Games API](api/games.md)

-   :key: **Authentication**

    ---

    Token-based authentication for secure access to protected endpoints like reviews and orders.

    [:octicons-arrow-right-24: Auth Guide](authentication.md)

-   :star: **User Reviews**

    ---

    Authenticated users can rate games (1-5 stars) and leave comments to help other customers.

    [:octicons-arrow-right-24: Reviews API](api/reviews.md)

-   :shopping_cart: **Order Processing**

    ---

    Full order lifecycle from cart creation to payment processing with card validation.

    [:octicons-arrow-right-24: Orders API](api/orders.md)

</div>

---

## Quick Start

### 1. Browse the Game Catalog

```bash
curl -X GET "http://localhost:8000/api/games/?category=action&platform=pc"
```

### 2. Authenticate

```bash
curl -X POST "http://localhost:8000/api/auth/" \
  -H "Content-Type: application/json" \
  -d '{"username": "player1", "password": "secret123"}'
```

??? success "Response"
    ```json
    {
      "token": "550e8400-e29b-41d4-a716-446655440000"
    }
    ```

### 3. Submit a Review

```bash
curl -X POST "http://localhost:8000/api/games/cyberpunk-2077/reviews/add/" \
  -H "Authorization: Bearer 550e8400-e29b-41d4-a716-446655440000" \
  -H "Content-Type: application/json" \
  -d '{"rating": 5, "comment": "Amazing open world experience!"}'
```

### 4. Create an Order

```bash
curl -X POST "http://localhost:8000/api/orders/add/" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{}'
```

---

## API Flow

```mermaid
flowchart LR
    A[Client] --> B{Authenticated?}
    B -->|No| C[Public Endpoints]
    B -->|Yes| D[Protected Endpoints]

    C --> E[GET /games/]
    C --> F[GET /categories/]
    C --> G[GET /platforms/]
    C --> H[POST /auth/]

    D --> I[POST /reviews/add/]
    D --> J[POST /orders/add/]
    D --> K[POST /orders/pay/]
```

---

## Endpoints Overview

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

!!! warning "Authentication Required"
    These endpoints require a valid `Authorization: Bearer <token>` header.

| Method | Endpoint | Description |
|:------:|----------|-------------|
| `POST` | `/api/games/<slug>/reviews/add/` | Submit a review |
| `POST` | `/api/orders/add/` | Create order |
| `GET` | `/api/orders/<pk>/` | Get order details |
| `POST` | `/api/orders/<pk>/games/add/` | Add game to order |
| `POST` | `/api/orders/<pk>/status/` | Update order status |
| `POST` | `/api/orders/<pk>/pay/` | Process payment |

---

## Response Format

=== "Success"

    ```json
    {
      "id": 1,
      "title": "Cyberpunk 2077",
      "price": "59.99",
      "stock": 100
    }
    ```

=== "Error"

    ```json
    {
      "error": "Description of what went wrong"
    }
    ```

---

## Status Codes

| Code | Description |
|:----:|-------------|
| `200` | Success |
| `201` | Resource created |
| `400` | Bad request (invalid input) |
| `401` | Unauthorized (invalid credentials/token) |
| `403` | Forbidden (access denied) |
| `404` | Resource not found |
| `405` | Method not allowed |

---

## Next Steps

<div class="grid cards" markdown>

-   **Installation**

    ---

    Set up the GameSide API for local development.

    [Get Started :material-arrow-right:](installation.md)

-   **Architecture**

    ---

    Understand the system design and data flow.

    [Learn More :material-arrow-right:](architecture.md)

</div>
