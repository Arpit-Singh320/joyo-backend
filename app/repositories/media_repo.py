from pathlib import Path

from app.core.config import get_settings


class MediaRepository:
    def __init__(self):
        self.settings = get_settings()

    def build_upload_path(self, filename: str) -> Path:
        return self.settings.upload_dir / filename

    def public_url(self, filename: str) -> str:
        return f"/uploads/{filename}"
