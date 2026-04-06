from typing import Optional

from pydantic import BaseModel


class BiometricWriteResponse(BaseModel):
    success: bool
    signature_id: Optional[str] = None
    stored: Optional[bool] = None
    verified: bool
    points_earned: Optional[int] = None
    message: Optional[str] = None
    note: Optional[str] = None
    timestamp: str


class BiometricReadResponse(BaseModel):
    success: bool
    user_id: str
    biometric: Optional[dict] = None
    timestamp: str
