"""
@file    __init__.py
@module  employees
@author  Deepmindz
@version 0.1.0
@status  built
"""
from apps.admin_api.routers.employees.employees_router import build_employees_router

__all__ = ["build_employees_router"]
