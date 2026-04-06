from api_joyo_core import get_weather, health_check, index, scan_plant_health
from fastapi import APIRouter


router = APIRouter(tags=["health"])
router.add_api_route("/", index, methods=["GET"])
router.add_api_route("/health", health_check, methods=["GET"])
router.add_api_route("/weather", get_weather, methods=["GET"])
router.add_api_route("/plants/{plant_id}/health-scan", scan_plant_health, methods=["POST"])
