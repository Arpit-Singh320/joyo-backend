from typing import Any

from app.db.session import get_db


class VerificationRepository:
    def __init__(self, database=None):
        self.db = database or get_db()

    def get_streak_info(self, plant_id: str) -> dict[str, Any] | None:
        return self.db.get_streak_info(plant_id)

    def count_health_scans_last_days(self, plant_id: str, days: int = 7) -> int:
        return self.db.count_health_scans_last_days(plant_id, days=days)
