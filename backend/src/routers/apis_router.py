from fastapi import APIRouter, Depends,HTTPException, status, Request,BackgroundTasks
import time
import os
import signal
from datetime import datetime
from src.auth.api_auth_way import require_auth

apis = APIRouter()


def _terminate_current_process() -> None:
    """Stop the current API process after the response has been sent."""
    time.sleep(0.25)
    os.kill(os.getpid(), signal.SIGTERM)


@apis.post("/system/shutdown", dependencies=[Depends(require_auth)],
           summary="close API", description="frontend sends close signal",
           tags=["system"], status_code=status.HTTP_200_OK,
           responses={
               403: {"description": "Local access only"},
               401: {"description": "Unauthorized"}
           })
async def shutdown_local_api(background_tasks: BackgroundTasks, request: Request):
    """Shut down the local API server when requested from loopback clients."""
    client_host = request.client.host if request.client else ""
    if client_host not in {"127.0.0.1", "::1", "localhost"}:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Local access only")

    background_tasks.add_task(_terminate_current_process)
    return {
        "status": "shutting-down",
        "service": "Vibe-Trading API",
        "timestamp": datetime.now().isoformat(),
    }



@apis.get("/skills")
async def list_skills():
    """List registered skills (name and description)."""

    from src.agent.skills import SkillsLoader

    loader = SkillsLoader()
    print(loader.skills, loader.skills_dir)

    return [
        {
            "name": s.name,
            "description": s.description,
        }
        for s in loader.skills
    ]



@apis.get("/api")
async def api_info():
    """Service metadata."""
    return {
        "service": "Vibe-Trading API",
        "version": "5.0.0",
        "docs": "/docs",
        "health": "/health",
    }

@apis.get("/temptest")
async def temp_test():
    return {
        "message": "Hello from FastAPI backend!",
        "status": "ok",
        "timestamp": datetime.now().isoformat(),
    }