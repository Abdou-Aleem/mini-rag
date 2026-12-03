import os

from dotenv import load_dotenv
from fastapi import FastAPI

from routes.base import base_router

load_dotenv()

app = FastAPI(
    title=os.getenv("APP_NAME"),
    version=os.getenv("APP_VERSION")
)

app.include_router(base_router)