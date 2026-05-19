
from fastapi import APIRouter, Depends, HTTPException

from src.auth import require_local_or_auth


routertest = APIRouter(prefix="/test")

@routertest.get("/")
async def home_page():
    return "this is home page test"


@routertest.get("/auth",
         dependencies=[Depends(require_local_or_auth)]
         )
async def testauth():
    return "hh"