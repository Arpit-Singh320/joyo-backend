from pathlib import Path

from app.core.config import get_settings


class MediaService:
    def __init__(self):
        self.settings = get_settings()

    def upload_dir(self) -> Path:
        return self.settings.upload_dir
