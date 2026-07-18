"""Marlin / U8Glib-style splash binary ASCII ↔ monochrome BMP.

Binary format (one image row per line)::

    B11110000,B00001111,
    B00000000,B11111111

Each ``Bxxxxxxxx`` group is 8 horizontal pixels (MSB = leftmost).
``1`` = lit/white pixel, ``0`` = dark/black pixel.
"""

from __future__ import annotations

import re
from io import BytesIO
from typing import Literal

from PIL import Image

# B followed by 1–8 bits (partial last group allowed on input)
_B_GROUP = re.compile(r"B([01]{1,8})", re.IGNORECASE)

FormatName = Literal["bmp", "binary"]


class ConversionError(ValueError):
    """Invalid splash binary or BMP input."""


def detect_format(data: bytes) -> FormatName:
    """Return ``'bmp'`` if data starts with BMP magic, else ``'binary'``."""
    if len(data) >= 2 and data[:2] == b"BM":
        return "bmp"
    return "binary"


def parse_binary_splash(data: bytes) -> list[list[int]]:
    """Parse Marlin splash ASCII into a 2D list of 0/1 pixels (row-major).

    Accepts ``B`` groups, commas, whitespace, and optional trailing commas.
    Raises :class:`ConversionError` on empty or ragged input.
    """
    if not data:
        raise ConversionError("Empty input: expected Marlin splash binary text")

    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ConversionError(
            f"Input is not valid UTF-8 text (not a BMP and not splash binary): {exc}"
        ) from exc

    rows: list[list[int]] = []
    for lineno, raw_line in enumerate(text.splitlines(), start=1):
        line = raw_line.strip()
        if not line:
            continue
        groups = _B_GROUP.findall(line)
        if not groups:
            # Fallback: strip to 0/1 only (tolerates missing B prefixes)
            bits = [c for c in line if c in "01"]
            if not bits:
                raise ConversionError(
                    f"Line {lineno}: no pixel bits found (expected Bxxxxxxxx groups)"
                )
            row = [int(b) for b in bits]
        else:
            row = [int(b) for g in groups for b in g]
        rows.append(row)

    if not rows:
        raise ConversionError("No pixel rows found in splash binary input")

    width = len(rows[0])
    if width == 0:
        raise ConversionError("First row has zero width")

    for i, row in enumerate(rows):
        if len(row) != width:
            raise ConversionError(
                f"Ragged rows: row 1 has width {width}, "
                f"row {i + 1} has width {len(row)}"
            )

    return rows


def pixels_to_binary(rows: list[list[int]], *, pad_to_byte: bool = True) -> str:
    """Encode 0/1 pixel rows as Marlin splash ASCII text.

    When ``pad_to_byte`` is True (default), each row is padded on the right
    with zeros so its length is a multiple of 8 (firmware byte alignment).
    """
    if not rows:
        raise ConversionError("Cannot encode empty image")

    width = len(rows[0])
    lines: list[str] = []
    for row in rows:
        if len(row) != width:
            raise ConversionError("Ragged pixel rows")
        bits = [("1" if p else "0") for p in row]
        if pad_to_byte:
            rem = len(bits) % 8
            if rem:
                bits.extend("0" * (8 - rem))
        groups = [
            f"B{''.join(bits[i : i + 8])}" for i in range(0, len(bits), 8)
        ]
        lines.append(",".join(groups))

    # Trailing comma on all but last line — common Marlin array paste style
    body = ",\n".join(lines)
    return body + "\n"


def binary_to_bmp(binary_data: bytes) -> bytes:
    """Convert Marlin splash binary ASCII bytes to a monochrome BMP."""
    rows = parse_binary_splash(binary_data)
    height = len(rows)
    width = len(rows[0])

    # mode "1": 1-bit pixels; PIL uses 0=black, 255=white in getdata()
    img = Image.new("1", (width, height), 0)
    flat = [255 if p else 0 for row in rows for p in row]
    img.putdata(flat)

    buf = BytesIO()
    img.save(buf, format="BMP")
    return buf.getvalue()


def bmp_to_binary(bmp_data: bytes, *, pad_to_byte: bool = True) -> str:
    """Convert a BMP (any mode) to Marlin splash binary ASCII."""
    if not bmp_data:
        raise ConversionError("Empty input: expected BMP data")
    if detect_format(bmp_data) != "bmp":
        raise ConversionError("Not a BMP file (missing BM magic header)")

    try:
        img = Image.open(BytesIO(bmp_data))
        img.load()
    except Exception as exc:  # PIL uses many exception types for bad files
        raise ConversionError(f"Failed to read BMP: {exc}") from exc

    mono = img.convert("1")
    width, height = mono.size
    if width == 0 or height == 0:
        raise ConversionError("BMP has zero width or height")

    # get_flattened_data (Pillow ≥10.1) replaces deprecated getdata()
    if hasattr(mono, "get_flattened_data"):
        data = list(mono.get_flattened_data())
    else:
        data = list(mono.getdata())
    rows: list[list[int]] = []
    for y in range(height):
        row_vals = data[y * width : (y + 1) * width]
        # mode "1" yields 0 (black) or 255 (white)
        rows.append([0 if v == 0 else 1 for v in row_vals])

    return pixels_to_binary(rows, pad_to_byte=pad_to_byte)


def convert_auto(data: bytes) -> tuple[bytes | str, FormatName]:
    """Detect format and convert to the other.

    Returns ``(output, output_format)`` where ``output_format`` is
    ``'bmp'`` (bytes) or ``'binary'`` (str).
    """
    if detect_format(data) == "bmp":
        return bmp_to_binary(data), "binary"
    return binary_to_bmp(data), "bmp"
