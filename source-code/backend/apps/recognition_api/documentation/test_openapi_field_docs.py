"""
@file     apps/recognition_api/documentation/test_openapi_field_docs.py
@module   Device API: documentation
@description
  Tests that the Swagger document tells, for every request field, what to type and gives a filled-in example body for each call.
  In plain words: the Swagger "Edit Value" box starts with a usable body and each field has a meaning.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-SEC01-026
@subtask  SW-2
"""
from apps.recognition_api.documentation.openapi_field_docs import BODIES, FIELDS
from apps.recognition_api.main import create_app
from config.security_settings import SecuritySettings


class TestOpenApiFieldDocs:
    """
    @class TestOpenApiFieldDocs
    @story US-SEC01-026
    @subtask SW-2
    In plain words: every field of every body says what to type, and every call has an example body.
    """

    def spec(self):
        return create_app(SecuritySettings(environment="test")).openapi()

    def test_every_documented_field_has_meaning_and_example(self):
        """
        @tc TC-SEC01-026-P02
        @story US-SEC01-026
        """
        schemas = self.spec()["components"]["schemas"]
        for model, fields in FIELDS.items():
            for name in fields:
                prop = schemas[model]["properties"][name]
                assert prop["description"] and prop["examples"], f"{model}.{name}"

    def test_every_call_has_an_example_body_made_of_real_fields(self):
        """
        @tc TC-SEC01-026-P03
        @story US-SEC01-026
        """
        paths = self.spec()["paths"]
        for path, body in BODIES.items():
            example = paths[path]["post"]["requestBody"]["content"]["application/json"]["example"]
            assert example == body
            schema_name = paths[path]["post"]["requestBody"]["content"]["application/json"]["schema"]["$ref"].rsplit("/", 1)[1]
            assert set(example) <= set(self.spec()["components"]["schemas"][schema_name]["properties"])

    def test_challenge_and_erase_inputs_in_the_address_are_described(self):
        """
        @tc TC-SEC01-026-P04
        @story US-SEC01-026
        """
        paths = self.spec()["paths"]
        flash = next(p for p in paths["/v1/sessions/challenge"]["post"]["parameters"] if p["name"] == "flash")
        erase = next(p for p in paths["/v1/faces/{external_user_id}"]["delete"]["parameters"] if p["name"] == "external_user_id")
        assert flash["description"] and erase["description"]
