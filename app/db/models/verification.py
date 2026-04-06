from datetime import datetime
from typing import Any, Optional

from app.db.base import DomainModel


class VerificationRecord(DomainModel):
    plant_id: Optional[str] = None
    verification_type: str
    status: str
    confidence: Optional[float] = None
    details: Optional[Any] = None
    created_at: Optional[datetime] = None
