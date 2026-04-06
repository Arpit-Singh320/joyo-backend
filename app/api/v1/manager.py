from api_joyo_core import get_csr_stats, get_stats
from fastapi import APIRouter


router = APIRouter(tags=["manager"])
router.add_api_route("/stats", get_stats, methods=["GET"])
router.add_api_route("/stats/csr", get_csr_stats, methods=["GET"])
