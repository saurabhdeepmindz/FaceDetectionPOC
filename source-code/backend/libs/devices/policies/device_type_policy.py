"""
@file     libs/devices/policies/device_type_policy.py
@module   Device registry
@description
  The device types and what each one can do.
  In plain words: a device type is registered here with its profile (how many photos it sends, whether it has infrared, how it signs in); a new kind of device is one more entry.
@author   Project team
@version  0.1.0
@lld      EPIC-API-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API10-001, US-API10-002
@subtask  ST-API10-001-BE-02
@contract C-API10-01
@owasp   A04
"""
import re
from dataclasses import dataclass

NAME_FORM = re.compile(r"[^\x00-\x1f\x7f\u2028\u2029\u202a-\u202e\u2066-\u2069]{2,80}\Z")


@dataclass(frozen=True)
class DeviceType:
    """One kind of device and its profile."""

    key: str
    name: str
    tier: int  # 2 sends a burst of photos, 1 sends a single photo (weaker)
    photos: int
    infrared: bool
    credential: str

    def as_dict(self) -> dict[str, object]:
        return {"key": self.key, "name": self.name, "tier": self.tier, "photos": self.photos, "infrared": self.infrared, "credential": self.credential}


TYPES: tuple[DeviceType, ...] = (
    DeviceType("usb_camera", "USB camera on a PC", 2, 3, False, "device_key"),
    DeviceType("ip_camera", "IP camera", 2, 3, False, "device_key"),
    DeviceType("vendor_terminal", "Vendor terminal", 1, 1, False, "device_key"),
    DeviceType("mobile", "Mobile phone", 1, 1, False, "device_key"),
)
BY_KEY = {t.key: t for t in TYPES}


class DeviceTypePolicy:
    """
    @class DeviceTypePolicy
    @story US-API10-001, US-API10-002
    @subtask ST-API10-001-BE-02
    @contract C-API10-01
    @owasp A04
    In plain words: `find` gives the type or None; `check_name` says whether a device name is 2 to 80 printable characters (no control or direction characters).
    @dependencies none
    Class RTM: US-API10-001 | ST-API10-001-BE-02 | C-API10-01 | A04
    """

    @staticmethod
    def find(key: object) -> DeviceType | None:
        return BY_KEY.get(key) if isinstance(key, str) else None

    @staticmethod
    def check_name(name: object) -> str | None:
        """The trimmed name, or None when it is not acceptable."""
        text = name.strip() if isinstance(name, str) else ""
        return text if NAME_FORM.match(text) else None
