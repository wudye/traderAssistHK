from fastapi import APIRouter
from src.auth import require_local_or_auth

apikey_routers = APIRouter(prefix="/api")