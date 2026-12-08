"""
@file     apps/admin_api/asgi.py
@module   Admin API
@description
  ASGI entry of the admin API.
  In plain words: `uvicorn apps.admin_api.asgi:app` builds the app from the environment (every setting comes from a named environment value); a production run with an open setting refuses to start.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-SEC01-020
@subtask  ST-SEC01-020-BE-05
@owasp   A05 AC-SEC-PLT-29
"""
from apps.admin_api.main import create_app
from config.production_profile import ProductionProfileValidator
from config.security_settings import SecuritySettings

_settings = SecuritySettings.from_environment()
ProductionProfileValidator().validate(_settings)  # production with an open setting does not start
app = create_app(_settings)
