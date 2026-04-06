from typing import Optional

from pydantic import BaseModel


class MediaUploadResponse(BaseModel):
    success: bool
    image_url: Optional[str] = None
    video_url: Optional[str] = None
    message: Optional[str] = None
    timestamp: str
