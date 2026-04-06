from api_joyo_core import get_nft_details, get_plant_nft, get_user_nfts, mint_nft
from fastapi import APIRouter


router = APIRouter(tags=["nft"])
router.add_api_route("/nft/mint", mint_nft, methods=["POST"])
router.add_api_route("/plants/{plant_id}/nft", get_plant_nft, methods=["GET"])
router.add_api_route("/users/{user_id}/nfts", get_user_nfts, methods=["GET"])
router.add_api_route("/nft/{nft_id}", get_nft_details, methods=["GET"])
