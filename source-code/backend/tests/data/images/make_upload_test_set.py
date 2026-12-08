"""
@file     tests/data/images/make_upload_test_set.py
@module   Input handling
@description
  Builds the upload test set: valid, wrong type, oversize, unsafe name and damaged images, in memory or as files in a folder.
  In plain words: every upload case of the story, with the outcome it must have; no real picture, no real person.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/data/images/make_upload_test_set.py
@lld-synced v0.1
@status   built
@story    US-SEC01-008
@subtask  ST-SEC01-008-BE-04
"""
import struct
import zlib
from dataclasses import dataclass
from pathlib import Path

OK, INVALID, TOO_LARGE = "accepted", "INVALID_IMAGE", "PAYLOAD_TOO_LARGE"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


@dataclass(frozen=True)
class UploadCase:
    """One upload: the bytes, the name the sender gives, and what must happen."""

    name: str
    data: bytes
    declared_name: str
    outcome: str


def _chunk(kind: bytes, body: bytes) -> bytes:
    return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body))


def png(width: int = 8, height: int = 8) -> bytes:
    """A small structure-valid PNG (grey pixels) of the given size; the pixel rows are short for big sizes."""
    header = struct.pack(">IIBBBBB", width, height, 8, 0, 0, 0, 0)
    rows = b"".join(b"\x00" + b"\x80" * min(width, 64) for _ in range(min(height, 8)))
    return PNG_SIGNATURE + _chunk(b"IHDR", header) + _chunk(b"IDAT", zlib.compress(rows)) + _chunk(b"IEND", b"")


def jpeg(width: int = 8, height: int = 8) -> bytes:
    """A small structure-valid JPEG: start, size header, scan header, a few data bytes, end."""
    sof = b"\xff\xc0" + struct.pack(">HBHHB", 11, 8, height, width, 1) + b"\x01\x11\x00"
    sos = b"\xff\xda" + struct.pack(">HB", 8, 1) + b"\x01\x00\x00\x3f\x00"
    return b"\xff\xd8" + b"\xff\xe0\x00\x10JFIF\x00\x01\x01\x00\x00\x01\x00\x01\x00\x00" + sof + sos + b"\x12\x34\x56\xff\xd9"


def webp(width: int = 8, height: int = 8) -> bytes:
    """A small structure-valid lossless WebP header of the given size."""
    bits = (width - 1) | ((height - 1) << 14)
    body = b"VP8L" + struct.pack("<I", 10) + b"\x2f" + struct.pack("<I", bits) + b"\x00" * 5
    return b"RIFF" + struct.pack("<I", 4 + len(body)) + b"WEBP" + body


