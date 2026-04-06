from datetime import datetime
from typing import Any, Optional

from app.core.enums import EventStatus
from app.db.base import DomainModel


class PlantEventRecord(DomainModel):
    event_id: str
    plant_id: str
    user_id: str
    event_type: str
    event_status: EventStatus = EventStatus.SUBMITTED
    description: Optional[str] = None
    media_url: Optional[str] = None
    points_awarded: int = 0
    metadata: Optional[Any] = None
    created_at: Optional[datetime] = None
    processed_at: Optional[datetime] = None
