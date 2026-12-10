"""
@file     tests/security/test_no_image_on_disk.py
@module   Privacy
@description
  Proves no code path of the checks writes a photo to disk: a scan of the source for every way of writing a file, and a watch on the temp and working folders while calls run.
  In plain words: a photo lives in memory for the length of one call and is never saved; a new way of writing a file in these folders fails this test until it is looked at.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API07-005
@subtask  ST-API07-005-BE-07
@owasp    A02 AC-SEC-API-07-05
"""
import os
import re
import tempfile
from pathlib import Path

import pytest

pytestmark = pytest.mark.security

ROOT = Path(__file__).resolve().parents[2]
# the folders a photo can pass through, from the device or the console to the template
IMAGE_PATH_FOLDERS = ("libs/ml_runtime", "libs/pipeline", "libs/employees", "libs/recognition", "libs/liveness", "libs/presence_gate", "libs/capture", "apps/recognition_api")
WRITES = re.compile(
    r"imwrite\(|imencode\(.*tofile|NamedTemporaryFile|mkstemp|mkdtemp|TemporaryDirectory|tempfile\.|\.write_bytes\(|\.write_text\(|shutil\.(copy|move)|"
    r"\bopen\([^)]*,\s*['\"][wax]b?\+?['\"]|(image|img|im|frame|photo|pil|picture)\w*\.save\(|\.tofile\(",
)
# file, text -> reason: a write that is not a photo
ALLOWED: dict[tuple[str, str], str] = {}


def _sources():
    for folder in IMAGE_PATH_FOLDERS:
        base = ROOT / folder
        if not base.exists():
            continue
        for path in base.rglob("*.py"):
            name = path.name
            if name.startswith("test_") or "tests" in path.parts or name in ("conftest.py",) or name.endswith("_fakes.py") or name == "fakes.py":
                continue
            yield path


class TestNoImageOnDisk:
    def test_no_source_on_the_photo_path_writes_a_file(self):
        """@tc TC-API07-005-S01"""
        sources = list(_sources())
        assert len(sources) > 50, "the scan found too few files; the folders moved"
        found = []
        for path in sources:
            for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                if WRITES.search(line) and (path.relative_to(ROOT).as_posix(), line.strip()) not in ALLOWED:
                    found.append(f"{path.relative_to(ROOT).as_posix()}:{number}: {line.strip()}")
        assert not found, "a file write on the photo path:\n" + "\n".join(found)

    def test_the_scan_would_catch_a_write(self):
        """@tc TC-API07-005-S02"""
        for line in ('cv2.imwrite("a.jpg", img)', "tempfile.NamedTemporaryFile()", 'open(p, "wb")', "Path(p).write_bytes(b)", "image.save(buffer)", "photo_img.save(path)"):
            assert WRITES.search(line), line
        for line in ('open(p, "rb")', "data = read_bytes()"):
            assert not WRITES.search(line), line

    def test_a_call_through_the_device_api_leaves_no_file_behind(self, tmp_path, monkeypatch):
        """@tc TC-API07-005-S03"""
        import base64

        from starlette.testclient import TestClient

        from apps.recognition_api.main import create_app

        def snapshot():
            seen = {}
            for root, _dirs, files in os.walk(tmp_path):
                if True:
                    for file in files:
                        full = os.path.join(root, file)
                        try:
                            seen[full] = os.path.getsize(full)
                        except OSError:
                            pass
            return seen

        monkeypatch.setattr(tempfile, "tempdir", str(tmp_path))  # a private temp folder and working folder: nothing else writes there
        monkeypatch.chdir(tmp_path)
        client = TestClient(create_app(), base_url="https://testserver")
        before = snapshot()
        photo = base64.b64encode(b"\xff\xd8\xff\xe0" + os.urandom(2048)).decode()
        for path in ("/v1/faces/enroll", "/v1/faces/verify", "/v1/faces/identify"):
            client.post(path, json={"image": photo}, headers={"X-API-Key": "none"})
        after = snapshot()
        new = {f for f in after if f not in before}
        assert not new, f"new files after the calls: {sorted(new)[:5]}"
