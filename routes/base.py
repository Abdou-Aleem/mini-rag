from fastapi import APIRouter

base_router = APIRouter(
    prefix="/api/v1",
    tags=["API V1"]
)

@base_router.get("/")
def welcome_endpoint():
    return {"message": "Hello wWorld"}