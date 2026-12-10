"""
@file    __init__.py
@module  workspace
@author  Deepmindz
@version 0.1.0
@since   2026-12-05
@status  built
"""
from apps.admin_api.routers.workspace.policy_router import build_policy_router

__all__ = ["build_policy_router"]
