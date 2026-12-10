"""
@file     apps/admin_api/routers/parameters/__init__.py
@module   Tenant parameters
@description
  Door of the parameter routes.
@author   Project team
@version  0.1.0
@status   built
"""
from apps.admin_api.routers.parameters.parameters_router import build_parameters_router

__all__ = ["build_parameters_router"]
