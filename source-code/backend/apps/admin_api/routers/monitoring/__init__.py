"""
@file    __init__.py
@module  monitoring
@author  Deepmindz
@version 0.1.0
@since   2026-12-05
@status  built
"""
from apps.admin_api.routers.monitoring.accuracy_router import build_accuracy_router
from apps.admin_api.routers.monitoring.kpis_router import build_kpis_router
from apps.admin_api.routers.monitoring.logs_router import build_logs_router
from apps.admin_api.routers.monitoring.platform_dashboard_router import build_platform_dashboard_router
from apps.admin_api.routers.monitoring.report_jobs_router import build_report_jobs_router
from apps.admin_api.routers.monitoring.reports_router import build_reports_router

__all__ = ["build_platform_dashboard_router", "build_report_jobs_router", "build_accuracy_router", "build_kpis_router", "build_logs_router", "build_reports_router"]
