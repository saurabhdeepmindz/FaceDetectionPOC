"""
@file     libs/observability/services/log_masking_service.py
@module   Observability
@description
  A logging filter: masks sensitive fields and token-shaped text, removes line breaks, drops images and vectors.
  In plain words: whatever is logged comes out safe and on one line.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/observability/services/log_masking_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-017, US-SEC01-006
@subtask  ST-SEC01-017-BE-02
"""
import logging
import re
from collections.abc import Mapping
from typing import Any

from libs.common import MASK, LineBreakSanitizerService, SensitiveFieldPolicy

WITHHELD = "[log message withheld]"
_STANDARD = frozenset(vars(logging.LogRecord("n", 0, "f", 0, "", None, None))) | {"message", "asctime"}
_PAIR = re.compile(r"""(?P<name>[A-Za-z][\w-]*)(?P<sep>\s*[=:]\s*)(?P<value>"[^"]*"|'[^']*'|[^\s,;&}\]]+)""")
_PATTERNS = (
    re.compile(r"data:image/[a-z+]+;base64,[A-Za-z0-9+/=]+"),
    re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._~+/\-=]+"),
    re.compile(r"\beyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}"),
    re.compile(r"\b[A-Za-z0-9_-]{4,64}\.[A-Za-z0-9_-]{20,}\b"),
    re.compile(r"\b[0-9a-fA-F]{32,}\b"),
    re.compile(r"[A-Za-z0-9+/]{100,}={0,2}"),
    re.compile(r"(?:-?\d+(?:\.\d+)?\s*,?\s+){63,}-?\d+(?:\.\d+)?"),
    re.compile(r"(?<=://)[^\s:/@]+:[^\s@/]+(?=@)"),
)


class LogMaskingService(logging.Filter):
    """
    @class LogMaskingService
    @story US-SEC01-017, US-SEC01-006
    @subtask ST-SEC01-017-BE-02
    @owasp A02 AC-SEC-PLT-48
    In plain words: masks sensitive fields, removes line breaks, never logs images, templates, passwords, keys, codes or tokens.
    @dependencies LineBreakSanitizerService.clean, SensitiveFieldPolicy
    Class RTM: US-SEC01-017, US-SEC01-006 | ST-SEC01-017-BE-02 | no contract | A02 AC-SEC-PLT-48
    """

    def __init__(self, policy: SensitiveFieldPolicy | None = None,
                 sanitizer: LineBreakSanitizerService | None = None) -> None:
        super().__init__()
        self._policy = policy or SensitiveFieldPolicy()
        self._clean = sanitizer or LineBreakSanitizerService()

    def filter(self, record: logging.LogRecord) -> bool:
        """
        @method LogMaskingService.filter
        @story US-SEC01-017, US-SEC01-006
        Rewrites the record in place and lets it through; on any failure the message is withheld, not logged raw.
        """
        try:
            record.msg = self.mask_text(self._message(record))
            record.args = None
            self._mask_extras(record)
        except Exception:  # noqa: BLE001
            record.msg, record.args = WITHHELD, None
        return True

    def mask_text(self, text: Any) -> str:
        """Masks `name=value` pairs of sensitive names and token-shaped strings; removes line breaks."""
        out = self._clean.clean(text)
        out = _PAIR.sub(self._mask_pair, out)
        for pattern in _PATTERNS:
            out = pattern.sub(MASK, out)
        return out

    def _message(self, record: logging.LogRecord) -> str:
        args = record.args
        if isinstance(args, Mapping):
            args = self._policy.strip(args)
        elif isinstance(args, tuple):
            args = tuple(self._arg(a) for a in args)
        record.args = args
        return record.getMessage()

    def _arg(self, value: Any) -> Any:
        if isinstance(value, Mapping):
            return self._policy.strip(value)
        if isinstance(value, bytes | bytearray | memoryview):
            return MASK
        return value

    def _mask_pair(self, match: re.Match) -> str:
        if self._policy.is_sensitive(match["name"]):
            return f"{match['name']}{match['sep']}{MASK}"
        return match[0]

    def _mask_extras(self, record: logging.LogRecord) -> None:
        for name, value in list(vars(record).items()):
            if name in _STANDARD:
                continue
            setattr(record, name, self._extra(name, value))

    def _extra(self, name: str, value: Any) -> Any:
        if self._policy.is_sensitive(name) or isinstance(value, bytes | bytearray | memoryview):
            return MASK
        if isinstance(value, Mapping):
            return self._policy.strip(value)
        if isinstance(value, str):
            return self.mask_text(value)
        return value
