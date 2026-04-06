from datetime import datetime
from typing import Annotated, Optional

from api_joyo_core import get_plant_catalog, get_user_history, get_user_points
from fastapi import APIRouter, Depends, Form

from app.api.deps import get_plant_service
from app.schemas.plant import PlantRegistrationCreate
from app.services.plant_service import PlantService


router = APIRouter(tags=["plants"])


@router.get("/plants/catalog")
async def plant_catalog():
    return await get_plant_catalog()


@router.post("/plants")
async def create_plant(
    payload: PlantRegistrationCreate,
    plant_service: Annotated[PlantService, Depends(get_plant_service)],
):
    result = plant_service.create_plant(payload)
    result["timestamp"] = datetime.now().isoformat()
    return result


@router.post("/plants/register")
async def register_plant(
    user_id: str = Form(...),
    plant_type: str = Form(...),
    location: str = Form(...),
    gps_latitude: float = Form(...),
    gps_longitude: float = Form(...),
    name: Optional[str] = Form(None),
    email: Optional[str] = Form(None),
    nickname: Optional[str] = Form(None),
    role: str = Form("eco_warrior"),
    *,
    plant_service: Annotated[PlantService, Depends(get_plant_service)],
):
    result = plant_service.register_legacy(
        user_id=user_id,
        plant_type=plant_type,
        location=location,
        gps_latitude=gps_latitude,
        gps_longitude=gps_longitude,
        name=name,
        email=email,
        nickname=nickname,
        role=role,
    )
    result["timestamp"] = datetime.now().isoformat()
    return result


@router.get("/plants/{plant_id}")
async def get_plant_details(
    plant_id: str,
    plant_service: Annotated[PlantService, Depends(get_plant_service)],
):
    result = plant_service.get_plant_details(plant_id)
    result["timestamp"] = datetime.now().isoformat()
    return result


@router.get("/plants/{plant_id}/lifecycle")
async def get_plant_lifecycle(
    plant_id: str,
    plant_service: Annotated[PlantService, Depends(get_plant_service)],
):
    result = plant_service.get_lifecycle(plant_id)
    result["timestamp"] = datetime.now().isoformat()
    return result


@router.get("/plants/{plant_id}/events")
async def get_plant_events(
    plant_id: str,
    limit: int = 50,
    *,
    plant_service: Annotated[PlantService, Depends(get_plant_service)],
):
    result = plant_service.get_events(plant_id, limit=limit)
    result["timestamp"] = datetime.now().isoformat()
    return result


@router.get("/plants/user/{user_id}")
async def get_user_plants(
    user_id: str,
    plant_service: Annotated[PlantService, Depends(get_plant_service)],
):
    result = plant_service.get_user_plants(user_id)
    result["timestamp"] = datetime.now().isoformat()
    return result


@router.get("/users/{user_id}/points")
async def user_points(user_id: str):
    return await get_user_points(user_id)


@router.get("/users/{user_id}/history")
async def user_history(user_id: str, limit: int = 50):
    return await get_user_history(user_id, limit)
