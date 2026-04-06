from datetime import datetime
from typing import Any, Optional

from app.db.session import get_db


class PlantRepository:
    def __init__(self, database=None):
        self.db = database or get_db()

    def get_plant(self, plant_id: str) -> Optional[dict[str, Any]]:
        return self.db.get_plant(plant_id)

    def list_user_plants(self, user_id: str) -> list[dict[str, Any]]:
        return self.db.get_user_plants(user_id)

    def get_activities(self, plant_id: str, limit: int = 50) -> list[dict[str, Any]]:
        return self.db.get_plant_activities(plant_id, limit=limit)

    def register_plant(self, **kwargs) -> dict[str, Any]:
        return self.db.register_plant(**kwargs)

    def update_fingerprint(self, plant_id: str, fingerprint_data: dict[str, Any]) -> dict[str, Any]:
        return self.db.update_plant_fingerprint(plant_id, fingerprint_data)

    def set_plant_status(
        self,
        plant_id: str,
        status: str,
        visible_plant_confirmed: Optional[bool] = None,
        mint_eligible: Optional[bool] = None,
        planted_at: Optional[datetime] = None,
        current_health_status: Optional[str] = None,
    ) -> dict[str, Any]:
        return self.db.update_plant_status(
            plant_id=plant_id,
            status=status,
            visible_plant_confirmed=visible_plant_confirmed,
            mint_eligible=mint_eligible,
            planted_at=planted_at,
            current_health_status=current_health_status,
        )
