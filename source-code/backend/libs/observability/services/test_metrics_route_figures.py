"""
@file     libs/observability/services/test_metrics_route_figures.py
@module   Operations
@description
  Tests of the request, call, stage and spoof figures and of the metrics access policy.
  In plain words: labels are route templates and fixed names only; unknown stage names become "other"; the door is closed unless a network or the token is set.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API06-003
@subtask  ST-API06-003-BE-05
"""
from libs.observability import MetricsAccessPolicy, MetricsService


def text(m):
    return m.exposition().decode()


class TestFigures:
    def test_a_request_is_counted_by_route_template_method_and_status_class(self):
        """@tc TC-API06-003-P01"""
        m = MetricsService()
        m.observe_request("/v1/faces/{external_user_id}", "delete", 404, 0.02)
        m.observe_request(None, "GET", 404, 0.001)
        out = text(m)
        assert 'fdapi_requests_total{method="DELETE",route="/v1/faces/{external_user_id}",status_class="4xx"} 1.0' in out
        assert 'route="unmatched"' in out and "fdapi_request_seconds_bucket" in out

    def test_a_call_gives_stage_times_in_seconds_and_unknown_names_become_other(self):
        """@tc TC-API06-003-P02"""
        m = MetricsService()
        m.observe_call("verify", "matched", {"embed": 380.0, "total": 846.0, "employee-7": 5.0, "bad": "x"}, None)
        out = text(m)
        assert 'fdapi_stage_seconds_count{stage="embed"} 1.0' in out and 'fdapi_stage_seconds_count{stage="other"} 1.0' in out
        assert 'fdapi_calls_total{call="verify",outcome="matched"} 1.0' in out and "employee-7" not in out

    def test_a_spoof_refusal_is_counted_by_code_and_an_odd_outcome_is_other(self):
        """@tc TC-API06-003-P03"""
        m = MetricsService()
        m.observe_call("liveness", "weird outcome with a name", {}, "SPOOF_DETECTED_PASSIVE_PAD")
        out = text(m)
        assert 'fdapi_spoof_refusals_total{code="SPOOF_DETECTED_PASSIVE_PAD",tier="single"} 1.0' in out and 'outcome="other"' in out


class TestAccessPolicy:
    def test_nothing_set_means_nobody(self):
        """@tc TC-API06-003-S01"""
        policy = MetricsAccessPolicy()
        assert not policy.allows("10.0.0.5", None) and not policy.allows("127.0.0.1", "Bearer x") and not policy.allows(None, None)

    def test_a_listed_network_or_the_token_opens_the_door_and_a_bad_entry_does_not(self):
        """@tc TC-API06-003-S02"""
        policy = MetricsAccessPolicy(["10.1.0.0/16", "not a network"], "secret-token")
        assert policy.allows("10.1.2.3", None) and not policy.allows("10.2.0.1", None) and not policy.allows("garbage", None)
        assert policy.allows("203.0.113.9", "Bearer secret-token")
        assert not policy.allows("203.0.113.9", "Bearer wrong") and not policy.allows("203.0.113.9", "secret-token")
