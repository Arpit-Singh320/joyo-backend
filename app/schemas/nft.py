from typing import Optional

from pydantic import BaseModel


class NFTMintResponse(BaseModel):
    success: bool
    nft_id: str
    transaction_id: str
    asset_id: int
    explorer_url: Optional[str] = None
    message: str
    timestamp: str
