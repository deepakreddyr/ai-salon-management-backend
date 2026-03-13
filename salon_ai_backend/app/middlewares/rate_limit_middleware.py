from app.extensions import limiter

# Configuration for rate limits is usually done in the app factory or per route.
# This file can contain custom rate limit decorators if needed.

# Public endpoints: 60/min
# Authenticated endpoints: 120/min
# Sensitive endpoints: 20/min

public_limit = "60 per minute"
authenticated_limit = "120 per minute"
sensitive_limit = "20 per minute"
