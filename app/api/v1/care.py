from api_joyo_core import add_protection, apply_remedy, record_watering, upload_planting_photo
from fastapi import APIRouter


router = APIRouter(tags=["care"])
router.add_api_route("/plants/{plant_id}/planting-photo", upload_planting_photo, methods=["POST"])
router.add_api_route("/plants/{plant_id}/water", record_watering, methods=["POST"])
router.add_api_route("/plants/{plant_id}/remedy-apply", apply_remedy, methods=["POST"])
router.add_api_route("/plants/{plant_id}/protection", add_protection, methods=["POST"])
