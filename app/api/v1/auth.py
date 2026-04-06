from api_joyo_core import get_biometric_signature, store_biometric_signature
from fastapi import APIRouter


router = APIRouter(tags=["auth"])
router.add_api_route("/users/{user_id}/biometric", get_biometric_signature, methods=["GET"])
router.add_api_route("/users/{user_id}/biometric", store_biometric_signature, methods=["POST"])
