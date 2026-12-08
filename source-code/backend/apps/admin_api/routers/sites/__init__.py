"""
@file    __init__.py
@module  sites
@author  Deepmindz
@version 0.1.0
@status  built
"""
from apps.admin_api.routers.sites.sites_router import build_sites_router

__all__ = ["build_sites_router"]
