"""
The coloured screen of the flash check (R117). The server hands out four colours with a challenge; the agent shows each one full screen, takes one photo while it is lit, and
the server checks that the face took on the colour. `TkFlashScreen` needs a display and Python's tkinter; `NullFlashScreen` shows nothing (tests, or a PC without a screen).
"""
from __future__ import annotations

from abc import ABC, abstractmethod

COLOURS = {"red": "#ff0000", "green": "#00ff00", "blue": "#0000ff", "yellow": "#ffff00", "white": "#ffffff"}  # the five names the server may use


class FlashScreenError(Exception):
    """The coloured screen could not be opened; the message is safe to show."""


class FlashScreen(ABC):
    @abstractmethod
    def show(self, colour: str) -> None:
        """Fill the screen with the named colour and keep it until the next call or `close`."""

    def close(self) -> None:  # pragma: no cover - nothing to release by default
        return None


class NullFlashScreen(FlashScreen):
    def show(self, colour: str) -> None:
        if colour not in COLOURS:
            raise FlashScreenError(f"Unknown colour {colour!r}.")


class TkFlashScreen(FlashScreen):
    """A full-screen window of one colour. Opened on the first `show`, closed by `close`."""

    def __init__(self) -> None:
        self._root = None

    def _open(self):
        try:
            import tkinter
        except ImportError as error:
            raise FlashScreenError("The flash screen needs tkinter (it comes with Python on Windows).") from error
        try:
            root = tkinter.Tk()
        except tkinter.TclError as error:
            raise FlashScreenError("No screen is available for the flash colours.") from error
        root.attributes("-fullscreen", True)
        root.attributes("-topmost", True)
        root.configure(cursor="none")
        return root

    def show(self, colour: str) -> None:
        if colour not in COLOURS:
            raise FlashScreenError(f"Unknown colour {colour!r}.")
        if self._root is None:
            self._root = self._open()
        self._root.configure(bg=COLOURS[colour])
        self._root.update_idletasks()
        self._root.update()

    def close(self) -> None:
        if self._root is not None:
            try:
                self._root.destroy()
            finally:
                self._root = None
