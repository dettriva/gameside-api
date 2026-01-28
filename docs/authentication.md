---
title: Authentication
description: How authentication works in the GameSide API
---

# Authentication

GameSide uses token-based authentication for protected endpoints. Tokens are UUID-based and must be included in the `Authorization` header.

---

## Overview

| Aspect | Details |
|--------|---------|
| Token Type | UUID v4 |
| Header Format | `Authorization: Bearer <token>` |
| Token Lifetime | Persistent (no expiration) |
| Token Storage | Database (Token model) |

---

## Authentication Flow

```mermaid
sequenceDiagram
    participant C as Client
    participant A as /api/auth/
    participant U as User Model
    participant T as Token Model

    C->>A: POST {username, password}
    A->>U: Validate credentials

    alt Invalid credentials
        A-->>C: 401 Invalid credentials
    else Valid credentials
        A->>T: Get user's token
        T-->>A: Token UUID
        A-->>C: 200 {token: "uuid"}
    end

    Note over C: Store token securely

    C->>A: Request to protected endpoint
    Note over C: Header: Authorization: Bearer token

    A->>T: Lookup token
    alt Token found
        T-->>A: Return associated user
        A-->>C: 200 Success + data
    else Token not found
        A-->>C: 401 Unregistered token
    end
```

---

## Obtaining a Token

Send a POST request to the authentication endpoint with valid credentials.

### Endpoint

```
POST /api/auth/
```

### Request

=== "curl"

    ```bash
    curl -X POST "http://localhost:8000/api/auth/" \
      -H "Content-Type: application/json" \
      -d '{
        "username": "player1",
        "password": "secret123"
      }'
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch('http://localhost:8000/api/auth/', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        username: 'player1',
        password: 'secret123'
      })
    });

    const data = await response.json();
    console.log(data.token);
    ```

=== "Python"

    ```python
    import requests

    response = requests.post(
        'http://localhost:8000/api/auth/',
        json={
            'username': 'player1',
            'password': 'secret123'
        }
    )

    token = response.json()['token']
    print(token)
    ```

### Request Body

| Field | Type | Required | Description |
|-------|------|:--------:|-------------|
| `username` | string | ✓ | User's username |
| `password` | string | ✓ | User's password |

### Response

??? success "Success (200 OK)"
    ```json
    {
      "token": "550e8400-e29b-41d4-a716-446655440000"
    }
    ```

??? failure "Error Responses"
    | Status | Response | Cause |
    |:------:|----------|-------|
    | 400 | `{"error": "Invalid JSON body"}` | Malformed JSON |
    | 400 | `{"error": "Missing required fields"}` | Missing username or password |
    | 401 | `{"error": "Invalid credentials"}` | Wrong username or password |
    | 404 | `{"error": "Token not found"}` | User has no token |

---

## Using the Token

Include the token in the `Authorization` header for all protected endpoints.

### Header Format

```
Authorization: Bearer <token>
```

!!! warning "Token Format"
    The token must be a valid UUID in the format:
    `xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx`

### Example Request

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
        'Authorization': 'Bearer 550e8400-e29b-41d4-a716-446655440000',
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({})
    });
    ```

=== "Python"

    ```python
    import requests

    response = requests.post(
        'http://localhost:8000/api/orders/add/',
        headers={
            'Authorization': 'Bearer 550e8400-e29b-41d4-a716-446655440000'
        },
        json={}
    )
    ```

---

## Token Validation

```mermaid
flowchart TD
    A[Request Arrives] --> B{Authorization Header?}
    B -->|Missing| C[400 Invalid token]
    B -->|Present| D{Valid Bearer Format?}
    D -->|Invalid| C
    D -->|Valid| E{Token in Database?}
    E -->|Not Found| F[401 Unregistered token]
    E -->|Found| G[Attach User to Request]
    G --> H[Proceed to View]
```

### Authentication Errors

| Status | Error | Cause |
|:------:|-------|-------|
| 400 | `Invalid authentication token` | Token format invalid (not UUID) |
| 401 | `Unregistered authentication token` | Token not found in database |

---

## Endpoint Access

### Protected Endpoints

!!! warning "Authentication Required"
    These endpoints require a valid `Authorization: Bearer <token>` header.

| Method | Endpoint | Description |
|:------:|----------|-------------|
| `POST` | `/api/games/<slug>/reviews/add/` | Add a review |
| `POST` | `/api/orders/add/` | Create order |
| `GET` | `/api/orders/<pk>/` | Get order details |
| `GET` | `/api/orders/<pk>/games/` | Get games in order |
| `POST` | `/api/orders/<pk>/games/add/` | Add game to order |
| `POST` | `/api/orders/<pk>/status/` | Change order status |
| `POST` | `/api/orders/<pk>/pay/` | Process payment |

### Public Endpoints

| Method | Endpoint | Description |
|:------:|----------|-------------|
| `POST` | `/api/auth/` | Obtain token |
| `GET` | `/api/games/` | List games |
| `GET` | `/api/games/<slug>/` | Get game |
| `GET` | `/api/games/<slug>/reviews/` | Get reviews |
| `GET` | `/api/categories/` | List categories |
| `GET` | `/api/platforms/` | List platforms |

---

## Token Model

Tokens are stored in the database with this structure:

| Field | Type | Description |
|-------|------|-------------|
| `user` | OneToOneField | Reference to User |
| `key` | UUIDField | Unique token (auto-generated) |
| `created_at` | DateTimeField | Creation timestamp |

!!! info "One Token Per User"
    Each user has exactly one token. The token is created when the user account is set up and persists indefinitely.

---

## Next Steps

<div class="grid cards" markdown>

-   **Games API**

    ---

    Browse the game catalog.

    [View Docs →](api/games.md)

-   **Orders API**

    ---

    Manage orders (requires auth).

    [View Docs →](api/orders.md)

-   **Error Handling**

    ---

    Understand error responses.

    [View Docs →](errors.md)

</div>
