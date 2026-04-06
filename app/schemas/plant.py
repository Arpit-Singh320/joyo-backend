from typing import Optional

from pydantic import BaseModel, Field

from app.core.enums import UserRole


class PlantRegistrationCreate(BaseModel):
    user_id: str = Field(..., min_length=1)
    plant_type: str = Field(..., min_length=1)
    location: str = Field(..., min_length=1)
    gps_latitude: float
    gps_longitude: float
    nickname: Optional[str] = None
    name: Optional[str] = None
    email: Optional[str] = None
    role: UserRole = UserRole.ECO_WARRIOR


class PlantRegistrationResponse(BaseModel):
    success: bool
    plant_id: str
    user_id: str
    event_id: str
    transaction_id: Optional[str] = None
    points_earned: int
    total_points: int
    plant_status: str
    lifecycle: dict
    next_step: str
    message: str
    timestamp: str
