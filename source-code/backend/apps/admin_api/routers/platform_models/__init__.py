"""
@file    __init__.py
@module  platform_models
@author  Deepmindz
@version 0.1.0
@since   2026-12-10
@status  built
"""
from apps.admin_api.routers.platform_models.models_router import build_models_router

__all__ = ["build_models_router"]
