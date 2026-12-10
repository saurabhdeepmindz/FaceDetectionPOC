"""
Where the photos come from. One interface, so another camera kind (RTSP, a vendor SDK) is one more class and nothing else changes.
UsbCameraSource needs OpenCV (pip install opencv-python-headless); FolderSource reads JPEG files and is for demos and tests.
"""
from __future__ import annotations

import time
from abc import ABC, abstractmethod
from pathlib import Path


class FrameSourceError(Exception):
    """The camera could not be opened or gave no picture; the message is safe to show."""


class FrameSource(ABC):
    @abstractmethod
    def burst(self, count: int, gap_seconds: float) -> list[bytes]:
        """`count` JPEG pictures, `gap_seconds` apart."""

    def close(self) -> None:  # pragma: no cover - nothing to release by default
        return None


class UsbCameraSource(FrameSource):
    def __init__(self, index: int = 0, width: int = 1280, height: int = 720, quality: int = 90) -> None:
        try:
            import cv2  # imported here so the rest of the agent runs without OpenCV
        except ImportError as error:
            raise FrameSourceError("The camera needs OpenCV: pip install opencv-python-headless") from error
        self._cv2, self._quality = cv2, quality
        self._camera = cv2.VideoCapture(index)
        if not self._camera.isOpened():
            raise FrameSourceError(f"Camera {index} could not be opened. Is another program using it?")
        self._camera.set(cv2.CAP_PROP_FRAME_WIDTH, width)
        self._camera.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
        for _ in range(5):  # the first pictures are dark while the camera adjusts
            self._camera.read()

    def burst(self, count: int, gap_seconds: float) -> list[bytes]:
        pictures: list[bytes] = []
        for number in range(count):
            ok, frame = self._camera.read()
            if not ok:
                raise FrameSourceError("The camera gave no picture.")
            ok, jpeg = self._cv2.imencode(".jpg", frame, [self._cv2.IMWRITE_JPEG_QUALITY, self._quality])
            if not ok:
                raise FrameSourceError("A picture could not be encoded.")
            pictures.append(jpeg.tobytes())
            if number < count - 1:
                time.sleep(gap_seconds)
        return pictures

    def close(self) -> None:
        self._camera.release()


class FolderSource(FrameSource):
    """Takes the JPEG files of a folder in name order, round and round. For a demo or a test without a camera."""

    def __init__(self, folder: str | Path) -> None:
        self._files = sorted(Path(folder).glob("*.jpg")) + sorted(Path(folder).glob("*.jpeg"))
        if not self._files:
            raise FrameSourceError(f"No .jpg files in {folder}.")
        self._next = 0

    def burst(self, count: int, gap_seconds: float) -> list[bytes]:
        out = []
        for _ in range(count):
            out.append(self._files[self._next % len(self._files)].read_bytes())
            self._next += 1
        return out