class UploadTestSetBuilder:
    """
    @class UploadTestSetBuilder
    @story US-SEC01-008
    @subtask ST-SEC01-008-BE-04
    In plain words: `cases()` lists every upload case with the outcome it must have; `build(folder)` also writes
    each case as a file, so a person can open it. Sizes follow the default settings (12 MB, 1280 pixels).
    @dependencies none
    Class RTM: US-SEC01-008 | ST-SEC01-008-BE-04 | no contract
    """

    LIMIT_BYTES = 12 * 1024 * 1024
    LIMIT_SIDE = 1280

    def cases(self) -> list[UploadCase]:
        """
        @method UploadTestSetBuilder.cases
        @story US-SEC01-008
        """
        good = [("valid_png", png(), "face.png"), ("valid_jpeg", jpeg(), "face.jpg"), ("valid_webp", webp(), "face.webp"),
                ("valid_png_at_pixel_cap", png(self.LIMIT_SIDE, self.LIMIT_SIDE), "cap.png"),
                ("png_named_jpg_is_taken_by_content", png(), "photo.jpg")]
        out = [UploadCase(n, d, name, OK) for n, d, name in good]
        wrong = [("exe_named_jpg", b"MZ\x90\x00" + b"\x00" * 200, "face.jpg"),
                 ("text_named_png", b"hello, not an image at all", "face.png"),
                 ("gif_named_jpg", b"GIF89a" + b"\x00" * 40, "face.jpg"),
                 ("svg_named_png", b"<svg xmlns='http://www.w3.org/2000/svg'><script>alert(1)</script></svg>", "face.png"),
                 ("html_named_jpg", b"<html><script>alert(1)</script></html>", "face.jpg"),
                 ("pdf_named_png", b"%PDF-1.7\n%\xe2\xe3\xcf\xd3\n", "face.png"),
                 ("empty_file", b"", "face.png")]
        out += [UploadCase(n, d, name, INVALID) for n, d, name in wrong]
        out.append(UploadCase("one_byte_over_the_limit", png() + b"\x00" * (self.LIMIT_BYTES - len(png()) + 1), "big.png", TOO_LARGE))
        out.append(UploadCase("exactly_the_limit_is_not_oversize", self._padded_jpeg(self.LIMIT_BYTES), "edge.jpg", OK))
        out.append(UploadCase("tiny_file_declaring_huge_pixels", png(30000, 30000), "bomb.png", TOO_LARGE))
        out.append(UploadCase("one_pixel_over_the_cap", png(self.LIMIT_SIDE + 1, 8), "wide.png", TOO_LARGE))
        for n, d in [("jpeg_huge_pixels", jpeg(65000, 65000)), ("webp_huge_pixels", webp(16000, 16000))]:
            out.append(UploadCase(n, d, "bomb.img", TOO_LARGE))
        unsafe = ["../../etc/passwd", "..\\..\\windows\\win.ini", "face.png\r\nX-Injected: 1", "face.png\x00.exe", "a b.png", "face.png;rm -rf",
                  "<script>.png", "", "..", ".", "x" * 101, "caf\u00e9.png", "face.png/", "C:face.png", "%2e%2e%2fface.png"]
        out += [UploadCase(f"unsafe_name_{i}", png(), name, INVALID) for i, name in enumerate(unsafe)]
        whole = png()
        damaged = [("png_cut_short", whole[:-20]), ("png_without_end", whole[:-12]), ("png_bad_check_sum", whole[:40] + b"\x00" + whole[41:]),
                   ("png_data_after_end", whole + b"TRAILING-DATA-AFTER-THE-END"), ("png_header_only", PNG_SIGNATURE),
                   ("png_no_image_data", PNG_SIGNATURE + _chunk(b"IHDR", struct.pack(">IIBBBBB", 8, 8, 8, 0, 0, 0, 0)) + _chunk(b"IEND", b"")),
                   ("jpeg_no_end", jpeg()[:-2]), ("jpeg_cut_before_size", jpeg()[:12] + b"\xff\xd9"), ("jpeg_start_only", b"\xff\xd8\xff"),
                   ("jpeg_scan_before_size", b"\xff\xd8" + b"\xff\xda" + struct.pack(">HB", 8, 1) + b"\x01\x00\x00\x3f\x00" + b"\xff\xd9"),
                   ("webp_wrong_riff_size", webp()[:4] + struct.pack("<I", 999) + webp()[8:]), ("webp_cut_short", webp()[:20]),
                   ("webp_unknown_chunk", webp()[:12] + b"ABCD" + webp()[16:]), ("jpeg_zero_size", jpeg(0, 0)), ("png_zero_size", png(0, 8))]
        out += [UploadCase(n, d, "face.png", INVALID) for n, d in damaged]
        return out

    def build(self, folder: Path) -> dict[str, Path]:
        """
        @method UploadTestSetBuilder.build
        @story US-SEC01-008
        Writes one file for every case whose name is safe to use as a file name (the unsafe names are used as the
        declared name only, never on disk). Returns case name to path.
        """
        folder.mkdir(parents=True, exist_ok=True)
        written: dict[str, Path] = {}
        for case in self.cases():
            path = folder / f"{case.name}.bin"
            path.write_bytes(case.data)
            written[case.name] = path
        return written

    @staticmethod
    def _padded_jpeg(total: int) -> bytes:
        """A JPEG of exactly `total` bytes: a comment segment (up to 65533 bytes) repeated before the size header."""
        base = jpeg()
        pad = total - len(base)
        comment = b""
        while pad > 0:
            take = pad if pad <= 65537 else (65537 if pad - 65537 >= 4 else pad - 4)
            comment += b"\xff\xfe" + struct.pack(">H", take - 2) + b"\x00" * (take - 4)
            pad -= take
        return base[:2] + comment + base[2:]
