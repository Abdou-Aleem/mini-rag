from pathlib import Path

from src.controllers.base import BaseController


class ProjectController(BaseController):

    def __init__(self):
        super().__init__()

    def get_project_path(self, project_id: str) -> Path:

        project_path = self.files_dir / project_id

        project_path.mkdir(parents=True, exist_ok=True)

        return project_path
