from typing import Any

from app.db.session import get_db


class NFTRepository:
    def __init__(self, database=None):
        self.db = database or get_db()

    def get_plant_nft(self, plant_id: str) -> dict[str, Any] | None:
        return self.db.get_latest_nft_by_plant(plant_id)

    def get_user_nfts(self, user_id: str, limit: int = 100) -> list[dict[str, Any]]:
        return self.db.get_user_nfts(user_id, limit=limit)

    def get_nft_by_id(self, nft_id: str) -> dict[str, Any] | None:
        return self.db.get_nft_by_id(nft_id)

    def save_nft_mint(self, **kwargs) -> dict[str, Any]:
        return self.db.save_nft_mint(**kwargs)
