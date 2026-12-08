"""
@file    __init__.py
@module  keys
@author  Deepmindz
@version 0.1.0
@status  built
"""
from apps.admin_api.routers.keys.keys_router import build_keys_router

__all__ = ["build_keys_router"]
