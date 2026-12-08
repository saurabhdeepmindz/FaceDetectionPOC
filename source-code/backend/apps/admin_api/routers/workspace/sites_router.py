"""
@file    sites_router.py
@module  workspace
@author  Deepmindz
@version 0.1.0
@since   2026-12-05
@status  skeleton
"""
from fastapi import APIRouter

router = APIRouter(prefix="/sites", tags=["sites"])


# Thin: route, dependency (guard), schema validation, one service call. No repository, no database tool.
