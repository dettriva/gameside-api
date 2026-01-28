---
title: Architecture
description: High-level system design and structure of the GameSide API
---

# Architecture Overview

GameSide follows Django's app-based architecture pattern, organizing functionality into discrete, reusable modules.

---

## System Architecture

```mermaid
flowchart TB
    subgraph Clients["Client Applications"]
        Web[Web App]
        Mobile[Mobile App]
        Third[Third-party]
    end

    subgraph API["GameSide API"]
        Router[URL Router]
        Auth[Auth Middleware]
        Views[View Functions]
        Serial[Serializers]
    end

    subgraph Data["Data Layer"]
        Models[Django ORM]
        DB[(SQLite Database)]
    end

    Clients -->|HTTP/JSON| Router
    Router --> Auth
    Auth --> Views
    Views --> Serial
    Serial --> Models
    Models --> DB
```

---

## Request Flow

```mermaid
sequenceDiagram
    participant C as Client
    participant R as Router
    participant A as Auth Decorator
    participant V as View Function
    participant S as Serializer
    participant D as Database

    C->>R: HTTP Request
    R->>A: Route to View

    alt Protected Endpoint
        A->>A: Validate Token
        alt Invalid Token
            A-->>C: 401 Unauthorized
        end
    end

    A->>V: Execute View
    V->>D: Query Data
    D-->>V: Model Instances
    V->>S: Serialize
    S-->>V: JSON Dict
    V-->>C: JSON Response
```

---

## Module Structure

The GameSide API is organized into distinct Django apps:

```mermaid
flowchart LR
    subgraph Core["Core Apps"]
        users[users]
        games[games]
        orders[orders]
    end

    subgraph Metadata["Metadata Apps"]
        categories[categories]
        platforms[platforms]
    end

    subgraph Shared["Utilities"]
        shared[shared]
    end

    users -->|Token Auth| games
    users -->|Token Auth| orders
    categories -->|FK| games
    platforms -->|M2M| games
    games -->|M2M| orders
    shared -.->|Decorators| Core
    shared -.->|Serializers| Core
```

### App Responsibilities

=== "users"

    Handles authentication and token management.

    | File | Purpose |
    |------|---------|
    | `models.py` | Token model (UUID-based) |
    | `views.py` | Authentication endpoint |
    | `decorators.py` | `@auth_required` decorator |

=== "games"

    Manages game catalog and user reviews.

    | File | Purpose |
    |------|---------|
    | `models.py` | Game and Review models |
    | `views.py` | Game listing, detail, review endpoints |
    | `serializers.py` | Game and review serialization |

=== "categories"

    Organizes games into genre categories.

    | File | Purpose |
    |------|---------|
    | `models.py` | Category model with color field |
    | `views.py` | Category list and detail endpoints |

=== "platforms"

    Manages gaming platforms.

    | File | Purpose |
    |------|---------|
    | `models.py` | Platform model with logo support |
    | `views.py` | Platform list and detail endpoints |

=== "orders"

    Handles shopping cart and payment processing.

    | File | Purpose |
    |------|---------|
    | `models.py` | Order model with status workflow |
    | `views.py` | Order CRUD, cart management, payment |

=== "shared"

    Common utilities used across all apps.

    | File | Purpose |
    |------|---------|
    | `serializers.py` | BaseSerializer class |
    | `decorators.py` | Common decorators |

---

## Data Model

```mermaid
erDiagram
    User ||--o| Token : has
    User ||--o{ Review : writes
    User ||--o{ Order : places

    Game ||--o{ Review : receives
    Game }o--|| Category : belongs_to
    Game }o--o{ Platform : available_on

    Order }o--o{ Game : contains

    User {
        int id PK
        string username
        string password
        string email
    }

    Token {
        int id PK
        uuid key UK
        int user_id FK
        datetime created_at
    }

    Game {
        int id PK
        string title UK
        string slug UK
        text description
        string cover
        decimal price
        int stock
        date released_at
        int pegi
        int category_id FK
    }

    Category {
        int id PK
        string name UK
        string slug UK
        text description
        string color
    }

    Platform {
        int id PK
        string name UK
        string slug UK
        text description
        string logo
    }

    Review {
        int id PK
        int rating
        string comment
        int game_id FK
        int author_id FK
        datetime created_at
    }

    Order {
        int id PK
        int status
        uuid key
        int user_id FK
        datetime created_at
    }
```

