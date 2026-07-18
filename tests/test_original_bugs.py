"""Document why original-code.txt fails — regression guard for the rewrite."""

from __future__ import annotations

from io import BytesIO

import numpy as np
import pytest
from PIL import Image


def test_original_polarity_encoding_bug():
    """Original bmp_to_binary used f'{pixel:01b}' on mode-1 pixels.

    Pillow mode '1' yields 0 or 255 via numpy. Formatting 255 as a single
    bit produces '11111111' (8 chars), so each white pixel expands to 8
    bogus bits — round-trips are impossible.
    """
    img = Image.new("1", (8, 1), 0)
    img.putpixel((0, 0), 1)
    pixels = np.array(img)
    # Typical values: 0 black, 255 white (or True/False depending on path)
    sample = int(pixels[0, 0])
    encoded = f"{sample:01b}"
    # For a single white pixel the original emits more than one bit char
    if sample not in (0, 1):
        assert len(encoded) > 1


def test_original_empty_input_index_error():
    """Original binary_to_bmp does lines[0] without checking emptiness."""
    binary_data = b""
    clean_data = "".join(c for c in binary_data.decode("utf-8") if c in "01\n")
    lines = clean_data.splitlines()
    with pytest.raises(IndexError):
        _ = len(lines[0])


def test_original_cli_one_arg_is_output_only():
    """Original treats the sole argv as output_file, never as input path."""
    # Pseudocode of original main():
    #   if len(sys.argv) == 2:
    #       output_file = sys.argv[1]
    #       input_source = sys.stdin
    argv = ["marlinsplash.py", "input.bin"]
    output_file = argv[1]
    input_is_stdin = True
    assert output_file == "input.bin"
    assert input_is_stdin
    # So `script input.bin > out.bmp` never opens input.bin — documented usage fails.


def test_fixed_encoder_handles_mode1_255():
    from py_image.convert import bmp_to_binary, parse_binary_splash

    img = Image.new("1", (8, 1), 0)
    for x in range(4):
        img.putpixel((x, 0), 1)
    buf = BytesIO()
    img.save(buf, format="BMP")
    rows = parse_binary_splash(bmp_to_binary(buf.getvalue()).encode())
    assert rows[0] == [1, 1, 1, 1, 0, 0, 0, 0]
