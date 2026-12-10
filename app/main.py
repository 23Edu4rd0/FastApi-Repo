from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from slowapi.errors import RateLimitExceeded

from app.core.settings import get_settings
from app.core.exceptions import (
    AppException,
    app_exception_handler,
)
from app.core.logger import setup_logger
from app.core.limiter import limiter, rate_limit_handler

from app.api.v1.router import v1_router

setup_logger()

settings = get_settings()

app = FastAPI()

app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, rate_limit_handler)
app.add_exception_handler(AppException, app_exception_handler)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=['GET', 'POST', 'PUT', 'PATCH', 'DELETE'],
    allow_headers=['*'],
)

app.include_router(v1_router, prefix='/api/v1')
