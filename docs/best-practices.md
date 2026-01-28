---
title: Best Practices
description: Usage recommendations and security considerations for the GameSide API
---

# Best Practices

This guide covers recommended patterns and security considerations when integrating with the GameSide API.

## Authentication

### Token Storage

Store authentication tokens securely on the client side.

!!! danger "Never Store Tokens Insecurely"
    - Never store tokens in localStorage for web applications (vulnerable to XSS)
    - Never include tokens in URLs
    - Never log tokens in client-side code

=== "Web Applications"

    Use HTTP-only cookies or secure session storage:

    ``` javascript
    // Store in sessionStorage (cleared when browser closes)
    sessionStorage.setItem('auth_token', token);

    // Retrieve for API calls
    const token = sessionStorage.getItem('auth_token');
    ```

=== "Mobile Applications"

    Use platform-specific secure storage:

    ``` swift
    // iOS - Keychain
    KeychainService.save(token, for: "gameside_token")
    ```

    ``` kotlin
    // Android - EncryptedSharedPreferences
    val prefs = EncryptedSharedPreferences.create(...)
    prefs.edit().putString("gameside_token", token).apply()
    ```

### Token Refresh

Since GameSide tokens do not expire, handle token invalidation gracefully:

``` javascript
async function authenticatedRequest(url, options = {}) {
  const token = getStoredToken();

  const response = await fetch(url, {
    ...options,
    headers: {
      ...options.headers,
      'Authorization': `Bearer ${token}`,
    },
  });

  if (response.status === 401) {
    // Token is invalid, redirect to login
    clearStoredToken();
    window.location.href = '/login';
    return;
  }

  return response;
}
```

---

## API Usage

### Request Headers

Always include proper headers with your requests:

``` bash
curl -X POST "http://localhost:8000/api/orders/add/" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json" \
  -d '{}'
```

| Header | Value | When Required |
|--------|-------|---------------|
| `Authorization` | `Bearer <token>` | Protected endpoints |
| `Content-Type` | `application/json` | POST requests with body |
| `Accept` | `application/json` | All requests (recommended) |

### Handling Pagination

When dealing with large datasets, implement pagination on the client:

``` javascript
class GameCatalog {
  constructor() {
    this.games = [];
    this.pageSize = 20;
  }

  async loadGames(category = null, platform = null) {
    let url = '/api/games/';
    const params = new URLSearchParams();

    if (category) params.append('category', category);
    if (platform) params.append('platform', platform);

    if (params.toString()) {
      url += '?' + params.toString();
    }

    const response = await fetch(url);
    this.games = await response.json();
    return this.games;
  }

  getPage(pageNumber) {
    const start = pageNumber * this.pageSize;
    return this.games.slice(start, start + this.pageSize);
  }
}
```

### Caching Strategies

Implement caching for read-only data:

``` javascript
const cache = new Map();
const CACHE_TTL = 5 * 60 * 1000; // 5 minutes

async function getCachedGames(filters = {}) {
  const cacheKey = JSON.stringify(filters);
  const cached = cache.get(cacheKey);

  if (cached && Date.now() - cached.timestamp < CACHE_TTL) {
    return cached.data;
  }

  const data = await fetchGames(filters);
  cache.set(cacheKey, { data, timestamp: Date.now() });

  return data;
}
```

!!! tip "What to Cache"
    - Game catalog (changes infrequently)
    - Categories (rarely changes)
    - Platforms (rarely changes)
    - **Don't cache:** Orders, stock levels, or user-specific data

---

## Order Processing

### Order Workflow

Follow the correct order lifecycle:

```
1. Create Order    → POST /api/orders/add/
2. Add Games       → POST /api/orders/<pk>/games/add/ (repeat)
3. Confirm Order   → POST /api/orders/<pk>/status/ {"status": 2}
4. Process Payment → POST /api/orders/<pk>/pay/
```

### Check Stock Before Adding

Verify stock availability before adding games:

``` javascript
async function addGameToOrder(orderId, gameSlug) {
  // First, check if game is in stock
  const game = await fetch(`/api/games/${gameSlug}/`).then(r => r.json());

  if (game.stock === 0) {
    throw new Error('Game is out of stock');
  }

  // Add to order
  return fetch(`/api/orders/${orderId}/games/add/`, {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${token}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ 'game-slug': gameSlug }),
  });
}
```

### Handle Order Errors Gracefully

``` javascript
async function processPayment(orderId, cardDetails) {
  try {
    const response = await fetch(`/api/orders/${orderId}/pay/`, {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(cardDetails),
    });

    const data = await response.json();

    if (!response.ok) {
      switch (data.error) {
        case 'Card expired':
          showError('Your card has expired. Please use a different card.');
          break;
        case 'Invalid card number':
          showError('Please check your card number.');
          break;
        case 'Orders can only be paid when confirmed':
          showError('Please confirm your order before payment.');
          break;
        default:
          showError(data.error);
      }
      return null;
    }

    return data; // { status: 'Paid', key: '...' }
  } catch (error) {
    showError('Payment failed. Please try again.');
    return null;
  }
}
```

