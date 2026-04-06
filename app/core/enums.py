from enum import Enum


class UserRole(str, Enum):
    ECO_WARRIOR = "eco_warrior"
    NGO_MANAGER = "ngo_manager"
    VERIFIER = "verifier"


class PlantStatus(str, Enum):
    PENDING_PLANTING_VERIFICATION = "pending_planting_verification"
    ACTIVE = "active"
    AT_RISK = "at_risk"
    DEAD = "dead"
    REJECTED = "rejected"
    NFT_MINTED = "nft_minted"


class EventStatus(str, Enum):
    SUBMITTED = "submitted"
    PROCESSING = "processing"
    VERIFIED = "verified"
    FLAGGED = "flagged"
    REJECTED = "rejected"
    FAILED = "failed"
