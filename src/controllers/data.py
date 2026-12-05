import random
import re
import string
import logging

import aiofiles
from fastapi import UploadFile

from src.controllers.project import ProjectController
from src.helpers.config import Settings, get_settings
from src.models.response_signal import ResponseSignal


logger = logging.getLogger("uvicorn.error")


class DataController:

    def __init__(self):
        self.settings: Settings = get_settings()
        self.project_controller = ProjectController()

    def validate_file(self, file: UploadFile) -> bool:

        if file.content_type not in self.settings.file_allowed_types:
            return False

        if file.size > self.settings.file_max_size * self.settings.file_size_scale:
            return False

        return True

    def generate_random_string(self, length: int = 12) -> str:

        characters = string.ascii_lowercase + string.digits

        return ''.join(random.choices(characters, k=length))

    def get_clean_file_name(self, original_file_name: str) -> str:

        clean_name = re.sub(r'[^a-zA-Z0-9_.]', '_', original_file_name)

        return clean_name

    def get_unique_file_name(self, original_file_name: str, project_id: str) -> str:

        project_path = self.project_controller.get_project_path(project_id)

        clean_name = self.get_clean_file_name(original_file_name)

        while True:

            random_name = self.generate_random_string()

            unique_name = f"{random_name}_{clean_name}"

            file_path = project_path / unique_name

            if not file_path.exists():
                return unique_name

    async def upload_file(self, file: UploadFile, project_id: str):

        if not self.validate_file(file):
            return ResponseSignal.FILE_TYPE_NOT_SUPPORTED

        try:

            project_path = self.project_controller.get_project_path(project_id)

            unique_file_name = self.get_unique_file_name(
                file.filename,
                project_id
            )

            file_path = project_path / unique_file_name

            async with aiofiles.open(file_path, "wb") as f:

                while chunk := await file.read(self.settings.file_default_chunk_size):

                    await f.write(chunk)

            return ResponseSignal.FILE_UPLOAD_SUCCESS

        except Exception as e:

            logger.error(f"Error while uploading file: {str(e)}")

            return ResponseSignal.FILE_UPLOAD_FAILED