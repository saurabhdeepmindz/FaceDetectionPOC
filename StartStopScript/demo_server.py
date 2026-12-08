"""
Demo launcher for FaceDetectAPI (recognition API) for testing and customer demonstrations.

What it is: the real FastAPI application (all routes, guards, limits, headers) wired to STAND-IN parts:
  - faces are kept in memory (lost when you stop the script),
  - the "face model" is a stand-in: the SAME picture file gives the SAME face; a different photo of the same person does NOT match,
  - the quality gate and the live-person check always pass.
Do not describe this to the customer as real recognition. Real OpenCV, the AuraFace model and the database wiring are not built yet.

Run:  python demo_server.py [port]       (started by start.bat; never use outside a laptop)
"""
import os
import sys
from contextlib import asynccontextmanager
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BACKEND = ROOT / "source-code" / "backend"
sys.path.insert(0, str(BACKEND))
os.chdir(BACKEND)
os.environ.setdefault("ENVIRONMENT", "development")  # plain HTTP allowed, live Swagger page on; production would refuse all of this
os.environ.setdefault("DOCS_ENABLED", "true")
os.environ.setdefault("PIPELINE_STAND_INS", "true")

import uvicorn  # noqa: E402

from tests.security.helpers.enroll_app_kit import build  # noqa: E402


@asynccontextmanager
async def no_start_up(_app):
    """The real start-up checks the model files (not installed here); the demo skips it."""
    yield


def make_app():
    kit = build(per_minute=600)
    app = kit.client.app
    app.router.lifespan_context = no_start_up
    app.title = "FaceDetectAPI recognition API (DEMO on stand-ins)"
    return app


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    uvicorn.run(make_app(), host="127.0.0.1", port=port, log_level="info")
