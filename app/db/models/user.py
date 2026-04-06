from datetime import datetime
from typing import Optional

from app.core.enums import UserRole
from app.db.base import DomainModel


class UserRecord(DomainModel):
    user_id: str
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    location: Optional[str] = None
    role: UserRole = UserRole.ECO_WARRIOR
    status: Optional[str] = None
    total_points: int = 0
    total_coins: int = 0
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
