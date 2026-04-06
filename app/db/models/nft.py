from datetime import datetime
from typing import Any, Optional

from app.db.base import DomainModel


class NFTRecord(DomainModel):
    nft_id: str
    plant_id: str
    user_id: str
    transaction_id: Optional[str] = None
    asset_id: Optional[int] = None
    explorer_url: Optional[str] = None
    carbon_offset_kg: Optional[float] = None
    properties: Optional[Any] = None
    created_at: Optional[datetime] = None
