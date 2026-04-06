from pydantic import BaseModel


class StatsResponse(BaseModel):
    success: bool
    timestamp: str
