"""
@file    __init__.py
@module  presence_gate
@author  Deepmindz
@version 0.1.0
@since   2026-12-05
@status  built
"""
# The door of the folder: the router only.
from apps.recognition_api.routers.presence_gate.inspect_frame_router import router

__all__ = ["router"]
