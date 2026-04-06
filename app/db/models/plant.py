from datetime import datetime
from typing import Optional

from app.core.enums import PlantStatus
from app.db.base import DomainModel


class PlantRecord(DomainModel):
    plant_id: str
    user_id: str
    plant_type: str
    plant_species: Optional[str] = None
    nickname: Optional[str] = None
    location: Optional[str] = None
    gps_latitude: Optional[str] = None
    gps_longitude: Optional[str] = None
    planting_date: Optional[datetime] = None
    registered_at: Optional[datetime] = None
    planted_at: Optional[datetime] = None
    status: PlantStatus = PlantStatus.PENDING_PLANTING_VERIFICATION
    fingerprint_data: Optional[str] = None
    last_watered_at: Optional[datetime] = None
    last_scanned_at: Optional[datetime] = None
    health_score: int = 100
    total_points_earned: int = 0
    visible_plant_confirmed: bool = False
    mint_eligible: bool = False
    current_health_status: str = "unknown"
    updated_at: Optional[datetime] = None