---

## Security Considerations

### Input Validation

Always validate user input before sending to the API:

``` javascript
function validateReview(rating, comment) {
  const errors = [];

  if (!Number.isInteger(rating) || rating < 1 || rating > 5) {
    errors.push('Rating must be between 1 and 5');
  }

  if (!comment || comment.trim().length === 0) {
    errors.push('Comment is required');
  }

  if (comment && comment.length > 1000) {
    errors.push('Comment must be less than 1000 characters');
  }

  return errors;
}
```

### Sanitize Display Data

When displaying user-generated content (reviews), sanitize HTML:

``` javascript
function sanitizeHTML(str) {
  const div = document.createElement('div');
  div.textContent = str;
  return div.innerHTML;
}

function displayReview(review) {
  return `
    <div class="review">
      <p class="rating">${'★'.repeat(review.rating)}${'☆'.repeat(5 - review.rating)}</p>
      <p class="comment">${sanitizeHTML(review.comment)}</p>
      <p class="author">By ${sanitizeHTML(review.author.username)}</p>
    </div>
  `;
}
```

### HTTPS in Production

Always use HTTPS in production environments:

``` javascript
const API_BASE = process.env.NODE_ENV === 'production'
  ? 'https://api.gameside.example.com'
  : 'http://localhost:8000';
```

!!! warning "Development Only"
    The development server (`python manage.py runserver`) is not secure for production. Use a proper WSGI server (Gunicorn, uWSGI) with HTTPS termination (nginx, Cloudflare).

### Rate Limiting

Implement client-side rate limiting to avoid overloading the server:

``` javascript
class RateLimiter {
  constructor(maxRequests = 10, windowMs = 1000) {
    this.maxRequests = maxRequests;
    this.windowMs = windowMs;
    this.requests = [];
  }

  async throttle() {
    const now = Date.now();
    this.requests = this.requests.filter(t => now - t < this.windowMs);

    if (this.requests.length >= this.maxRequests) {
      const waitTime = this.windowMs - (now - this.requests[0]);
      await new Promise(r => setTimeout(r, waitTime));
    }

    this.requests.push(Date.now());
  }
}

const limiter = new RateLimiter();

async function apiRequest(url, options) {
  await limiter.throttle();
  return fetch(url, options);
}
```

---

## Error Handling

### Centralized Error Handler

Create a centralized error handler for consistent error management:

``` javascript
class APIError extends Error {
  constructor(message, status, endpoint) {
    super(message);
    this.status = status;
    this.endpoint = endpoint;
  }
}

async function handleAPIResponse(response, endpoint) {
  const data = await response.json();

  if (!response.ok) {
    throw new APIError(
      data.error || 'Unknown error',
      response.status,
      endpoint
    );
  }

  return data;
}

// Usage
try {
  const games = await fetch('/api/games/')
    .then(r => handleAPIResponse(r, '/api/games/'));
} catch (error) {
  if (error instanceof APIError) {
    console.error(`API Error at ${error.endpoint}: ${error.message}`);
  }
}
```

### User-Friendly Error Messages

Map API errors to user-friendly messages:

``` javascript
const ERROR_MESSAGES = {
  'Invalid credentials': 'Incorrect username or password. Please try again.',
  'Game not found': 'This game is no longer available.',
  'Game out of stock': 'Sorry, this game is currently out of stock.',
  'Invalid authentication token': 'Your session has expired. Please log in again.',
  'Unregistered authentication token': 'Your session has expired. Please log in again.',
  'User is not the owner of requested order': 'You do not have access to this order.',
};

function getUserFriendlyError(apiError) {
  return ERROR_MESSAGES[apiError] || 'Something went wrong. Please try again.';
}
```

---

## Performance Tips

### Minimize API Calls

Batch related data requests where possible:

``` javascript
// Instead of multiple calls
const game = await fetch(`/api/games/${slug}/`);
const reviews = await fetch(`/api/games/${slug}/reviews/`);

// Consider fetching in parallel
const [game, reviews] = await Promise.all([
  fetch(`/api/games/${slug}/`).then(r => r.json()),
  fetch(`/api/games/${slug}/reviews/`).then(r => r.json()),
]);
```

### Lazy Load Images

Game covers and platform logos can be lazy-loaded:

``` html
<img
  src="placeholder.png"
  data-src="{{ game.cover }}"
  loading="lazy"
  alt="{{ game.title }}"
/>
```

### Debounce Search Input

If implementing search, debounce user input:

``` javascript
function debounce(func, wait) {
  let timeout;
  return function(...args) {
    clearTimeout(timeout);
    timeout = setTimeout(() => func.apply(this, args), wait);
  };
}

const searchGames = debounce(async (query) => {
  const response = await fetch(`/api/games/?search=${encodeURIComponent(query)}`);
  return response.json();
}, 300);
```

---

## Related Pages

- [Authentication](authentication.md) - Token management
- [Error Handling](errors.md) - Understanding error responses
- [API Reference](api/games.md) - Endpoint documentation
