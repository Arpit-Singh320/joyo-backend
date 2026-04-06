from typing import Any

from app.db.session import get_db


class PointsRepository:
    def __init__(self, database=None):
        self.db = database or get_db()

    def add_points(self, **kwargs) -> dict[str, Any]:
        return self.db.add_points(**kwargs)
