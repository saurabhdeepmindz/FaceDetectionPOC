"""
@file     apps/recognition_api/asgi.py
@module   Platform runtime
@description
  The entry point the server runs: `uvicorn apps.recognition_api.asgi:app`.
  In plain words: reads the settings from the environment, refuses an unsafe production set, and builds the device API.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none (R77)
@lld-synced v0.1
@status   built
@story    US-API01-011
@subtask  ST-API01-011-BE-06
"""
from apps.recognition_api.main import create_app
from config.production_profile import ProductionProfileValidator
from config.security_settings import SecuritySettings

_settings = SecuritySettings.from_environment()
ProductionProfileValidator().validate(_settings, allow_docs=True)  # production enforces all security rules while permitting public Swagger when DOCS_ENABLED=true
app = create_app(_settings)
