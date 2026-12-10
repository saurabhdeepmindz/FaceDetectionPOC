"""
Keeps the device key. The operating system's credential store (Windows Credential Manager, macOS Keychain, Linux Secret Service)
is used when the `keyring` package is installed; otherwise a file readable only by the user is used and the agent says so.
The key is never printed, logged or passed on the command line.
"""
from __future__ import annotations

import json
import os
import stat
from pathlib import Path

SERVICE = "fdapi-capture-agent"


class CredentialStoreError(Exception):
    pass


class CredentialStore:
    """`save`, `load`, `forget` of one record: the device key and the addresses that go with it."""

    def __init__(self, folder: str | Path | None = None, use_keyring: bool = True) -> None:
        self._folder = Path(folder) if folder else Path(os.environ.get("FDAPI_AGENT_HOME", Path.home() / ".fdapi-agent"))
        self._keyring = None
        if use_keyring:
            try:
                import keyring

                self._keyring = keyring
            except ImportError:
                self._keyring = None

    @property
    def where(self) -> str:
        return "the operating system credential store" if self._keyring is not None else f"a private file in {self._folder}"

    def save(self, record: dict[str, str]) -> None:
        text = json.dumps(record)
        if self._keyring is not None:
            self._keyring.set_password(SERVICE, "device", text)
            return
        self._folder.mkdir(parents=True, exist_ok=True)
        path = self._folder / "device.json"
        path.write_text(text, encoding="utf8")
        try:
            path.chmod(stat.S_IRUSR | stat.S_IWUSR)  # no effect on Windows, where the folder of the user is private already
        except OSError:
            pass

    def load(self) -> dict[str, str] | None:
        if self._keyring is not None:
            text = self._keyring.get_password(SERVICE, "device")
        else:
            path = self._folder / "device.json"
            text = path.read_text(encoding="utf8") if path.exists() else None
        if not text:
            return None
        try:
            record = json.loads(text)
        except ValueError as error:
            raise CredentialStoreError("The stored device key is damaged. Pair the device again.") from error
        return record if isinstance(record, dict) and record.get("device_key") else None

    def forget(self) -> None:
        if self._keyring is not None:
            try:
                self._keyring.delete_password(SERVICE, "device")
            except Exception:  # noqa: BLE001 - nothing stored is fine
                pass
        else:
            (self._folder / "device.json").unlink(missing_ok=True)
