# PostgreSQL 16 with pgvector and the three application roles, for Railway (no bind mounts there, so the role script is baked in).
# Passwords come from the service variables FDAPI_APP_PASSWORD, FDAPI_PLATFORM_PASSWORD, FDAPI_RETENTION_PASSWORD; none is stored here.
FROM pgvector/pgvector:pg16
COPY init_roles.sql /docker-entrypoint-initdb.d/10_init_roles.sql
