from fastapi import APIRouter, UploadFile, File

from src.controllers.data import DataController


data_router = APIRouter(
    prefix="/api/v1/data",
    tags=["Data"]
)

data_controller = DataController()


@data_router.post("/upload/{project_id}")
async def upload_file(
    project_id: str,
    file: UploadFile = File(...)
):

    result = await data_controller.upload_file(file, project_id)

    return {
        "signal": result.name,
        "message": result.value
    }
