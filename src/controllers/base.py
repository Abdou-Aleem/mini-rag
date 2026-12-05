from pathlib import Path


class BaseController:

    def __init__(self):
        self.base_dir = Path(__file__).resolve().parent.parent.parent
        self.files_dir = self.base_dir / "assets" / "files"
