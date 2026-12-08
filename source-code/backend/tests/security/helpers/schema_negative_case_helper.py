"""
@file     tests/security/helpers/schema_negative_case_helper.py
@module   Input handling
@description
  Builds wrong-type, wrong-length, wrong-format, out-of-range, missing, unknown-field and control-character cases from a JSON schema.
  In plain words: give it the schema of a request body and it hands back one broken copy of a valid body for each way the schema can be broken.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/helpers/schema_negative_case_helper.py
@lld-synced v0.1
@status   built
@story    US-SEC01-005
@subtask  ST-SEC01-005-BE-07
"""
import copy
from dataclasses import dataclass
from typing import Any

DEFAULT_MAX_STRING = 1024  # StrictRequestModel limit for a string without its own
SAMPLES = {"uuid": "11111111-1111-4111-8111-111111111111", "date-time": "2026-06-01T10:00:00Z", "date": "2026-06-01"}
BAD_FORMAT = {"uuid": "not-a-uuid", "date-time": "yesterday-ish", "date": "31/31/2026"}


@dataclass(frozen=True)
class NegativeCase:
    """One broken request body: the field path, a short label, the body, and the value that was put in."""

    field: str
    label: str
    body: dict[str, Any]
    bad_value: Any = None


class SchemaNegativeCaseHelper:
    """
    @class SchemaNegativeCaseHelper
    @story US-SEC01-005
    @subtask ST-SEC01-005-BE-07
    In plain words: builds wrong type, length, format, range cases. `valid_body(schema)` is a body that passes;
    `cases_for(schema)` is that body broken in one place at a time (and in nested objects, with a dotted path).
    @dependencies none
    Class RTM: US-SEC01-005 | ST-SEC01-005-BE-07 | no contract
    """

    def valid_body(self, schema: dict[str, Any], root: dict[str, Any] | None = None) -> dict[str, Any]:
        """
        @method SchemaNegativeCaseHelper.valid_body
        @story US-SEC01-005
        A body with every required field set to a value that the schema accepts.
        """
        root = root or schema
        node = self._resolve(schema, root)
        props = node.get("properties", {})
        return {name: self._valid(props[name], root) for name in node.get("required", []) if name in props}

    def cases_for(self, openapi_schema: dict[str, Any]) -> list[NegativeCase]:
        """
        @method SchemaNegativeCaseHelper.cases_for
        @story US-SEC01-005
        Every way the schema can be broken, one change at a time. Fields that are not required are given a valid
        value first, so each of them can be broken too.
        """
        root = openapi_schema
        base = self._full_body(root, root)
        cases: list[NegativeCase] = []
        self._walk(self._resolve(root, root), root, base, [], cases)
        node = self._resolve(root, root)
        if node.get("additionalProperties") is False:
            cases.append(NegativeCase("unexpected_field", "unknown_field", {**base, "unexpected_field": 1}, 1))
        return cases

    # ---- building values
    def _full_body(self, schema: dict[str, Any], root: dict[str, Any]) -> dict[str, Any]:
        node = self._resolve(schema, root)
        return {name: self._valid(prop, root) for name, prop in node.get("properties", {}).items()}

    def _valid(self, prop: dict[str, Any], root: dict[str, Any]) -> Any:
        prop = self._resolve(prop, root)
        if "enum" in prop:
            return prop["enum"][0]
        if "const" in prop:
            return prop["const"]
        kind = prop.get("type")
        if kind is None and "anyOf" in prop:
            options = [o for o in prop["anyOf"] if o.get("type") != "null"]
            return self._valid(options[0], root) if options else None
        if kind == "string":
            return SAMPLES.get(prop.get("format", ""), "a" * max(prop.get("minLength", 1), 3))
        if kind in ("integer", "number"):
            return prop.get("minimum", prop.get("exclusiveMinimum", 0) + 1 if "exclusiveMinimum" in prop else 1)
        if kind == "boolean":
            return True
        if kind == "array":
            return []
        if kind == "object":
            return self._full_body(prop, root)
        return None

    # ---- breaking values
    def _walk(self, node: dict[str, Any], root: dict[str, Any], base: dict[str, Any], path: list[str], out: list[NegativeCase]) -> None:
        for name, raw in node.get("properties", {}).items():
            prop = self._resolve(raw, root)
            where = [*path, name]
            dotted = ".".join(where)
            if "anyOf" in prop and "type" not in prop:
                options = [o for o in prop["anyOf"] if o.get("type") != "null"]
                prop = self._resolve(options[0], root) if options else prop
            if prop.get("type") == "object":
                self._walk(prop, root, base, where, out)
            for label, bad in self._breaks(prop):
                out.append(NegativeCase(dotted, label, self._set(base, where, bad), bad))
            if name in node.get("required", []) and not path:
                body = copy.deepcopy(base)
                body.pop(name, None)
                out.append(NegativeCase(dotted, "missing_required", body, None))

    def _breaks(self, prop: dict[str, Any]) -> list[tuple[str, Any]]:
        kind, found = prop.get("type"), []
        if kind == "string":
            found.append(("wrong_type", ["not", "a", "string"]))
            longest = prop.get("maxLength", DEFAULT_MAX_STRING)
            found.append(("too_long", "x" * (longest + 1)))
            if prop.get("minLength", 0) > 0:
                found.append(("too_short", "x" * (prop["minLength"] - 1)))
            if prop.get("format") in BAD_FORMAT:
                found.append(("bad_format", BAD_FORMAT[prop["format"]]))
            if "enum" not in prop and "format" not in prop:
                found.append(("control_character", "ok\u0000ok"))
            if "enum" in prop:
                found.append(("not_in_list", "not-in-the-list"))
        elif kind in ("integer", "number"):
            found.append(("wrong_type", "not-a-number"))
            if "minimum" in prop:
                found.append(("below_range", prop["minimum"] - 1))
            if "maximum" in prop:
                found.append(("above_range", prop["maximum"] + 1))
        elif kind == "boolean":
            found.append(("wrong_type", "maybe"))
        elif kind == "array":
            found.append(("wrong_type", "text instead of a list"))
            if "maxItems" in prop:
                found.append(("too_many_items", [(prop.get("items", {}).get("type") == "string" and "a") or 1] * (prop["maxItems"] + 1)))
        elif kind == "object":
            found.append(("wrong_type", "text instead of an object"))
        return found

    @staticmethod
    def _set(base: dict[str, Any], path: list[str], value: Any) -> dict[str, Any]:
        body = copy.deepcopy(base)
        cursor = body
        for part in path[:-1]:
            cursor = cursor[part]
        cursor[path[-1]] = value
        return body

    @staticmethod
    def _resolve(node: dict[str, Any], root: dict[str, Any]) -> dict[str, Any]:
        while isinstance(node, dict) and "$ref" in node:
            target: Any = root
            for part in node["$ref"].lstrip("#/").split("/"):
                target = target[part]
            node = target
        return node
