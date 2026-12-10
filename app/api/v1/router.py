from fastapi import APIRouter

from app.api.v1.modules.user.routers import router as user_router
from app.api.v1.modules.auth.router import router as auth_router

v1_router = APIRouter()


v1_router.include_router(auth_router)
v1_router.include_router(user_router)
