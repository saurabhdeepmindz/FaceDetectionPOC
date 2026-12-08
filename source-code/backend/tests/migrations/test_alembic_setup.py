"""
@file     tests/migrations/test_alembic_setup.py
@module   Access control
@description
  supporting test of the Alembic set-up: upgrade, downgrade, upgrade on an empty database.
  In plain words: supporting test of the Alembic set-up: upgrade, downgrade, upgrade on an empty database.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/migrations/test_alembic_setup.py
@lld-synced v0.1
@status   built
@story    US-SEC01-002
@subtask  ST-SEC01-002-BE-09
"""

import shutil
from pathlib import Path

import pytest
from alembic import command
from alembic.config import Config
from sqlalchemy import create_engine, inspect

BACKEND = Path(__file__).resolve().parents[2]
REVISION = '''"""test revision"""
import sqlalchemy as sa
from alembic import op

revision = "0001"
down_revision = None


def upgrade():
    op.create_table("probe", sa.Column("id", sa.Integer, primary_key=True))


def downgrade():
    op.drop_table("probe")
'''


@pytest.fixture
def alembic_cfg(tmp_path):
    scripts = tmp_path / "migrations"
    (scripts / "versions").mkdir(parents=True)
    shutil.copy(BACKEND / "migrations" / "env.py", scripts / "env.py")
    (scripts / "script.py.mako").write_text("", encoding="utf-8")
    (scripts / "versions" / "0001_probe.py").write_text(REVISION, encoding="utf-8")
    cfg = Config(str(BACKEND / "alembic.ini"))
    cfg.set_main_option("script_location", str(scripts))
    cfg.set_main_option("prepend_sys_path", str(BACKEND))
    return cfg, tmp_path


def _set_url(cfg, url):
    cfg.cmd_opts = type("Opts", (), {"x": [f"owner_url={url}"]})()


class TestAlembicSetup:
    """
    @class TestAlembicSetup
    @story US-SEC01-002
    @subtask ST-SEC01-002-BE-09
    In plain words: the tests that migrations run up, down and up again on an empty database, as the owner only.
    """

    def test_upgrade_downgrade_upgrade_on_empty_database(self, alembic_cfg):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: on an empty database a migration goes up, down and up again without error.
        """
        cfg, tmp = alembic_cfg
        url = f"sqlite:///{(tmp / 'owner.db').as_posix()}"
        _set_url(cfg, url)
        engine = create_engine(url)
        command.upgrade(cfg, "head")
        assert "probe" in inspect(engine).get_table_names()
        command.downgrade(cfg, "base")
        assert "probe" not in inspect(engine).get_table_names()
        command.upgrade(cfg, "head")
        assert "probe" in inspect(engine).get_table_names()

    def test_runtime_role_is_refused(self, alembic_cfg):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: a migration started with the runtime role fdapi_app is refused and changes nothing.
        """
        cfg, _tmp = alembic_cfg
        _set_url(cfg, "postgresql://fdapi_app@localhost/fdapi")
        with pytest.raises(RuntimeError, match="owner role"):
            command.upgrade(cfg, "head")

    def test_missing_address_is_refused(self, alembic_cfg):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: with no database address the run stops; nothing is guessed.
        """
        cfg, _ = alembic_cfg
        with pytest.raises(RuntimeError, match="address is missing"):
            command.upgrade(cfg, "head")
