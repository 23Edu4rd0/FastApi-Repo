from fastapi import Request
from fastapi.responses import JSONResponse
from slowapi import Limiter
from slowapi.util import get_remote_address


def get_rate_limit_key(request: Request) -> str:
    # Authenticated requests are limited per API key, the rest per IP
    client = getattr(request.state, 'client', None)
    return client or get_remote_address(request)


async def rate_limit_handler(request: Request, exc: Exception) -> JSONResponse:
    response = JSONResponse(
        status_code=429,
        content={'detail': 'Too Many Requests. Try again later.'},
    )
    # Adds Retry-After and X-RateLimit-* headers with the real values
    response = request.app.state.limiter._inject_headers(
        response, request.state.view_rate_limit
    )

    return response


limiter = Limiter(key_func=get_rate_limit_key)
