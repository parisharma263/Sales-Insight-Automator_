from fastapi import APIRouter
from app.api.endpoints import health, sales_upload

api_router = APIRouter()

api_router.include_router(health.router)
api_router.include_router(sales_upload.router)
