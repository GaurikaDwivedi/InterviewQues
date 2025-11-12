from collections import deque
import time

class RateLimiter:
    # Rate limits per subscription tier (requests per minute)
    TIER_LIMITS = {
        "free": 3,
        "basic": 50,
        "premium": 200
    }

    def __init__(self):
        # clients[clientId] = {"tier": str, "requests": deque()}
        self.clients = {}

    def registerClient(self, clientId: str, tier: str):
        """Register a client with a subscription tier."""
        if tier not in self.TIER_LIMITS:
            raise ValueError("Invalid tier. Choose from: free, basic, premium")

        self.clients[clientId] = {
            "tier": tier,
            "requests": deque()
        }
        # print(self.clients)

    def allowRequest(self, clientId: str, timestamp: int) -> bool:
        """Check if the client can make a request at the given timestamp."""
        if clientId not in self.clients:
            raise ValueError("Client not registered")

        client = self.clients[clientId]
        window = 60  # sliding window (in seconds)
        limit = self.TIER_LIMITS[client["tier"]]
        requests = client["requests"]

        # Remove timestamps older than 60 seconds
        while requests and requests[0] <= timestamp - window:
            requests.popleft()

        if len(requests) < limit:
            requests.append(timestamp)
            return True
        else:
            return False

    def upgradeClient(self, clientId: str, newTier: str):
        """Upgrade or downgrade a client's tier (takes effect immediately)."""
        if clientId not in self.clients:
            raise ValueError("Client not registered")
        if newTier not in self.TIER_LIMITS:
            raise ValueError("Invalid tier")

        self.clients[clientId]["tier"] = newTier

    def getClientStats(self, clientId: str) -> int:
        """Return the number of requests in the current 60-second window."""
        if clientId not in self.clients:
            raise ValueError("Client not registered")

        current_time = int(time.time())
        window = 60
        requests = self.clients[clientId]["requests"]
        
        # Clean old requests before returning stats
        while requests and requests[0] <= current_time - window:
            requests.popleft()

        return len(requests)
    
limiter = RateLimiter()

# Register clients
limiter.registerClient("client1", "free")
limiter.registerClient("client2", "premium")

# Client1 (free tier - 10 req/min)
now = int(time.time())
print(limiter.allowRequest("client1", now)) #→ true  # 1st request
now = int(time.time())
print(limiter.allowRequest("client1", now)) #→ true  # 2nd request
now = int(time.time())
print(limiter.allowRequest("client1", now)) #→ true  # 3rd request
now = int(time.time())
print(limiter.allowRequest("client1", now)) #→ false # 4th request - BLOCKED

print(limiter.getClientStats("client1")) #→ 10

# After 60 seconds, old requests expire
now = int(time.time())
print(limiter.allowRequest("client1", now)) #→ true  # Allowed (first request dropped)

# Upgrade client
print(limiter.upgradeClient("client1", "basic"))
now = int(time.time())
print(limiter.allowRequest("client1", now)) #→ true  # Now has 50 req/min limit