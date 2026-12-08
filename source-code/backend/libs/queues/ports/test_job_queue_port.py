"""
@file     libs/queues/ports/test_job_queue_port.py
@module   Input handling
@description
  Unit tests of the job queue port and the job name registry.
  In plain words: only registered, plain JSON jobs with exactly the fields of their schema are read.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/queues/ports/test_job_queue_port.py
@lld-synced v0.1
@status   built
@story    US-SEC01-012
@subtask  ST-SEC01-012-BE-01
@owasp   A08 AC-SEC-PLT-46
"""
import json

import pytest
from pydantic import BaseModel, ConfigDict

from libs.queues import JobNamesService, JobQueuePort
from libs.queues.services.job_names_service import JobRejectedError


class ThumbJob(BaseModel):
    model_config = ConfigDict(extra="forbid")
    tenant_id: str
    image_id: str
    size: int


class Loose(BaseModel):
    value: int


class MemoryQueue(JobQueuePort):
    """Test adapter: a list of (name, JSON text)."""

    def __init__(self):
        super().__init__()
        self.items: list[tuple[str, str]] = []

    def _push(self, name, raw_json):
        self.items.append((name, raw_json))

    def _pop(self):
        return self.items.pop(0) if self.items else None


GOOD = json.dumps({"tenant_id": "t1", "image_id": "i1", "size": 128})


def _names():
    names = JobNamesService()
    names.register("thumbnail.make", ThumbJob)
    return names


class TestJobQueuePort:
    """
    @class TestJobQueuePort
    @story US-SEC01-012
    @subtask ST-SEC01-012-BE-01
    @owasp A08 AC-SEC-PLT-46
    In plain words: the unit tests of this piece; the security case TC-SEC01-012-S01 is in tests/security/test_job_payloads.py.
    """

    def test_a_registered_job_is_read_and_typed(self):
        """
        @tc -
        @story US-SEC01-012
        """
        job = _names().parse("thumbnail.make", GOOD)
        assert isinstance(job, ThumbJob) and job.size == 128
        assert _names().parse("thumbnail.make", GOOD.encode("utf-8")).image_id == "i1"

    def test_round_trip_through_the_queue_port(self):
        """
        @tc -
        @story US-SEC01-012
        """
        queue = MemoryQueue()
        queue.register("thumbnail.make", ThumbJob)
        assert queue.dequeue() is None
        queue.enqueue("thumbnail.make", ThumbJob(tenant_id="t1", image_id="i1", size=64))
        assert queue.items[0][0] == "thumbnail.make" and isinstance(queue.items[0][1], str)
        name, job = queue.dequeue()
        assert name == "thumbnail.make" and job == ThumbJob(tenant_id="t1", image_id="i1", size=64)

    def test_enqueue_refuses_a_payload_of_another_schema_or_name(self):
        """
        @tc -
        @story US-SEC01-012
        """
        queue = MemoryQueue()
        queue.register("thumbnail.make", ThumbJob)
        with pytest.raises(JobRejectedError):
            queue.enqueue("thumbnail.make", Loose(value=1))
        with pytest.raises(JobRejectedError):
            queue.enqueue("other.job", ThumbJob(tenant_id="t", image_id="i", size=1))
        assert queue.items == []

    def test_dequeue_refuses_a_job_that_was_planted_on_the_queue(self):
        """
        @tc -
        @story US-SEC01-012
        """
        queue = MemoryQueue()
        queue.register("thumbnail.make", ThumbJob)
        queue.items.append(("thumbnail.make", '{"tenant_id":"t","image_id":"i","size":1,"__class__":"os.system"}'))
        with pytest.raises(JobRejectedError):
            queue.dequeue()

    @pytest.mark.parametrize("name", ["", "Up", "a", "has space", "x" * 65, "1abc", "a;b", None, 5])
    def test_register_refuses_a_bad_name(self, name):
        """
        @tc -
        @story US-SEC01-012
        """
        with pytest.raises(JobRejectedError):
            JobNamesService().register(name, ThumbJob)

    def test_register_refuses_a_schema_that_allows_extra_fields_or_is_not_a_model(self):
        """
        @tc -
        @story US-SEC01-012
        """
        names = JobNamesService()
        with pytest.raises(JobRejectedError):
            names.register("loose.job", Loose)
        with pytest.raises(JobRejectedError):
            names.register("dict.job", dict)  # type: ignore[arg-type]
        assert names.names() == []

    def test_a_name_cannot_be_registered_twice(self):
        """
        @tc -
        @story US-SEC01-012
        """
        names = _names()
        with pytest.raises(JobRejectedError):
            names.register("thumbnail.make", ThumbJob)
        assert names.names() == ["thumbnail.make"]

    def test_the_refusal_text_never_carries_the_payload(self):
        """
        @tc -
        @story US-SEC01-012
        """
        probe = "probe-value-7731"
        with pytest.raises(JobRejectedError) as caught:
            _names().parse("thumbnail.make", json.dumps({"tenant_id": probe, "image_id": "i", "size": "big"}))
        assert probe not in str(caught.value) and probe not in repr(caught.value)
