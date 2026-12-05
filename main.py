from fastapi import FastAPI

from src.routes.base import base_router
from src.routes.data import data_router
from src.helpers.config import get_settings


settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version
)

app.include_router(base_router)
app.include_router(data_router)
