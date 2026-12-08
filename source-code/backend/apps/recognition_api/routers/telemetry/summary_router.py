"""
@file    summary_router.py
@module  telemetry
@author  Deepmindz
@version 0.1.0
@since   2026-12-05
@status  skeleton
"""
from fastapi import APIRouter

router = APIRouter(prefix="/summary", tags=["summary"])


# Thin: route, dependency (guard), schema validation, one service call. No repository, no database tool.
