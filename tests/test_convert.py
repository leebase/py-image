"""Unit tests for conversion core."""

from __future__ import annotations

from io import BytesIO

import pytest
from PIL import Image

from py_image.convert import (
    ConversionError,
    binary_to_bmp,
    bmp_to_binary,
    convert_auto,
    detect_format,
    parse_binary_splash,
    pixels_to_binary,
)

# 16×2 checker-ish pattern (width multiple of 8)
SAMPLE_BINARY = "B11110000,B00001111,\n" "B00000000,B11111111\n"

NOTE_EXAMPLE = (
    "B11111111,B10001110,B00000110,B00000000,B00000000,B00000000,"
    "B01111011,B10111111,B11111111,B11111111,B11111111,\n"
)


def test_detect_format_bmp_magic():
    assert detect_format(b"BM....") == "bmp"
    assert detect_format(b"B111") == "binary"
    assert detect_format(b"") == "binary"


def test_parse_binary_splash_groups():
    rows = parse_binary_splash(SAMPLE_BINARY.encode())
    assert len(rows) == 2
    assert len(rows[0]) == 16
    assert rows[0][:8] == [1, 1, 1, 1, 0, 0, 0, 0]
    assert rows[0][8:] == [0, 0, 0, 0, 1, 1, 1, 1]
    assert rows[1] == [0] * 8 + [1] * 8


def test_parse_rejects_empty():
    with pytest.raises(ConversionError, match="Empty"):
        parse_binary_splash(b"")


def test_parse_rejects_ragged():
    bad = b"B11110000,\nB1111\n"
    with pytest.raises(ConversionError, match="Ragged"):
        parse_binary_splash(bad)


def test_parse_skips_blank_lines():
    text = "B11110000,\n\nB00000000\n"
    rows = parse_binary_splash(text.encode())
    assert len(rows) == 2
    assert len(rows[0]) == 8


@pytest.mark.parametrize(
    "bad_line",
    [
        b"B000000000,\n",  # too many bits
        b"B00000000 garbage,\n",  # ignored suffix
        b"B00000000B11111111,\n",  # missing comma
        b"B00000000,10101010,\n",  # missing B prefix
        b"B00000000,,B11111111,\n",  # empty group
    ],
)
def test_parse_rejects_malformed_groups(bad_line: bytes):
    with pytest.raises(ConversionError, match="Line 1"):
        parse_binary_splash(bad_line)


def test_parse_allows_partial_final_group():
    assert parse_binary_splash(b"B11111111,B101,\n") == [[1] * 8 + [1, 0, 1]]


def test_note_example_is_11_bytes_wide_and_roundtrips():
    bmp = binary_to_bmp(NOTE_EXAMPLE.encode())
    with Image.open(BytesIO(bmp)) as image:
        assert image.size == (88, 1)
    assert bmp_to_binary(bmp) == NOTE_EXAMPLE


def test_roundtrip_binary_bmp_binary():
    bmp = binary_to_bmp(SAMPLE_BINARY.encode())
    assert detect_format(bmp) == "bmp"
    assert bmp[:2] == b"BM"

    back = bmp_to_binary(bmp)
    # normalize: parse both and compare pixels
    assert parse_binary_splash(back.encode()) == parse_binary_splash(
        SAMPLE_BINARY.encode()
    )


def test_roundtrip_pixels_preserve():
    rows = [
        [1, 0, 1, 0, 1, 0, 1, 0],
        [0, 1, 0, 1, 0, 1, 0, 1],
        [1, 1, 1, 1, 0, 0, 0, 0],
    ]
    text = pixels_to_binary(rows)
    bmp = binary_to_bmp(text.encode())
    back = bmp_to_binary(bmp)
    assert parse_binary_splash(back.encode()) == rows


def test_non_multiple_of_8_pads_on_export():
    rows = [[1, 0, 1, 0, 1]]  # width 5
    text = pixels_to_binary(rows, pad_to_byte=True)
    assert "B10101000" in text  # padded with three zeros
    parsed = parse_binary_splash(text.encode())
    assert parsed[0] == [1, 0, 1, 0, 1, 0, 0, 0]


def test_encoder_terminates_every_group_and_row_with_comma():
    text = pixels_to_binary([[1] * 16, [0] * 16])
    assert text == ("B11111111,B11111111,\n" "B00000000,B00000000,\n")


def test_encoder_rejects_zero_width_and_invalid_pixels():
    with pytest.raises(ConversionError, match="zero width"):
        pixels_to_binary([[]])
    with pytest.raises(ConversionError, match="expected pixel value 0 or 1"):
        pixels_to_binary([[0, 2]])


def test_bmp_to_binary_requires_magic():
    with pytest.raises(ConversionError, match="Not a BMP"):
        bmp_to_binary(b"not a bmp")


def test_convert_auto_both_directions():
    bmp, fmt = convert_auto(SAMPLE_BINARY.encode())
    assert fmt == "bmp"
    assert isinstance(bmp, bytes) and bmp[:2] == b"BM"

    text, fmt2 = convert_auto(bmp)
    assert fmt2 == "binary"
    assert isinstance(text, str)
    assert parse_binary_splash(text.encode()) == parse_binary_splash(
        SAMPLE_BINARY.encode()
    )


def test_pillow_mode1_polarity_not_broken():
    """Regression: original used f'{pixel:01b}' which explodes 255 → 8 bits."""
    img = Image.new("1", (8, 1), 0)
    for x in range(4):
        img.putpixel((x, 0), 1)  # white
    buf = BytesIO()
    img.save(buf, format="BMP")
    text = bmp_to_binary(buf.getvalue())
    rows = parse_binary_splash(text.encode())
    assert rows[0] == [1, 1, 1, 1, 0, 0, 0, 0]
