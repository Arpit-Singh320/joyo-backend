from datetime import datetime
from typing import Any, Optional

from app.db.base import DomainModel


class AuditRecord(DomainModel):
    entity_type: str
    entity_id: str
    action: str
    actor_id: Optional[str] = None
    payload: Optional[Any] = None
    created_at: Optional[datetime] = None
