from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.api.v1.auth import router as auth_router
from app.api.v1.care import router as care_router
from app.api.v1.health import router as health_router
from app.api.v1.manager import router as manager_router
from app.api.v1.nft import router as nft_router
from app.api.v1.plants import router as plants_router
from app.api.v1.verifier import router as verifier_router
from app.core.config import get_settings


settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    description=settings.app_description,
    version=settings.app_version,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/uploads", StaticFiles(directory=str(settings.upload_dir)), name="uploads")

app.include_router(health_router)
app.include_router(auth_router)
app.include_router(plants_router)
app.include_router(care_router)
app.include_router(nft_router)
app.include_router(manager_router)
app.include_router(verifier_router)
