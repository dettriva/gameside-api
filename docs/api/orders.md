---
title: Orders API
description: API reference for order management and payment endpoints
---

# Orders API

The Orders API provides endpoints for creating orders, managing shopping carts, and processing payments.

!!! warning "Authentication Required"
    All order endpoints require a valid Bearer token. See [Authentication](../authentication.md) for details.

---

## Order Workflow

```mermaid
stateDiagram-v2
    [*] --> Initiated: POST /orders/add/

    Initiated --> Initiated: Add Games
    Initiated --> Confirmed: status=2
    Initiated --> Cancelled: status=-1

    Confirmed --> Paid: POST /pay/

    Cancelled --> [*]
    Paid --> [*]
```

---

## Endpoints Overview

| Method | Endpoint | Description |
|:------:|----------|-------------|
| `POST` | `/api/orders/add/` | Create a new order |
| `GET` | `/api/orders/<pk>/` | Get order details |
| `GET` | `/api/orders/<pk>/games/` | Get games in order |
| `POST` | `/api/orders/<pk>/games/add/` | Add game to order |
| `POST` | `/api/orders/<pk>/status/` | Change order status |
| `POST` | `/api/orders/<pk>/pay/` | Process payment |

---

## Create Order

Create a new empty order for the authenticated user.

### Request

```
POST /api/orders/add/
```

### Headers

| Header | Value | Required |
|--------|-------|:--------:|
| `Authorization` | `Bearer <token>` | ✓ |
| `Content-Type` | `application/json` | ✓ |

### Request Body

```json
{}
```

!!! note "Empty Body Required"
    The request body should be an empty JSON object. The order is created with status `INITIATED`.

### Example

=== "curl"

    ```bash
    curl -X POST "http://localhost:8000/api/orders/add/" \
      -H "Authorization: Bearer 550e8400-e29b-41d4-a716-446655440000" \
      -H "Content-Type: application/json" \
      -d '{}'
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch('http://localhost:8000/api/orders/add/', {
      method: 'POST',
      headers: {
        'Authorization': 'Bearer <token>',
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({})
    });
    const { id } = await response.json();
    ```

### Response

??? success "Success (201 Created)"
    ```json
    {
      "id": 42
    }
    ```

??? failure "Errors"
    | Status | Error |
    |:------:|-------|
    | 400 | `Invalid authentication token` |
    | 401 | `Unregistered authentication token` |

---

## Get Order Details

Retrieve details of a specific order.

!!! info "Ownership"
    Users can only access their own orders.

### Request

```
GET /api/orders/<pk>/
```

### Path Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `pk` | integer | Order ID |

### Example

```bash
curl -X GET "http://localhost:8000/api/orders/42/" \
  -H "Authorization: Bearer 550e8400-e29b-41d4-a716-446655440000"
```

### Response

??? success "Success (200 OK)"
    ```json
    {
      "id": 42,
      "status": "Confirmed",
      "key": null,
      "user": {
        "id": 1,
        "username": "player1",
        "email": "player1@example.com",
        "first_name": "John",
        "last_name": "Doe"
      },
      "games": [
        {
          "id": 1,
          "title": "Cyberpunk 2077",
          "slug": "cyberpunk-2077",
          "price": "59.99",
          "stock": 99
        }
      ],
      "created_at": "2024-01-15T10:30:00Z",
      "updated_at": "2024-01-15T10:35:00Z",
      "price": "59.99"
    }
    ```

??? failure "Errors"
    | Status | Error |
    |:------:|-------|
    | 400 | `Invalid authentication token` |
    | 401 | `Unregistered authentication token` |
    | 403 | `User is not the owner of requested order` |
    | 404 | `order not found` |

---

## Get Games in Order

Retrieve the list of games in a specific order.

### Request

```
GET /api/orders/<pk>/games/
```

### Example

```bash
curl -X GET "http://localhost:8000/api/orders/42/games/" \
  -H "Authorization: Bearer 550e8400-e29b-41d4-a716-446655440000"
```

### Response

??? success "Success (200 OK)"
    ```json
    [
      {
        "id": 1,
        "title": "Cyberpunk 2077",
        "slug": "cyberpunk-2077",
        "price": "59.99"
      },
      {
        "id": 2,
        "title": "The Witcher 3",
        "slug": "the-witcher-3",
        "price": "29.99"
      }
    ]
    ```

---

## Add Game to Order

Add a game to an existing order.

```mermaid
flowchart LR
    A[Add Game] --> B{Game in stock?}
    B -->|No| C[400 Game out of stock]
    B -->|Yes| D[Decrement stock]
    D --> E[Add to order]
    E --> F[Return count]
```

!!! info "Stock Management"
    When a game is added, its stock is automatically decremented by 1.

### Request

```
POST /api/orders/<pk>/games/add/
```

### Request Body

| Field | Type | Required | Description |
|-------|------|:--------:|-------------|
| `game-slug` | string | ✓ | Slug of the game to add |

### Example

```bash
curl -X POST "http://localhost:8000/api/orders/42/games/add/" \
  -H "Authorization: Bearer 550e8400-e29b-41d4-a716-446655440000" \
  -H "Content-Type: application/json" \
  -d '{"game-slug": "cyberpunk-2077"}'
```

### Response

??? success "Success (200 OK)"
    ```json
    {
      "num-games-in-order": 2
    }
    ```

