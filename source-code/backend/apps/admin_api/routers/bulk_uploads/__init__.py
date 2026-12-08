"""
@file     apps/admin_api/routers/bulk_uploads/__init__.py
@module   Admin API
@description
  Door of the bulk uploads router folder.
  In plain words: one export.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN03-003
@subtask  ST-TEN03-003-BE-05
@contract C-TEN03-03
@owasp   A01 A03 A04 AC-SEC-TEN-10-02
"""
from apps.admin_api.routers.bulk_uploads.bulk_uploads_router import build_bulk_uploads_router

__all__ = ["build_bulk_uploads_router"]
