"""
@file    health_router.py
@module  health
@author  Deepmindz
@version 0.1.0
@since   2026-12-05
@status  built
"""
from fastapi import APIRouter

router = APIRouter(prefix="/health", tags=["health"])


# Thin: route, dependency (guard), schema validation, one service call. No repository, no database tool.


@router.get("/live")
def live() -> dict:
    """Public liveness answer (DR-04): the process runs. It reads no data and carries no detail."""
    return {"status": "live"}
