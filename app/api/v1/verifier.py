from api_joyo_core import complete_unified_verification, fraud_check, get_verification_report
from fastapi import APIRouter


router = APIRouter(tags=["verifier"])
router.add_api_route("/verify/fraud-check", fraud_check, methods=["POST"])
router.add_api_route("/plants/{plant_id}/verification-report", get_verification_report, methods=["GET"])
router.add_api_route("/verify/complete", complete_unified_verification, methods=["POST"])
