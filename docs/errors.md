---
title: Error Handling
description: Understanding error responses in the GameSide API
---

# Error Handling

The GameSide API uses standard HTTP status codes and consistent error response formats to communicate problems.

## Error Response Format

All error responses follow this structure:

``` json
{
  "error": "Description of what went wrong"
}
```

The `error` field contains a human-readable message describing the problem.

---

## HTTP Status Codes

### Success Codes

| Code | Name | Description |
|------|------|-------------|
| 200 | OK | Request succeeded |
| 201 | Created | Resource was created |

### Client Error Codes

| Code | Name | Description |
|------|------|-------------|
| 400 | Bad Request | Invalid input, malformed JSON, or validation error |
| 401 | Unauthorized | Invalid credentials or unregistered token |
| 403 | Forbidden | User lacks permission for the resource |
| 404 | Not Found | Resource does not exist |
| 405 | Method Not Allowed | HTTP method not supported for endpoint |

---

## Error Categories

### Authentication Errors

Errors related to user authentication and token validation.

| Error | Status | Cause | Solution |
|-------|--------|-------|----------|
| `Invalid credentials` | 401 | Wrong username or password | Verify login credentials |
| `Invalid authentication token` | 400 | Token format is not valid UUID | Check token format |
| `Unregistered authentication token` | 401 | Token not found in database | Re-authenticate to get new token |
| `Token not found` | 404 | User has no associated token | Contact administrator |

=== "Invalid Credentials"

    ``` json
    {
      "error": "Invalid credentials"
    }
    ```

    **Cause:** Username or password is incorrect.

    **Solution:** Verify the credentials and try again.

=== "Invalid Token"

    ``` json
    {
      "error": "Invalid authentication token"
    }
    ```

    **Cause:** The Authorization header is missing, malformed, or contains an invalid UUID.

    **Solution:** Ensure the header format is `Authorization: Bearer <valid-uuid>`.

=== "Unregistered Token"

    ``` json
    {
      "error": "Unregistered authentication token"
    }
    ```

    **Cause:** The token is a valid UUID but doesn't exist in the database.

    **Solution:** Authenticate again to get a new valid token.

---

### Request Validation Errors

Errors related to request body parsing and field validation.

| Error | Status | Cause | Solution |
|-------|--------|-------|----------|
| `Invalid JSON body` | 400 | Request body is not valid JSON | Fix JSON syntax |
| `Missing required fields` | 400 | Required field(s) not provided | Include all required fields |
| `Rating is out of range` | 400 | Rating not between 1 and 5 | Use rating 1-5 |
| `Invalid status` | 400 | Status code not 2 or -1 | Use valid status code |

=== "Invalid JSON"

    ``` json
    {
      "error": "Invalid JSON body"
    }
    ```

    **Cause:** The request body cannot be parsed as JSON.

    **Solution:** Validate your JSON syntax. Common issues:
    - Missing quotes around strings
    - Trailing commas
    - Single quotes instead of double quotes

=== "Missing Fields"

    ``` json
    {
      "error": "Missing required fields"
    }
    ```

    **Cause:** One or more required fields are missing from the request body.

    **Solution:** Check the endpoint documentation for required fields.

=== "Rating Out of Range"

    ``` json
    {
      "error": "Rating is out of range"
    }
    ```

    **Cause:** Review rating must be between 1 and 5 inclusive.

    **Solution:** Use an integer value from 1 to 5.

---

### Resource Errors

Errors related to finding or accessing resources.

| Error | Status | Cause | Solution |
|-------|--------|-------|----------|
| `Game not found` | 404 | Game with slug doesn't exist | Verify game slug |
| `Category not found` | 404 | Category with slug doesn't exist | Verify category slug |
| `Platform not found` | 404 | Platform with slug doesn't exist | Verify platform slug |
| `Review not found` | 404 | Review with ID doesn't exist | Verify review ID |
| `order not found` | 404 | Order with ID doesn't exist | Verify order ID |

``` json
{
  "error": "Game not found"
}
```

**Cause:** The specified resource identifier (slug or ID) doesn't match any existing resource.

**Solution:**
1. Verify the identifier is correct
2. List available resources to find valid identifiers
3. Check for typos in slugs

---

### Authorization Errors

Errors related to resource ownership and permissions.

| Error | Status | Cause | Solution |
|-------|--------|-------|----------|
| `User is not the owner of requested order` | 403 | Trying to access another user's order | Only access your own orders |

``` json
{
  "error": "User is not the owner of requested order"
}
```

**Cause:** The authenticated user is trying to access an order that belongs to a different user.

**Solution:** Users can only access their own orders. Verify you're using the correct order ID.

