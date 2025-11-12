# Rate Limiter with Subscription Tiers

## Problem Statement

Implement a rate limiter that supports different subscription tiers.

### Subscription Tiers

* **Free**: 10 requests per minute
* **Basic**: 50 requests per minute
* **Premium**: 200 requests per minute

## Requirements

Implement a `RateLimiter` class with these methods:

### 1. `registerClient(clientId, tier)`
* Register a new client with their subscription tier
* `tier` is one of: `"free"`, `"basic"`, `"premium"`

### 2. `allowRequest(clientId, timestamp)`
* Returns `true` if the request should be allowed, `false` if rate limit exceeded
* `timestamp` is in seconds (Unix epoch time)
* Uses a sliding window of 60 seconds

### 3. `upgradeClient(clientId, newTier)`
* Upgrade (or downgrade) a client's subscription tier
* Should take effect immediately

### 4. `getClientStats(clientId)`
* Returns the number of requests made by this client in the current window

## Example Usage

```python
limiter = RateLimiter()

# Register clients
limiter.registerClient("client1", "free")
limiter.registerClient("client2", "premium")

# Client1 (free tier - 10 req/min)
limiter.allowRequest("client1", 1000) → true  # 1st request
limiter.allowRequest("client1", 1001) → true  # 2nd request
... (8 more requests)
limiter.allowRequest("client1", 1010) → true  # 10th request
limiter.allowRequest("client1", 1011) → false # 11th request - BLOCKED

limiter.getClientStats("client1") → 10

# After 60 seconds, old requests expire
limiter.allowRequest("client1", 1061) → true  # Allowed (first request dropped)

# Upgrade client
limiter.upgradeClient("client1", "basic")
limiter.allowRequest("client1", 1062) → true  # Now has 50 req/min limit
```
