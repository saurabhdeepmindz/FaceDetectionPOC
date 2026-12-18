"""
@file     apps/recognition_api/documentation/openapi_enrichment.py
@module   Device API: documentation
@description
  Adds to the generated OpenAPI document what the routes cannot say by themselves: the API-key header, the request and reply shapes, the refusal codes and a short text per call.
  In plain words: makes the Swagger page usable; it changes no behaviour of any route.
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
from typing import Any

from apps.recognition_api.documentation.openapi_field_docs import apply as add_field_docs
from apps.recognition_api.schemas.enrollment.enroll_request_schema import EnrollRequest
from apps.recognition_api.schemas.enrollment.enroll_response_schema import EnrollResponse
from apps.recognition_api.schemas.liveness.challenge_complete_request_schema import ChallengeCompleteRequest
from apps.recognition_api.schemas.liveness.challenge_response_schema import ChallengeResponse
from apps.recognition_api.schemas.liveness.liveness_request_schema import LivenessRequest
from apps.recognition_api.schemas.liveness.liveness_response_schema import LivenessResponse
from apps.recognition_api.schemas.presence_gate.inspect_frame_request_schema import InspectFrameRequest
from apps.recognition_api.schemas.presence_gate.inspect_frame_response_schema import InspectFrameResponse
from apps.recognition_api.schemas.recognition.identify_multi_request_schema import IdentifyMultiRequest
from apps.recognition_api.schemas.recognition.identify_multi_response_schema import IdentifyMultiResponse
from apps.recognition_api.schemas.recognition.identify_request_schema import IdentifyRequest
from apps.recognition_api.schemas.recognition.identify_response_schema import IdentifyResponse
from apps.recognition_api.schemas.recognition.verify_request_schema import VerifyRequest
from apps.recognition_api.schemas.recognition.verify_response_schema import VerifyResponse
from apps.recognition_api.schemas.telemetry.telemetry_response_schema import TelemetryResponse

KEY_SCHEME = "ApiKeyAuth"
REFUSALS = {
    "400": "The body is not valid (an unknown field, a wrong value or a wrong number of photos). The reply names each field.",
    "401": "No key, an unknown, revoked or malformed key. The reply is the same for every case.",
    "403": "The key has no right for this call, or the tenant is suspended (TENANT_SUSPENDED).",
    "413": "The body or a picture is too large.",
    "422": "A photo was refused by the quality gate or the live-person check; the reply carries the reason code, a message and a hint.",
    "429": "Too many calls or too many wrong keys; see the Retry-After and X-RateLimit headers.",
    "503": "A service this call needs is not available; try again.",
}
CALLS = {
    "/v1/faces/enroll": ("post", "Enrol a person", "Checks 2 to 5 photos, keeps one face for the person (a second enrolment replaces the first, version +1) and returns the quality figures.", EnrollRequest, EnrollResponse, True),
    "/v1/faces/verify": ("post", "Verify one person", "One-to-one: is this the person with that outside ID in that group? A non-match is HTTP 200 with matched false.", VerifyRequest, VerifyResponse, True),
    "/v1/faces/identify": ("post", "Identify a person in a group", "One-to-many: who in the group is this? Returns the best match and up to top_k candidates. A non-match is HTTP 200.", IdentifyRequest, IdentifyResponse, True),
    "/v1/faces/identify-multi": ("post", "Identify every face of one photo", "One photo of several people and a group: each face (at most 8, biggest first) is checked for a live person and looked up on its own. A refused face is an entry with its reason code, not an error. Off unless the platform owner has switched it on (403 FEATURE_NOT_ENABLED). Each checked face counts as one check.", IdentifyMultiRequest, IdentifyMultiResponse, True),
    "/v1/faces/challenge-complete": ("post", "Finish a check with a head turn", "When verify or identify answers 422 HEAD_TURN_CHALLENGE_REQUIRED, send the token from `error.details` and 2 to 5 new photos taken while the head turns in the asked direction. The reply is the reply of the call that was refused (verify or identify). The token works once, for the tenant of the key, for about 35 seconds.", ChallengeCompleteRequest, VerifyResponse, True),
    "/v1/faces/liveness": ("post", "Live-person check only", "Runs the live-person check on 1 to 5 photos without any recognition.", LivenessRequest, LivenessResponse, True),
    "/v1/faces/inspect-frame": ("post", "Inspect one frame", "Tells the terminal if a frame is good enough to send (face present, size, position, light).", InspectFrameRequest, InspectFrameResponse, True),
    "/v1/telemetry/summary": ("get", "Dashboard figures of the tenant", "The tiles, outcome mix, refusals by reason, allowance and state for the period (`from`, `to` as dates, `gate` a group id). Read only; the tenant is the one of the key.", None, TelemetryResponse, True),
    "/v1/telemetry/series": ("get", "Dashboard graph points of the tenant", "The points of the graphs for the period (`from`, `to`, `gate`, `step` day or hour). Read only; the tenant is the one of the key.", None, TelemetryResponse, True),
    "/v1/telemetry/parameters": ("get", "Accuracy and speed parameters of the tenant", "The eight parameters with value, target and status, and the source line of the run (`run` a run number; default the latest). Read only; the tenant is the one of the key.", None, TelemetryResponse, True),
    "/v1/telemetry/evaluations": ("get", "Stored evaluation runs and curves of the tenant", "The runs, the false-accept and false-reject curve and the spoof curve of the chosen or latest run, and the strictness in force. Read only.", None, TelemetryResponse, True),
    "/v1/telemetry/steps": ("get", "Time of each step of a check", "The average time of each step of a check over the last 7 days and their total. Read only.", None, TelemetryResponse, True),
    "/v1/telemetry/export": ("get", "Download one accuracy panel as CSV", "`panel` is parameters, threshold, spoof or steps; `run` is optional. The download is recorded in the audit log; at most 20 a minute.", None, None, True),
    "/v1/sessions/challenge": ("post", "Get a one-time challenge", "A challenge id to send with the next check; it works once, for the tenant of the key.", None, ChallengeResponse, True),
}


def _schema(model: Any, components: dict) -> dict:
    """The schema of a model, with its inner shapes moved to the shared components."""
    produced = model.model_json_schema(ref_template="#/components/schemas/{model}")
    components.update(produced.pop("$defs", {}))
    components[model.__name__] = produced
    return {"$ref": f"#/components/schemas/{model.__name__}"}


def enrich(spec: dict[str, Any]) -> dict[str, Any]:
    """Adds the key scheme, the call texts, the request and reply shapes and the refusal list to the document (in place) and returns it."""
    components = spec.setdefault("components", {})
    components.setdefault("securitySchemes", {})[KEY_SCHEME] = {
        "type": "apiKey", "in": "header", "name": "X-API-Key",
        "description": "The device or integration key. The tenant is taken from the key; a tenant in the body is refused. Demo keys are listed on the start page.",
    }
    shapes = components.setdefault("schemas", {})
    for path, (method, summary, text, request, reply, needs_key) in CALLS.items():
        operation = spec.get("paths", {}).get(path, {}).get(method)
        if operation is None:
            continue
        operation.update(summary=summary, description=text)
        if needs_key:
            operation["security"] = [{KEY_SCHEME: []}]
        if request is not None:
            operation["requestBody"] = {"required": True, "content": {"application/json": {"schema": _schema(request, shapes)}}}
        responses = operation.setdefault("responses", {})
        if reply is None:  # R118: a file download (the CSV export)
            responses["200"] = {"description": "Done. The reply is a CSV file (UTF-8 with a byte-order mark).", "content": {"text/csv": {"schema": {"type": "string"}}}}
        else:
            responses["200"] = {"description": "Done. The reply carries request_id, outcome and data.", "content": {"application/json": {"schema": _schema(reply, shapes)}}}
        for code, meaning in REFUSALS.items():
            responses.setdefault(code, {"description": meaning, "content": {"application/json": {"schema": {"$ref": "#/components/schemas/ErrorBody"}}}})
    return add_field_docs(spec)
