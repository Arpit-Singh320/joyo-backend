from typing import Optional

from pydantic import BaseModel


class FraudCheckResponse(BaseModel):
    valid: bool
    confidence: int | float
    recommendation: str
    reasoning: str
    risk_level: str
    timestamp: str


class VerificationReportResponse(BaseModel):
    success: bool
    plant_id: str
    overall_status: str
    timestamp: str


class CompleteVerificationResponse(BaseModel):
    success: bool
    overall_status: str
    timestamp: str
    failure_stage: Optional[str] = None