---

### Business Logic Errors

Errors related to order processing and business rules.

| Error | Status | Cause | Solution |
|-------|--------|-------|----------|
| `Game out of stock` | 400 | Game stock is 0 | Choose a different game |
| `Orders can only be confirmed/cancelled when initiated` | 400 | Order not in INITIATED status | Can only change status from INITIATED |
| `Orders can only be paid when confirmed` | 400 | Order not in CONFIRMED status | Confirm order before payment |

=== "Out of Stock"

    ``` json
    {
      "error": "Game out of stock"
    }
    ```

    **Cause:** The game's stock count is 0.

    **Solution:** The game is currently unavailable. Check back later or choose a different game.

=== "Invalid Status Change"

    ``` json
    {
      "error": "Orders can only be confirmed/cancelled when initiated"
    }
    ```

    **Cause:** Attempting to change status of a non-INITIATED order.

    **Solution:** Status changes are only allowed from INITIATED state.

=== "Payment Not Allowed"

    ``` json
    {
      "error": "Orders can only be paid when confirmed"
    }
    ```

    **Cause:** Attempting to pay for an order that isn't confirmed.

    **Solution:** Confirm the order before processing payment.

---

### Payment Errors

Errors related to payment processing.

| Error | Status | Cause | Solution |
|-------|--------|-------|----------|
| `Invalid card number` | 400 | Card format incorrect | Use format XXXX-XXXX-XXXX-XXXX |
| `Invalid expiration date` | 400 | Date format incorrect | Use format MM/YYYY |
| `Invalid CVC` | 400 | CVC format incorrect | Use 3 digits |
| `Card expired` | 400 | Expiration date in past | Use valid card |

=== "Invalid Card Number"

    ``` json
    {
      "error": "Invalid card number"
    }
    ```

    **Expected format:** `XXXX-XXXX-XXXX-XXXX` (16 digits with dashes)

=== "Invalid Expiration"

    ``` json
    {
      "error": "Invalid expiration date"
    }
    ```

    **Expected format:** `MM/YYYY` (e.g., `12/2025`)

=== "Invalid CVC"

    ``` json
    {
      "error": "Invalid CVC"
    }
    ```

    **Expected format:** 3 digits (e.g., `123`)

=== "Card Expired"

    ``` json
    {
      "error": "Card expired"
    }
    ```

    **Cause:** The card's expiration date is in the past.

---

### Method Errors

| Error | Status | Cause | Solution |
|-------|--------|-------|----------|
| `Method not allowed` | 405 | Wrong HTTP method | Use correct HTTP method |

``` json
{
  "error": "Method not allowed"
}
```

**Cause:** The HTTP method used is not supported by the endpoint.

**Solution:** Check the endpoint documentation for allowed methods (GET, POST).

---

## Error Handling Best Practices

### Client-Side Error Handling

=== "JavaScript"

    ``` javascript
    async function apiRequest(url, options = {}) {
      try {
        const response = await fetch(url, options);
        const data = await response.json();

        if (!response.ok) {
          // Handle API error
          throw new Error(data.error || 'Unknown error');
        }

        return data;
      } catch (error) {
        if (error.message === 'Invalid authentication token' ||
            error.message === 'Unregistered authentication token') {
          // Redirect to login
          window.location.href = '/login';
        }
        throw error;
      }
    }
    ```

=== "Python"

    ``` python
    import requests

    def api_request(url, method='GET', **kwargs):
        response = requests.request(method, url, **kwargs)
        data = response.json()

        if not response.ok:
            error_msg = data.get('error', 'Unknown error')

            if response.status_code == 401:
                raise AuthenticationError(error_msg)
            elif response.status_code == 404:
                raise NotFoundError(error_msg)
            elif response.status_code == 400:
                raise ValidationError(error_msg)
            else:
                raise APIError(error_msg)

        return data
    ```

### Retry Logic

For transient errors, implement retry logic with exponential backoff:

``` javascript
async function apiRequestWithRetry(url, options, maxRetries = 3) {
  for (let attempt = 0; attempt < maxRetries; attempt++) {
    try {
      return await apiRequest(url, options);
    } catch (error) {
      // Don't retry client errors (4xx)
      if (error.status >= 400 && error.status < 500) {
        throw error;
      }

      // Wait before retrying (exponential backoff)
      const delay = Math.pow(2, attempt) * 1000;
      await new Promise(r => setTimeout(r, delay));
    }
  }
  throw new Error('Max retries exceeded');
}
```

---

## Related Pages

- [Authentication](authentication.md) - Token management
- [API Reference](api/games.md) - Endpoint documentation
- [Best Practices](best-practices.md) - Usage recommendations
