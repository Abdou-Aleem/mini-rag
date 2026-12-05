from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str
    app_version: str

    file_allowed_types: list[str]
    file_max_size: int
    file_size_scale: int
    file_default_chunk_size: int

    class Config:
        env_file = ".env"


def get_settings():
    return Settings()
