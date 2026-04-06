from typing import Any, Optional

from app.db.session import get_db


class UserRepository:
    def __init__(self, database=None):
        self.db = database or get_db()

    def get_user(self, user_id: str) -> Optional[dict[str, Any]]:
        return self.db.get_user(user_id)

    def create_user(self, **kwargs) -> dict[str, Any]:
        return self.db.create_user(**kwargs)

    def get_points_history(self, user_id: str, limit: int = 50) -> list[dict[str, Any]]:
        return self.db.get_user_points_history(user_id, limit=limit)
