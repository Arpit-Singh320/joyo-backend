from pathlib import Path

from app.core.config import get_settings


class StorageClientAdapter:
    def __init__(self):
        self.settings = get_settings()

    def upload_dir(self) -> Path:
        return self.settings.upload_dir

    def build_public_url(self, filename: str) -> str:
        return f"/uploads/{filename}"
