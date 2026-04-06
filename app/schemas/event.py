from typing import Any, Optional

from pydantic import BaseModel


class PlantEventResponse(BaseModel):
    event_id: str
    plant_id: str
    user_id: str
    event_type: str
    event_status: str
    description: Optional[str] = None
    media_url: Optional[str] = None
    points_awarded: int = 0
    metadata: Optional[Any] = None
