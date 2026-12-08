"""
@file     scripts/export_openapi.py
@module   API documentation
@description
  Builds both apps in the test profile and writes one OpenAPI 3 file per API (no live server, no secret, no real address).
  Every operation gets the standard failure body as its default answer.
  In plain words: writes the two files that describe the APIs, the same for every run.
@author   Deepmindz
@version  0.1.0
@lld      EPIC-SEC-01
@lld-synced v0.1
@status   built
@story    US-SEC01-026
@subtask  SW-1

Usage: python -m scripts.export_openapi [output folder]   (default: ../../docs/openapi from backend/)
"""
import importlib
import json
import sys
from pathlib import Path
from typing import Any

from config.security_settings import SecuritySettings

APPS = {"admin-api": "apps.admin_api.main", "recognition-api": "apps.recognition_api.main"}
ERROR_BODY = {
    "type": "object",
    "required": ["error"],
    "properties": {
        "error": {
            "type": "object",
            "required": ["code", "message", "fields"],
            "properties": {
                "code": {"type": "string"},
                "message": {"type": "string"},
                "fields": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {"name": {"type": "string"}, "message": {"type": "string"}},
                    },
                },
            },
        }
    },
}
DEFAULT_ANSWER = {
    "description": "Standard failure body",
    "content": {"application/json": {"schema": {"$ref": "#/components/schemas/ErrorBody"}}},
}
METHODS = {"get", "put", "post", "delete", "patch", "options", "head", "trace"}


def build_app(name: str) -> Any:
    """Builds one app in the test profile (nothing is started)."""
    module = importlib.import_module(APPS[name])
    return module.create_app(SecuritySettings(environment="test"))


def describe(name: str) -> dict[str, Any]:
    """The OpenAPI document of one app with the standard failure body added to every operation."""
    spec = build_app(name).openapi()
    spec.setdefault("components", {}).setdefault("schemas", {})["ErrorBody"] = ERROR_BODY
    for operations in spec.get("paths", {}).values():
        for method, operation in operations.items():
            if method in METHODS:
                operation.setdefault("responses", {})["default"] = DEFAULT_ANSWER
    return spec


def export_all(folder: Path | str) -> list[Path]:
    """Writes `<name>.json` for each API into the folder and returns the paths."""
    out = Path(folder)
    out.mkdir(parents=True, exist_ok=True)
    written = []
    for name in APPS:
        path = out / f"{name}.json"
        path.write_text(json.dumps(describe(name), indent=2, sort_keys=True) + "\n", encoding="utf-8")
        written.append(path)
    return written


def main(argv: list[str]) -> int:
    folder = argv[1] if len(argv) > 1 else "../../docs/openapi"
    for path in export_all(folder):
        print("wrote", path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
