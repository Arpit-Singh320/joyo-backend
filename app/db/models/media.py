from datetime import datetime
from typing import Optional

from app.db.base import DomainModel


class MediaRecord(DomainModel):
    media_type: str
    plant_id: Optional[str] = None
    user_id: Optional[str] = None
    url: str
    created_at: Optional[datetime] = None