??? failure "Errors"
    | Status | Error |
    |:------:|-------|
    | 400 | `Missing required fields` |
    | 400 | `Game out of stock` |
    | 404 | `Game not found` |
    | 404 | `order not found` |

---

## Change Order Status

Update the status of an order.

```mermaid
flowchart TD
    A[Change Status] --> B{Current = Initiated?}
    B -->|No| C[400 Invalid transition]
    B -->|Yes| D{New Status?}
    D -->|2| E[Set Confirmed]
    D -->|-1| F[Set Cancelled]
    D -->|Other| G[400 Invalid status]
    F --> H[Restore stock]
```

!!! warning "Restricted Transitions"
    Status can only be changed from `INITIATED`. Confirmed or cancelled orders cannot be modified.

### Request

```
POST /api/orders/<pk>/status/
```

### Request Body

| Field | Type | Required | Values |
|-------|------|:--------:|--------|
| `status` | integer | ✓ | `2` (Confirm) or `-1` (Cancel) |

### Status Codes

| Code | Status | Description |
|:----:|--------|-------------|
| `2` | Confirmed | Ready for payment |
| `-1` | Cancelled | Order cancelled, stock restored |

### Examples

=== "Confirm"

    ```bash
    curl -X POST "http://localhost:8000/api/orders/42/status/" \
      -H "Authorization: Bearer <token>" \
      -H "Content-Type: application/json" \
      -d '{"status": 2}'
    ```

=== "Cancel"

    ```bash
    curl -X POST "http://localhost:8000/api/orders/42/status/" \
      -H "Authorization: Bearer <token>" \
      -H "Content-Type: application/json" \
      -d '{"status": -1}'
    ```

### Response

??? success "Success (200 OK)"
    ```json
    {
      "status": "Confirmed"
    }
    ```

!!! tip "Stock Restoration"
    When cancelled, stock for all games in the order is automatically restored.

---

## Process Payment

Complete payment for a confirmed order.

```mermaid
sequenceDiagram
    participant C as Client
    participant A as API
    participant O as Order

    C->>A: POST /orders/42/pay/
    A->>O: Check status

    alt Not Confirmed
        A-->>C: 400 Must be confirmed
    else Confirmed
        A->>A: Validate card
        alt Invalid card
            A-->>C: 400 Invalid card details
        else Valid card
            A->>O: Set status = PAID
            A->>O: Generate key
            A-->>C: 200 {status, key}
        end
    end
```

### Request

```
POST /api/orders/<pk>/pay/
```

### Request Body

| Field | Type | Format | Description |
|-------|------|--------|-------------|
| `card-number` | string | `XXXX-XXXX-XXXX-XXXX` | Card number |
| `exp-date` | string | `MM/YYYY` | Expiration date |
| `cvc` | string | `DDD` | 3-digit CVC |

### Example

```bash
curl -X POST "http://localhost:8000/api/orders/42/pay/" \
  -H "Authorization: Bearer 550e8400-e29b-41d4-a716-446655440000" \
  -H "Content-Type: application/json" \
  -d '{
    "card-number": "1234-5678-9012-3456",
    "exp-date": "12/2025",
    "cvc": "123"
  }'
```

### Response

??? success "Success (200 OK)"
    ```json
    {
      "status": "Paid",
      "key": "a1b2c3d4-e5f6-7890-abcd-ef1234567890"
    }
    ```

!!! success "Order Key"
    The `key` is a UUID proof of purchase. Store it for future reference.

??? failure "Errors"
    | Status | Error |
    |:------:|-------|
    | 400 | `Invalid card number` |
    | 400 | `Invalid expiration date` |
    | 400 | `Invalid CVC` |
    | 400 | `Card expired` |
    | 400 | `Orders can only be paid when confirmed` |

---

## Order Object

### Fields

| Field | Type | Description |
|-------|------|-------------|
| `id` | integer | Unique identifier |
| `status` | string | Current status |
| `key` | string/null | UUID (after payment) |
| `user` | object | Owner details |
| `games` | array | Games in order |
| `created_at` | string | ISO 8601 timestamp |
| `updated_at` | string | ISO 8601 timestamp |
| `price` | string | Total price |

### Order Status Values

| Status | Code | Description |
|--------|:----:|-------------|
| Initiated | `1` | Games can be added |
| Confirmed | `2` | Ready for payment |
| Paid | `3` | Payment complete |
| Cancelled | `-1` | Order cancelled |

---

## Complete Workflow Example

```mermaid
sequenceDiagram
    participant C as Client
    participant A as API

    Note over C,A: 1. Create Order
    C->>A: POST /orders/add/
    A-->>C: {id: 42}

    Note over C,A: 2. Add Games
    C->>A: POST /orders/42/games/add/
    A-->>C: {num-games-in-order: 1}

    C->>A: POST /orders/42/games/add/
    A-->>C: {num-games-in-order: 2}

    Note over C,A: 3. Confirm Order
    C->>A: POST /orders/42/status/ {status: 2}
    A-->>C: {status: "Confirmed"}

    Note over C,A: 4. Process Payment
    C->>A: POST /orders/42/pay/
    A-->>C: {status: "Paid", key: "uuid"}
```

---

## Related

<div class="grid cards" markdown>

-   **Games API**

    ---

    Browse games to add to orders.

    [View Docs →](games.md)

-   **Authentication**

    ---

    Get your access token.

    [View Docs →](../authentication.md)

</div>
