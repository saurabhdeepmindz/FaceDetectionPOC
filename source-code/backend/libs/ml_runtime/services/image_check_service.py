"""
@file     libs/ml_runtime/services/image_check_service.py
@module   Input handling
@description
  Checks an uploaded image by its content: type from the first bytes, size, safe name, pixel size and structure.
  In plain words: an image is accepted only if its own bytes say it is a whole JPEG, PNG or WebP of allowed size; nothing is written to disk.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/ml_runtime/services/image_check_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-008
@subtask  ST-SEC01-008-BE-02
@owasp   A03 AC-SEC-PLT-15
@owasp   A08 AC-SEC-PLT-15
"""
import re
import struct
import zlib

from config.security_settings import SecuritySettings
from libs.common import PayloadTooLargeException
from libs.ml_runtime.errors.invalid_image_exception import InvalidImageException
from libs.ml_runtime.models.checked_image_model import CheckedImage

SAFE_NAME = re.compile(r"[A-Za-z0-9._-]{1,100}\Z")
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
JPEG_NO_SIZE = {0xC4, 0xC8, 0xCC}  # markers in the SOF range that do not carry the image size


class ImageCheckService:
    """
    @class ImageCheckService
    @story US-SEC01-008
    @subtask ST-SEC01-008-BE-02
    @owasp A03 AC-SEC-PLT-15
    @owasp A08 AC-SEC-PLT-15
    In plain words: `check(data, declared_name)` returns a CheckedImage or raises PayloadTooLargeException (413: too
    many bytes, or more pixels than the cap) or InvalidImageException (400: wrong type by content, unsafe name,
    damaged). The type comes from the bytes, never from the name or the content type. The structure is read in
    memory from the file's own headers (PNG chunks with their check sums, JPEG segments, WebP chunks), so a
    damaged or cut file, a file with data after its end and a size lie are all refused; nothing is written to disk.
    Reading the pixels with OpenCV belongs to the enrolment and recognition epics (inside ml_runtime, rule B16).
    @dependencies InvalidImageException, PayloadTooLargeException, SecuritySettings
    Class RTM: US-SEC01-008 | ST-SEC01-008-BE-02 | no contract | A03 AC-SEC-PLT-15; A08 AC-SEC-PLT-15
    """

    def __init__(self, settings: SecuritySettings | None = None) -> None:
        s = settings if settings is not None else SecuritySettings.from_environment()
        self._max_bytes = s.max_image_megabytes * 1024 * 1024
        self._max_side = s.max_image_pixels

    def check(self, data: object, declared_name: object) -> CheckedImage:
        """
        @method ImageCheckService.check
        @story US-SEC01-008
        Order: bytes and name are the right kind of value; size (413); type from the first bytes; name; size in
        pixels (413); structure (400).
        """
        if not isinstance(data, (bytes, bytearray)) or not data:
            raise InvalidImageException()
        if len(data) > self._max_bytes:
            raise PayloadTooLargeException()
        blob = bytes(data)
        kind = self._kind(blob)
        if not isinstance(declared_name, str) or not SAFE_NAME.match(declared_name) or set(declared_name) == {"."}:
            raise InvalidImageException()
        width, height = {"png": self._png, "jpeg": self._jpeg, "webp": self._webp}[kind](blob)
        if not (0 < width and 0 < height):
            raise InvalidImageException()
        if width > self._max_side or height > self._max_side:
            raise PayloadTooLargeException()
        return CheckedImage(kind=kind, width=width, height=height, data=blob)

    @staticmethod
    def _kind(blob: bytes) -> str:
        if blob.startswith(PNG_SIGNATURE):
            return "png"
        if blob.startswith(b"\xff\xd8\xff"):
            return "jpeg"
        if blob[:4] == b"RIFF" and blob[8:12] == b"WEBP":
            return "webp"
        raise InvalidImageException()

    @staticmethod
    def _png(blob: bytes) -> tuple[int, int]:
        pos, size, seen_data, size_pair = 8, len(blob), False, (0, 0)
        first = True
        while pos + 12 <= size:
            length, kind = struct.unpack(">I4s", blob[pos : pos + 8])
            end = pos + 12 + length
            if end > size:
                raise InvalidImageException()
            body = blob[pos + 8 : pos + 8 + length]
            (crc,) = struct.unpack(">I", blob[end - 4 : end])
            if zlib.crc32(kind + body) != crc:
                raise InvalidImageException()
            if first:
                if kind != b"IHDR" or length != 13:
                    raise InvalidImageException()
                size_pair, first = struct.unpack(">II", body[:8]), False
            seen_data = seen_data or kind == b"IDAT"
            if kind == b"IEND":
                if end != size or not seen_data:
                    raise InvalidImageException()
                return size_pair
            pos = end
        raise InvalidImageException()

    @staticmethod
    def _jpeg(blob: bytes) -> tuple[int, int]:
        if blob[-2:] != b"\xff\xd9":
            raise InvalidImageException()
        pos, size, found = 2, len(blob), None
        while pos + 4 <= size:
            if blob[pos] != 0xFF:
                raise InvalidImageException()
            marker = blob[pos + 1]
            if marker == 0xFF:
                pos += 1
                continue
            (length,) = struct.unpack(">H", blob[pos + 2 : pos + 4])
            if length < 2 or pos + 2 + length > size:
                raise InvalidImageException()
            if 0xC0 <= marker <= 0xCF and marker not in JPEG_NO_SIZE:
                if length < 8:
                    raise InvalidImageException()
                height, width = struct.unpack(">HH", blob[pos + 5 : pos + 9])
                found = (width, height)
            if marker == 0xDA:
                if found is None:
                    raise InvalidImageException()
                return found
            pos += 2 + length
        raise InvalidImageException()

    @staticmethod
    def _webp(blob: bytes) -> tuple[int, int]:
        if len(blob) < 30 or struct.unpack("<I", blob[4:8])[0] + 8 != len(blob):
            raise InvalidImageException()
        chunk = blob[12:16]
        if chunk == b"VP8 ":
            if blob[23:26] != b"\x9d\x01\x2a":
                raise InvalidImageException()
            width, height = struct.unpack("<HH", blob[26:30])
            return width & 0x3FFF, height & 0x3FFF
        if chunk == b"VP8L":
            if blob[20] != 0x2F:
                raise InvalidImageException()
            (bits,) = struct.unpack("<I", blob[21:25])
            return (bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1
        if chunk == b"VP8X":
            return int.from_bytes(blob[24:27], "little") + 1, int.from_bytes(blob[27:30], "little") + 1
        raise InvalidImageException()
