from fastapi import APIRouter
from app.api.endpoints import generate, history, trends

api_router = APIRouter()

api_router.include_router(generate.router, prefix="/generate", tags=["generate"])
# api_router.include_router(history.router, prefix="/history", tags=["history"])
# api_router.include_router(trends.router, prefix="/trends", tags=["trends"])
