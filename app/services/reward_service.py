from fastapi import HTTPException

from app.repositories.points_repo import PointsRepository
from app.repositories.user_repo import UserRepository


class RewardService:
    def __init__(self, user_repo: UserRepository, points_repo: PointsRepository):
        self.user_repo = user_repo
        self.points_repo = points_repo

    def get_user_points(self, user_id: str) -> dict:
        user = self.user_repo.get_user(user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return {
            "success": True,
            "user_id": user_id,
            "total_points": user["total_points"],
            "total_coins": user["total_coins"],
        }

    def get_user_history(self, user_id: str, limit: int = 50) -> dict:
        user = self.user_repo.get_user(user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        points_history = self.user_repo.get_points_history(user_id, limit=limit)
        return {
            "success": True,
            "user_id": user_id,
            "total_points": user["total_points"],
            "points_history": points_history[:limit],
        }
