import sys

from fastapi import FastAPI, Depends, status
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Dict, Any

from utils import console_utf
from rich.console import Console
import os
from fastapi.middleware.cors import CORSMiddleware
from src.preflight import run_preflight
from utils.config import get_settings

from utils import setup_middlewares
from src.routers.apis_router import apis



import logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    force=True
)

logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))
console_utf()


RUNS_DIR = Path(__file__).resolve().parent / "runs"
SESSIONS_DIR = Path(__file__).resolve().parent / "sessions"
UPLOADS_DIR = Path(__file__).resolve().parent / "uploads"
AGENT_DIR = Path(__file__).resolve().parent
ENV_PATH = AGENT_DIR / ".env"
ENV_EXAMPLE_PATH = AGENT_DIR / ".env.example"

MAX_UPLOAD_SIZE = 50 * 1024 * 1024
_UPLOAD_CHUNK_SIZE = 1024 * 1024

console = Console()

console.print("[bold magenta]Welcome[/] to [cyan]tradeAssistHK[/]")


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager for startup and shutdown events.

    Use this in place of the deprecated @app.on_event("startup") / ("shutdown").
    Initialize resources before the `yield` (startup) and clean up after (shutdown).
    """
    # startup logic
    run_preflight(console)
    try:
        yield
    finally:
        # shutdown logic
        print("shutdown")

app = FastAPI(
    title="the AI Agent trader assistant learn from HSDU",
    description="natural_language finance research, backtesting, swarm workflow, study case",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    lifespan=lifespan,
)

setup_middlewares(app)
"""
    app.include_router(routertest)
    app.include_router(healthRouter)
    
    app.include_router(swarmApi)
"""

app.include_router(apis)
@app.get("/")
async def testa():
    return  "this is test case!"
