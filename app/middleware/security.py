from fastapi import Security, HTTPException, status, Request
from fastapi.security import APIKeyHeader
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

# Initialize Rate Limiter
limiter = Limiter(key_func=get_remote_address)

# API Key Security
API_KEY_NAME = "X-API-Key"
api_key_header = APIKeyHeader(name=API_KEY_NAME, auto_error=False)

# In a real app, this should be in Env/DB. 
# For this task, we can use a hardcoded set or env var.
# We will accept any non-empty key for demonstration if not strictly set, 
# or check against a specific value.
LOCAL_DEV_API_KEY = "secret-token-123"

async def get_api_key(
    api_key_header: str = Security(api_key_header),
):
    if api_key_header == LOCAL_DEV_API_KEY:
        return api_key_header
    raise HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail="Could not validate credentials",
    )
