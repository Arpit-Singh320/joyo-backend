from app.repositories.nft_repo import NFTRepository
from app.repositories.plant_repo import PlantRepository


class NFTService:
    def __init__(self, nft_repo: NFTRepository, plant_repo: PlantRepository):
        self.nft_repo = nft_repo
        self.plant_repo = plant_repo
