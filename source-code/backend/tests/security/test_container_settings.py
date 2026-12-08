"""
@file     tests/security/test_container_settings.py
@module   Configuration and delivery
@description
  the container runs as a non-root user and no policy file gives a wildcard cloud permission.
  In plain words: the container runs as a non-root user and no policy file gives a wildcard cloud permission.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_container_settings.py
@lld-synced v0.1
@status   built
@story    US-SEC01-022
@subtask  ST-SEC01-022-BE-03
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ROOT_USERS = ("root", "0")
WILDCARD = re.compile(r'"(Action|Resource)"\s*:\s*(\[\s*)?"\*"')


class ContainerSettingsCheck:
    """
    @class ContainerSettingsCheck
    @story US-SEC01-022
    @subtask ST-SEC01-022-BE-03
    @owasp A05 AC-SEC-PLT-30
    In plain words: fails when the container would run as the administrator user or a policy file gives `*` rights.
    @dependencies none
    Class RTM: US-SEC01-022 | ST-SEC01-022-BE-03 | no contract | A05 AC-SEC-PLT-30
    """

    def verify(self, dockerfile: Path, policy_files: list[Path]) -> list[str]:
        """
        @method ContainerSettingsCheck.verify
        @story US-SEC01-022
        Step 1: fail when the Dockerfile has no non-root `USER` (the last one counts), or a policy file has
        `"Action": "*"` or `"Resource": "*"`. Returns the problems found.
        """
        problems: list[str] = []
        users = re.findall(r"^USER\s+(\S+)", Path(dockerfile).read_text(encoding="utf-8"), re.MULTILINE)
        if not users or users[-1].split(":")[0] in ROOT_USERS:
            problems.append(f"{Path(dockerfile).name}: the container does not end as a non-root user")
        for path in policy_files:
            if WILDCARD.search(Path(path).read_text(encoding="utf-8")):
                problems.append(f"{Path(path).name}: wildcard permission")
        return problems


def _policy_files() -> list[Path]:
    infra = ROOT / "infra"
    return sorted(infra.rglob("*.json")) if infra.is_dir() else []


def _write(tmp_path: Path, name: str, text: str) -> Path:
    path = tmp_path / name
    path.write_text(text, encoding="utf-8")
    return path


class TestContainerSettings:
    """
    @class TestContainerSettings
    @story US-SEC01-022
    @subtask ST-SEC01-022-BE-03
    In plain words: the real Dockerfile and policy files pass, and the check bites on bad ones.
    """

    def test_real_container_runs_without_administrator_rights(self):
        """
        @tc TC-SEC01-022-S03
        @story US-SEC01-022
        @ac AC-SEC01-022-03
        In plain words: the project Dockerfile ends as a non-root user and no policy file has a star permission.
        """
        assert ContainerSettingsCheck().verify(ROOT / "backend" / "Dockerfile", _policy_files()) == []

    def test_dockerfile_without_user_is_reported(self, tmp_path):
        """
        @tc TC-SEC01-022-S03
        @story US-SEC01-022
        @ac AC-SEC01-022-03
        In plain words: a Dockerfile with no USER line fails the check.
        """
        dockerfile = _write(tmp_path, "Dockerfile", "FROM python:3.12-slim\n")
        assert len(ContainerSettingsCheck().verify(dockerfile, [])) == 1

    def test_dockerfile_ending_as_root_is_reported(self, tmp_path):
        """
        @tc TC-SEC01-022-S03
        @story US-SEC01-022
        @ac AC-SEC01-022-03
        In plain words: a Dockerfile that switches back to root at the end fails the check.
        """
        dockerfile = _write(tmp_path, "Dockerfile", "FROM x\nUSER app\nUSER root\n")
        assert len(ContainerSettingsCheck().verify(dockerfile, [])) == 1

    def test_wildcard_permission_is_reported(self, tmp_path):
        """
        @tc TC-SEC01-022-S03
        @story US-SEC01-022
        @ac AC-SEC01-022-03
        In plain words: a policy file with a star Action or Resource fails the check.
        """
        dockerfile = _write(tmp_path, "Dockerfile", "FROM x\nUSER app\n")
        action = _write(tmp_path, "a.json", '{"Statement": [{"Action": "*", "Resource": "arn:one"}]}')
        resource = _write(tmp_path, "b.json", '{"Statement": [{"Action": ["s3:Get"], "Resource": ["*"]}]}')
        good = _write(tmp_path, "c.json", '{"Statement": [{"Action": ["s3:Get"], "Resource": "arn:one"}]}')
        problems = ContainerSettingsCheck().verify(dockerfile, [action, resource, good])
        assert problems == ["a.json: wildcard permission", "b.json: wildcard permission"]
