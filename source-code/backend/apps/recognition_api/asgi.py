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
from config.security_settings import SecuritySettings

app = create_app(SecuritySettings.from_environment())
