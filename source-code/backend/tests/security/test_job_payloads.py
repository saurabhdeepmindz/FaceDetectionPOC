"""
@file     tests/security/test_job_payloads.py
@module   Input handling
@description
  Security test of the job queue: only plain data with a schema is accepted (AC-SEC-PLT-46).
  In plain words: a job that carries code, an object type, an unknown field or a pickle is refused when it is read.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_job_payloads.py
@lld-synced v0.1
@status   built
@story    US-SEC01-012
@subtask  ST-SEC01-012-BE-02
@owasp   A08 AC-SEC-PLT-46
"""
import base64
import json
import pickle
from pathlib import Path

import pytest
from pydantic import BaseModel, ConfigDict

from libs.queues import JobNamesService
from libs.queues.services.job_names_service import JobRejectedError


class ResizeJob(BaseModel):
    model_config = ConfigDict(extra="forbid")
    tenant_id: str
    image_id: str
    size: int


class Exploit:
    def __reduce__(self):  # what a hostile job would try to run when loaded
        import os

        return (os.system, ("echo pwned",))


def _names() -> JobNamesService:
    names = JobNamesService()
    names.register("resize.image", ResizeJob)
    return names


GOOD = {"tenant_id": "t1", "image_id": "i1", "size": 64}
HOSTILE = {
    "pickled object": pickle.dumps(Exploit()),
    "pickle as text": base64.b64encode(pickle.dumps(Exploit())).decode(),
    "python class field": json.dumps({**GOOD, "__class__": "os.system"}),
    "type marker field": json.dumps({**GOOD, "@type": "builtins.eval", "py/object": "os.system"}),
    "unknown field": json.dumps({**GOOD, "cmd": "rm -rf /"}),
    "missing field": json.dumps({"tenant_id": "t1"}),
    "wrong type": json.dumps({**GOOD, "size": "64"}),
    "array not object": json.dumps([GOOD]),
    "string not object": json.dumps("resize"),
    "repeated key": '{"tenant_id":"a","tenant_id":"b","image_id":"i","size":1}',
    "NaN": '{"tenant_id":"t","image_id":"i","size":NaN}',
    "too deep": "[" * 500 + "]" * 500,
    "too deep object": '{"a":' * 40 + "1" + "}" * 40,
    "too large": json.dumps({**GOOD, "pad": "x" * (1024 * 1024 + 1)}),
    "not JSON": "tenant_id=t1&image_id=i1",
    "empty": "",
}


class TestJobPayloads:
    """
    @class TestJobPayloads
    @story US-SEC01-012
    @subtask ST-SEC01-012-BE-02
    @owasp A08 AC-SEC-PLT-46
    In plain words: the job queue reads plain data only; hostile input is refused and nothing runs.
    """

    def test_tc_sec01_012_s01(self):
        """
        @tc TC-SEC01-012-S01
        @story US-SEC01-012
        AC-SEC01-012-01 (AC-SEC-PLT-46): when a job is read, only plain data with a schema is accepted and no
        code or object type comes from the input.
        """
        names = _names()
        assert names.parse("resize.image", json.dumps(GOOD)).size == 64  # the good job still works
        for label, raw in HOSTILE.items():
            with pytest.raises(JobRejectedError):
                names.parse("resize.image", raw)
            assert label  # each hostile sample is named in a failure

    def test_an_unregistered_job_name_is_refused(self):
        """
        @tc TC-SEC01-012-S01
        @story US-SEC01-012
        """
        for name in ("other.job", "", "../etc/passwd", "resize.image ", None):
            with pytest.raises(JobRejectedError):
                _names().parse(name, json.dumps(GOOD))

    def test_the_queue_code_never_imports_a_loader_of_objects(self):
        """
        @tc TC-SEC01-012-S01
        @story US-SEC01-012
        In plain words: no pickle, marshal, shelve, dill or yaml.load in the queue library.
        """
        root = Path(__file__).resolve().parents[2] / "libs" / "queues"
        source = "\n".join(p.read_text(encoding="utf-8") for p in root.rglob("*.py") if not p.name.startswith("test_"))
        for banned in ("import pickle", "import cPickle", "import marshal", "import shelve", "import dill", "yaml.load", "eval(", "exec("):
            assert banned not in source, banned
