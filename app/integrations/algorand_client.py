from api_joyo_core import ALGORAND_AVAILABLE
from algorand_nft import mint_carbon_credit_nft


class AlgorandClientAdapter:
    def is_available(self) -> bool:
        return ALGORAND_AVAILABLE

    def mint(self, **kwargs):
        return mint_carbon_credit_nft(**kwargs)
