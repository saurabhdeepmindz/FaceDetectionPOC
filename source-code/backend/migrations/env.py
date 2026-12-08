"""
@file     migrations/env.py
@module   Access control
@description
  Alembic set-up: imports the models only through libs.database; runs as the owner role, never as fdapi_app.
  In plain words: Alembic set-up: imports the models only through libs.database; runs as the owner role, never as fdapi_app.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/migrations/env.py
@lld-synced v0.1
@status   built
@story    US-SEC01-002
@subtask  ST-SEC01-002-BE-09
"""

from logging.config import fileConfig

from alembic import context
from sqlalchemy import create_engine, pool
from sqlalchemy.engine import make_url

from libs import database  # models are reached only through this door

APP_ROLE = "fdapi_app"  # the runtime role; it must never run a migration

config = context.config
if config.config_file_name is not None:
    fileConfig(config.config_file_name, disable_existing_loggers=False)

target_metadata = getattr(database, "metadata", None)


def owner_url() -> str:
    """Owner database address from `-x owner_url=...` or the ini file; refuses the runtime role."""
    url = context.get_x_argument(as_dictionary=True).get("owner_url") or config.get_main_option("sqlalchemy.url")
    if not url:
        raise RuntimeError("owner database address is missing (use -x owner_url=...)")
    if make_url(url).username == APP_ROLE:
        raise RuntimeError("migrations must run as the owner role, not as the runtime role")
    return url


def run_migrations_offline() -> None:
    context.configure(url=owner_url(), target_metadata=target_metadata, literal_binds=True)
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    engine = create_engine(owner_url(), poolclass=pool.NullPool)
    with engine.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
