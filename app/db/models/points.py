from datetime import datetime
from typing import Optional

from app.db.base import DomainModel


class PointsRecord(DomainModel):
    transaction_id: str
    user_id: str
    plant_id: Optional[str] = None
    activity_id: Optional[str] = None
    transaction_type: str
    points: int
    description: Optional[str] = None
    created_at: Optional[datetime] = None
