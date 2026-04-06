from typing import Any

from app.db.session import get_db


class EventRepository:
    def __init__(self, database=None):
        self.db = database or get_db()

    def list_plant_events(self, plant_id: str, limit: int = 50) -> list[dict[str, Any]]:
        return self.db.get_plant_events(plant_id, limit=limit)

    def record_event(self, **kwargs) -> dict[str, Any]:
        return self.db.record_plant_event(**kwargs)
