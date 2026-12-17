# FaceDetectAPI backend image. The same image runs the recognition API (default command), the admin API
# (command: uvicorn apps.admin_api.asgi:app, see docker-compose.deploy.yml), the migrations and the first-admin script.
# Stage 1 installs only what uv.lock lists (frozen, no dev tools). Stage 2 is the runtime: no compiler, no uv, non-root user.
FROM ghcr.io/astral-sh/uv:0.13 AS uv
FROM python:3.12-slim AS build
COPY --from=uv /uv /usr/local/bin/uv
WORKDIR /app
ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy UV_PROJECT_ENVIRONMENT=/opt/venv
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project

FROM python:3.12-slim
WORKDIR /app
# Run as a user without administrator rights (AC-SEC-PLT-30).
RUN groupadd --system --gid 10001 fdapi && useradd --system --uid 10001 --gid fdapi --no-create-home --shell /usr/sbin/nologin fdapi
COPY --from=build /opt/venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH" PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
# .env is never copied (see .dockerignore). Model files are fetched at build time and listed in models/models.manifest.json.
COPY --chown=fdapi:fdapi pyproject.toml alembic.ini ./
COPY --chown=fdapi:fdapi apps ./apps
COPY --chown=fdapi:fdapi libs ./libs
COPY --chown=fdapi:fdapi config ./config
COPY --chown=fdapi:fdapi migrations ./migrations
COPY --chown=fdapi:fdapi models ./models
# The first Super Administrator seed and host unlock scripts (docker compose run, see Docs/runbook/DEPLOY-ADMIN.md).
COPY --chown=fdapi:fdapi scripts/seed_platform_admin.py ./scripts/seed_platform_admin.py
COPY --chown=fdapi:fdapi scripts/unlock_super_admin.py ./scripts/unlock_super_admin.py
USER fdapi
EXPOSE 8000
HEALTHCHECK --interval=15s --timeout=3s --start-period=10s --retries=5 CMD ["python", "-c", "import urllib.request,sys; r=urllib.request.Request('http://127.0.0.1:8000/health/live', headers={'X-Forwarded-Proto': 'https'}); sys.exit(0 if urllib.request.urlopen(r, timeout=2).status == 200 else 1)"]
CMD ["uvicorn", "apps.recognition_api.asgi:app", "--host", "0.0.0.0", "--port", "8000", "--proxy-headers"]
