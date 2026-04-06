from typing import Annotated

from fastapi import Depends

from app.repositories.event_repo import EventRepository
from app.repositories.nft_repo import NFTRepository
from app.repositories.plant_repo import PlantRepository
from app.repositories.points_repo import PointsRepository
from app.repositories.user_repo import UserRepository
from app.services.auth_service import AuthService
from app.services.audit_service import AuditService
from app.services.care_service import CareService
from app.services.manager_service import ManagerService
from app.services.media_service import MediaService
from app.services.nft_service import NFTService
from app.services.plant_service import PlantService
from app.services.reward_service import RewardService
from app.services.verification_service import VerificationService


def get_user_repository() -> UserRepository:
    return UserRepository()


def get_plant_repository() -> PlantRepository:
    return PlantRepository()


def get_event_repository() -> EventRepository:
    return EventRepository()


def get_points_repository() -> PointsRepository:
    return PointsRepository()


def get_nft_repository() -> NFTRepository:
    return NFTRepository()


def get_reward_service(
    user_repo: Annotated[UserRepository, Depends(get_user_repository)],
    points_repo: Annotated[PointsRepository, Depends(get_points_repository)],
) -> RewardService:
    return RewardService(user_repo=user_repo, points_repo=points_repo)


def get_media_service() -> MediaService:
    return MediaService()


def get_verification_service() -> VerificationService:
    return VerificationService()


def get_plant_service(
    plant_repo: Annotated[PlantRepository, Depends(get_plant_repository)],
    user_repo: Annotated[UserRepository, Depends(get_user_repository)],
    event_repo: Annotated[EventRepository, Depends(get_event_repository)],
) -> PlantService:
    return PlantService(plant_repo=plant_repo, user_repo=user_repo, event_repo=event_repo)


def get_care_service() -> CareService:
    return CareService()


def get_nft_service(
    nft_repo: Annotated[NFTRepository, Depends(get_nft_repository)],
    plant_repo: Annotated[PlantRepository, Depends(get_plant_repository)],
) -> NFTService:
    return NFTService(nft_repo=nft_repo, plant_repo=plant_repo)


def get_manager_service() -> ManagerService:
    return ManagerService()


def get_auth_service(user_repo: Annotated[UserRepository, Depends(get_user_repository)]) -> AuthService:
    return AuthService(user_repo=user_repo)


def get_audit_service() -> AuditService:
    return AuditService()
