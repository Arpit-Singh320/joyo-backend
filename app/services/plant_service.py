from fastapi import HTTPException

from api_joyo_core import _build_lifecycle_summary, _register_plant_flow
from app.repositories.event_repo import EventRepository
from app.repositories.plant_repo import PlantRepository
from app.repositories.user_repo import UserRepository
from app.schemas.plant import PlantRegistrationCreate


class PlantService:
    def __init__(self, plant_repo: PlantRepository, user_repo: UserRepository, event_repo: EventRepository):
        self.plant_repo = plant_repo
        self.user_repo = user_repo
        self.event_repo = event_repo

    def create_plant(self, payload: PlantRegistrationCreate) -> dict:
        return _register_plant_flow(
            user_id=payload.user_id,
            plant_type=payload.plant_type,
            location=payload.location,
            gps_latitude=payload.gps_latitude,
            gps_longitude=payload.gps_longitude,
            name=payload.name,
            email=payload.email,
            nickname=payload.nickname,
            role=payload.role.value,
            award_registration_points=0,
            source="canonical_json_register",
        )

    def register_legacy(
        self,
        user_id: str,
        plant_type: str,
        location: str,
        gps_latitude: float,
        gps_longitude: float,
        name: str | None = None,
        email: str | None = None,
        nickname: str | None = None,
        role: str = "eco_warrior",
    ) -> dict:
        result = _register_plant_flow(
            user_id=user_id,
            plant_type=plant_type,
            location=location,
            gps_latitude=gps_latitude,
            gps_longitude=gps_longitude,
            name=name,
            email=email,
            nickname=nickname,
            role=role,
            award_registration_points=30,
            source="legacy_form_register",
        )
        return {
            **result,
            "message": "Plant registered! You earned 30 points.",
            "next_step": "Capture live planting photo or video to verify the visible plant",
        }

    def get_plant_details(self, plant_id: str) -> dict:
        plant = self.plant_repo.get_plant(plant_id)
        if not plant:
            raise HTTPException(status_code=404, detail="Plant not found")
        activities = self.plant_repo.get_activities(plant_id, limit=50)
        events = self.event_repo.list_plant_events(plant_id, limit=50)
        return {
            "success": True,
            "plant": plant,
            "activities": activities,
            "lifecycle": _build_lifecycle_summary(plant, events),
        }

    def get_lifecycle(self, plant_id: str) -> dict:
        plant = self.plant_repo.get_plant(plant_id)
        if not plant:
            raise HTTPException(status_code=404, detail="Plant not found")
        events = self.event_repo.list_plant_events(plant_id, limit=100)
        return {
            "success": True,
            "plant_id": plant_id,
            "lifecycle": _build_lifecycle_summary(plant, events),
            "recent_events": events[:10],
        }

    def get_events(self, plant_id: str, limit: int = 50) -> dict:
        plant = self.plant_repo.get_plant(plant_id)
        if not plant:
            raise HTTPException(status_code=404, detail="Plant not found")
        events = self.event_repo.list_plant_events(plant_id, limit=limit)
        return {
            "success": True,
            "plant_id": plant_id,
            "total_events": len(events),
            "events": events,
        }

    def get_user_plants(self, user_id: str) -> dict:
        user = self.user_repo.get_user(user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        plants = self.plant_repo.list_user_plants(user_id)
        return {
            "success": True,
            "user_id": user_id,
            "total_plants": len(plants),
            "plants": plants,
        }
