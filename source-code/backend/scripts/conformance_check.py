"""
@file     scripts/conformance_check.py
@module   API conformance
@description
  The conformance pack: checks that a running device API keeps the published contract, with no photo needed.
  In plain words: ABC (or we) point it at an address with a key and it says PASS or FAIL for each promise: the standard error envelope, the headers, the closed doors, and the shape of a result block.
@author   Deepmindz
@version  0.1.0
@lld      EPIC-API-05
@lld-file docs/modules/API/lld/EPIC-API-05/LLD-EPIC-API-05-rest-contract-and-terminal-link-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API05-015
@subtask  ST-API05-015-IN-01

Usage: FDAPI_CONFORMANCE_KEY=<key> python -m scripts.conformance_check <base url> [group id]
The key is read from the environment and is never printed. Exit code 0 when every check passes.
"""
import json
import os
import sys
import urllib.error
import urllib.request
from collections.abc import Callable
from dataclasses import dataclass

FORBIDDEN_RESULT_FIELDS = {"attendance", "shift", "late", "late_mark", "punch", "check_in", "check_out", "clock_in", "clock_out", "payroll"}
SECURITY_HEADERS = ("x-content-type-options", "strict-transport-security", "x-request-id")


@dataclass(frozen=True)
class Reply:
    status: int
    headers: dict[str, str]
    body: dict | None


@dataclass(frozen=True)
class Result:
    name: str
    ok: bool
    detail: str


Sender = Callable[[str, str, dict[str, str], dict | bytes | None], Reply]


def _envelope_ok(reply: Reply, expect_error: bool) -> str | None:
    body = reply.body
    if not isinstance(body, dict) or not {"request_id", "outcome", "data", "error"} <= set(body):
        return "the reply is not in the standard envelope {request_id, outcome, data, error}"
    if expect_error:
        error = body["error"]
        if body["outcome"] != "error" or not isinstance(error, dict) or not isinstance(error.get("code"), str) or not isinstance(error.get("message"), str):
            return "an error reply needs outcome error and error.code and error.message"
    return None


def _keys(node: object) -> set[str]:
    found: set[str] = set()
    if isinstance(node, dict):
        for key, value in node.items():
            found.add(str(key).lower())
            found |= _keys(value)
    elif isinstance(node, list):
        for item in node:
            found |= _keys(item)
    return found


