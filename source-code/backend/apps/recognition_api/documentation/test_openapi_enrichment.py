"""
@file     apps/recognition_api/documentation/test_openapi_enrichment.py
@module   Device API: documentation
@description
  Tests that the Swagger document names the key header, the request bodies and the refusal codes of every call.
  In plain words: a person reading Swagger can try each call.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-SEC01-026
@subtask  SW-1
"""
from apps.recognition_api.documentation.openapi_enrichment import CALLS, KEY_SCHEME
from apps.recognition_api.main import create_app
from config.security_settings import SecuritySettings


class TestOpenApiEnrichment:
    """
    @class TestOpenApiEnrichment
    @story US-SEC01-026
    @subtask SW-1
    In plain words: the document is complete for every call.
    """

    def spec(self):
        return create_app(SecuritySettings(environment="test")).openapi()

    def test_every_call_has_key_body_and_refusals(self):
        """
        @tc TC-SEC01-026-P01
        @story US-SEC01-026
        """
        spec = self.spec()
        assert spec["components"]["securitySchemes"][KEY_SCHEME]["name"] == "X-API-Key"
        for path, (method, *_rest, request, _reply, _key) in ((p, (v[0], *v[1:])) for p, v in CALLS.items()):
            operation = spec["paths"][path][method]
            assert operation["security"] == [{KEY_SCHEME: []}] and {"200", "401", "403", "429", "503"} <= set(operation["responses"])
            assert ("requestBody" in operation) == (request is not None)

    def test_health_stays_open(self):
        """
        @tc TC-SEC01-026-S01
        @story US-SEC01-026
        """
        assert "security" not in self.spec()["paths"]["/health/live"]["get"]