### Model Relationships

| Relationship | Type | Description |
|--------------|------|-------------|
| User → Token | One-to-One | Each user has one authentication token |
| User → Review | One-to-Many | Users can write multiple reviews |
| User → Order | One-to-Many | Users can have multiple orders |
| Game → Category | Many-to-One | Each game belongs to one category (optional) |
| Game → Platform | Many-to-Many | Games can be on multiple platforms |
| Game → Review | One-to-Many | Games can have multiple reviews |
| Order → Game | Many-to-Many | Orders can contain multiple games |

---

## Order State Machine

```mermaid
stateDiagram-v2
    [*] --> Initiated: POST /orders/add/

    Initiated --> Initiated: Add Games
    Initiated --> Confirmed: status=2
    Initiated --> Cancelled: status=-1

    Confirmed --> Paid: POST /orders/pay/

    Cancelled --> [*]
    Paid --> [*]

    note right of Initiated
        Stock decremented
        when games added
    end note

    note right of Cancelled
        Stock restored
        for all games
    end note

    note right of Paid
        Order key (UUID)
        generated
    end note
```

### Order Status Codes

| Status | Code | Description |
|--------|:----:|-------------|
| Initiated | `1` | Order created, games can be added |
| Confirmed | `2` | Order confirmed, ready for payment |
| Paid | `3` | Payment completed, key generated |
| Cancelled | `-1` | Order cancelled, stock restored |

---

## Authentication Flow

```mermaid
sequenceDiagram
    participant C as Client
    participant A as /api/auth/
    participant T as Token Model
    participant U as User Model

    C->>A: POST {username, password}
    A->>U: Authenticate credentials

    alt Invalid credentials
        A-->>C: 401 Invalid credentials
    else Valid credentials
        A->>T: Get user token
        T-->>A: Token UUID
        A-->>C: 200 {token: "uuid"}
    end

    Note over C: Store token securely

    C->>A: GET /api/orders/1/
    Note over C: Authorization: Bearer token

    A->>T: Validate token
    alt Token valid
        T-->>A: User attached
        A-->>C: 200 Order data
    else Token invalid
        A-->>C: 401 Unauthorized
    end
```

---

## Decorator Pipeline

!!! info "Request Processing"
    Each protected endpoint uses a chain of decorators that process the request in sequence.

```mermaid
flowchart LR
    A[Request] --> B["@check_allowed_method"]
    B --> C["@auth_required"]
    C --> D["@parse_json_to_python"]
    D --> E["@get_instance_or_404"]
    E --> F[View Function]
    F --> G[Response]

    B -.->|405| X[Method Not Allowed]
    C -.->|401| Y[Unauthorized]
    D -.->|400| Z[Invalid JSON]
    E -.->|404| W[Not Found]
```

| Decorator | Purpose | Error |
|-----------|---------|:-----:|
| `@check_allowed_method` | Validates HTTP method | 405 |
| `@auth_required` | Validates Bearer token | 400/401 |
| `@parse_json_to_python` | Parses JSON body | 400 |
| `@get_instance_or_404` | Retrieves model instance | 404 |

---

## Project Structure

```
gameside/
├── main/                    # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── users/                   # Authentication
├── games/                   # Game catalog & reviews
├── categories/              # Game categories
├── platforms/               # Gaming platforms
├── orders/                  # Order management
├── shared/                  # Common utilities
├── media/                   # Uploaded files
│   ├── games/covers/
│   └── platforms/logos/
├── tests/                   # Test suite
├── manage.py
└── pyproject.toml
```

---

## Next Steps

<div class="grid cards" markdown>

-   **Authentication**

    ---

    Understand token-based authentication in detail.

    [Auth Guide →](authentication.md)

-   **API Reference**

    ---

    Explore all available endpoints.

    [Games API →](api/games.md)

-   **Error Handling**

    ---

    Learn about error responses and status codes.

    [Errors →](errors.md)

</div>
