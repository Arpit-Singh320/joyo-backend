from app.services.nft_service import NFTService


class NFTWorker:
    def __init__(self, nft_service: NFTService):
        self.nft_service = nft_service