def run(send: Sender, key: str, group_id: str = "conformance") -> list[Result]:
    """Runs every check; a check never raises, it reports."""
    out: list[Result] = []

    def check(name: str, fn: Callable[[], str | None]) -> None:
        try:
            problem = fn()
        except Exception as error:  # noqa: BLE001
            problem = f"the call failed: {type(error).__name__}"
        out.append(Result(name, problem is None, "ok" if problem is None else problem))

    auth = {"X-API-Key": key, "Content-Type": "application/json"}
    shaped = {"external_user_id": "E-conformance", "group_id": group_id, "frames": ["QUJD", "REVG"]}

    def live() -> str | None:
        r = send("GET", "/health/live", {}, None)
        return None if r.status == 200 and (r.body or {}).get("status") == "live" else f"expected 200 {{status: live}}, got {r.status}"

    def ready() -> str | None:
        r = send("GET", "/health/ready", {}, None)
        if r.status == 200:
            return None
        return _envelope_ok(r, True) if r.status == 503 else f"expected 200 or 503, got {r.status}"

    def no_key() -> str | None:
        r = send("POST", "/v1/faces/verify", {"Content-Type": "application/json"}, shaped)
        return _envelope_ok(r, True) or (None if r.status == 401 else f"no key must be 401, got {r.status}")

    def wrong_key() -> str | None:
        r = send("POST", "/v1/faces/verify", {"X-API-Key": "fdk_wrong.not-a-key", "Content-Type": "application/json"}, shaped)
        return _envelope_ok(r, True) or (None if r.status == 401 else f"a wrong key must be 401, got {r.status}")

    def not_json() -> str | None:
        r = send("POST", "/v1/faces/verify", auth, b"this is not json")
        return _envelope_ok(r, True) or (None if r.status == 400 else f"a body that is not JSON must be 400, got {r.status}")

    def unknown_field() -> str | None:
        r = send("POST", "/v1/faces/verify", auth, {**shaped, "tenant_id": "someone-else"})
        return _envelope_ok(r, True) or (None if r.status in (400, 422) else f"a tenant in the body must be refused (400), got {r.status}")

    def unknown_route() -> str | None:
        r = send("GET", "/v1/no-such-route", auth, None)
        return _envelope_ok(r, True) or (None if r.status == 404 else f"an unknown route must be 404, got {r.status}")

    def headers_and_block() -> str | None:
        r = send("POST", "/v1/faces/verify", auth, shaped)
        missing = [h for h in SECURITY_HEADERS if h not in r.headers]
        if missing:
            return f"missing reply headers: {missing}"
        if r.status == 200:
            problem = _envelope_ok(r, False)
            data = (r.body or {}).get("data") or {}
            block = data.get("result")
            if problem or not isinstance(block, dict) or block.get("decision") not in ("matched", "not_matched") or not isinstance(block.get("message"), str):
                return problem or "a 200 verify reply needs data.result {decision, reason, message, hint}"
            if block["decision"] == "not_matched" and not block.get("reason"):
                return "a completed non-match must say why (data.result.reason)"
            bad = FORBIDDEN_RESULT_FIELDS & _keys(r.body)
            return f"attendance fields are not allowed in a reply: {sorted(bad)}" if bad else None
        if r.status in (400, 422, 403, 429):
            return _envelope_ok(r, True)
        return f"unexpected status {r.status} for a well-formed verify call"

    def rate_headers() -> str | None:
        r = send("POST", "/v1/faces/verify", auth, shaped)
        return None if "x-ratelimit-limit" in r.headers and "x-ratelimit-remaining" in r.headers else "an authenticated reply must carry X-RateLimit-Limit and X-RateLimit-Remaining"

    def erase_needs_scope() -> str | None:
        r = send("DELETE", "/v1/faces/E-conformance-never-enrolled", auth, None)
        return None if r.status in (403, 404) else f"with a key that is not made for erasing the answer must be 403 (or 404 for an unknown person), got {r.status}"

    def metrics_closed() -> str | None:
        r = send("GET", "/metrics", {}, None)
        return None if r.status in (403, 404) else f"/metrics must be closed to the public, got {r.status}"

    def docs_closed() -> str | None:
        r = send("GET", "/docs", {}, None)
        return None if r.status in (404, 403) else f"the live documentation page must be closed in production, got {r.status}"

    for name, fn in (("Liveness route answers", live), ("Readiness route answers 200 or a standard 503", ready), ("No key is 401 in the standard envelope", no_key),
                     ("A wrong key is 401", wrong_key), ("A body that is not JSON is 400", not_json), ("A tenant in the body is refused", unknown_field),
                     ("An unknown route is a standard 404", unknown_route), ("Reply headers and the terminal result block", headers_and_block),
                     ("Rate limit headers on an authenticated reply", rate_headers), ("Erasing needs its own key scope", erase_needs_scope),
                     ("The metrics text is closed to the public", metrics_closed), ("The live documentation page is closed", docs_closed)):
        check(name, fn)
    return out


def render(results: list[Result], target: str) -> str:
    lines = [f"# Conformance result for {target}\n", "| Check | Result | Detail |", "|---|---|---|"]
    lines += [f"| {r.name} | {'PASS' if r.ok else 'FAIL'} | {r.detail} |" for r in results]
    lines.append(f"\n{sum(r.ok for r in results)} of {len(results)} passed.")
    return "\n".join(lines) + "\n"


def http_sender(base: str) -> Sender:
    def send(method: str, path: str, headers: dict[str, str], body: dict | bytes | None) -> Reply:
        data = json.dumps(body).encode() if isinstance(body, dict) else body
        request = urllib.request.Request(base.rstrip("/") + path, data=data, headers=headers, method=method)  # noqa: S310  # nosec B310 (the address is given by the person running the check)
        try:
            with urllib.request.urlopen(request, timeout=20) as reply:  # noqa: S310  # nosec B310
                status, raw, got = reply.status, reply.read(), reply.headers
        except urllib.error.HTTPError as error:
            status, raw, got = error.code, error.read(), error.headers
        try:
            parsed = json.loads(raw) if raw else None
        except ValueError:
            parsed = None
        return Reply(status, {k.lower(): v for k, v in got.items()}, parsed if isinstance(parsed, dict) else None)

    return send


def main(argv: list[str]) -> int:
    if len(argv) < 2 or not argv[1].startswith("https://"):
        print("Usage: FDAPI_CONFORMANCE_KEY=<key> python -m scripts.conformance_check https://<device api address> [group id]")
        return 2
    key = os.environ.get("FDAPI_CONFORMANCE_KEY", "")
    if not key:
        print("Set FDAPI_CONFORMANCE_KEY to a key of the tenant that is being checked (it is never printed).")
        return 2
    results = run(http_sender(argv[1]), key, argv[2] if len(argv) > 2 else "conformance")
    print(render(results, argv[1]))
    return 0 if all(r.ok for r in results) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
