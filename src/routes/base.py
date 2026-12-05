from fastapi import APIRouter, Depends
from src.helpers.config import Settings, get_settings

base_router = APIRouter(
    prefix="/api/v1",
    tags=["API V1"]
)


@base_router.get("/")
def welcome_endpoint(
    settings: Settings = Depends(get_settings)
):
    return {
        "message": "Hello World",
        "app_name": settings.app_name,
        "app_version": settings.app_version
    }