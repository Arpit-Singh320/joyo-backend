import os
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path


@dataclass(frozen=True)
class Settings:
    app_name: str
    app_description: str
    app_version: str
    upload_dir: Path
    cors_origins: list[str]
    host: str
    port: int


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    upload_dir = Path(os.getenv("UPLOAD_DIR", "/tmp/joyo_uploads"))
    upload_dir.mkdir(exist_ok=True, parents=True)

    cors_origins_raw = os.getenv("CORS_ORIGINS", "*")
    cors_origins = [origin.strip() for origin in cors_origins_raw.split(",") if origin.strip()]

    return Settings(
        app_name="Joyo Environment Mini App",
        app_description="Plant care tracking with AI verification and blockchain rewards",
        app_version="1.0.0",
        upload_dir=upload_dir,
        cors_origins=cors_origins or ["*"],
        host=os.getenv("HOST", "0.0.0.0"),
        port=int(os.getenv("PORT", "8001")),
    )
