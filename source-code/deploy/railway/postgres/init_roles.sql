-- Local database roles (laptop). Run once by the postgres container at first start.
-- Story US-SEC01-022 (ST-SEC01-022-BE-02), control AC-SEC-PLT-29. No password is stored here:
-- each one is read from the container environment (psql 15+ \getenv), see .env.example for the names.
--   fdapi_app        the application role; cannot skip row level security, cannot update or delete audit rows
--   fdapi_platform   the audited platform role (platform-wide routes and jobs); may skip row level security
--   fdapi_retention  the only role that may delete old audit rows (audit retention task)
\getenv app_password FDAPI_APP_PASSWORD
\getenv platform_password FDAPI_PLATFORM_PASSWORD
\getenv retention_password FDAPI_RETENTION_PASSWORD

CREATE ROLE fdapi_app LOGIN NOSUPERUSER NOBYPASSRLS NOCREATEDB NOCREATEROLE PASSWORD :'app_password';
CREATE ROLE fdapi_platform LOGIN NOSUPERUSER BYPASSRLS NOCREATEDB NOCREATEROLE PASSWORD :'platform_password';
CREATE ROLE fdapi_retention LOGIN NOSUPERUSER NOBYPASSRLS NOCREATEDB NOCREATEROLE PASSWORD :'retention_password';

GRANT CONNECT ON DATABASE fdapi TO fdapi_app, fdapi_platform, fdapi_retention;
GRANT USAGE ON SCHEMA public TO fdapi_app, fdapi_platform, fdapi_retention;
-- Table grants are added by the migrations (0003 and 0004), not here.
