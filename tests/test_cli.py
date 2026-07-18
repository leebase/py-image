"""CLI and path-resolution tests."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

from py_image.cli import main, resolve_paths
from py_image.convert import parse_binary_splash

SAMPLE_BINARY = (
    "B11110000,B00001111,\n"
    "B00000000,B11111111\n"
)


def test_resolve_zero_args():
    assert resolve_paths([], stdin_isatty=True) == (None, None)


def test_resolve_two_args():
    assert resolve_paths(["a.bin", "b.bmp"], stdin_isatty=True) == (
        "a.bin",
        "b.bmp",
    )


def test_resolve_one_arg_existing_file_is_input(tmp_path: Path):
    """py-image in.bin > out.bmp — existing path is always input."""
    p = tmp_path / "in.bin"
    p.write_text("x")
    assert resolve_paths([str(p)], stdin_isatty=False) == (str(p), None)
    assert resolve_paths([str(p)], stdin_isatty=True) == (str(p), None)


def test_resolve_one_arg_pipe_to_new_output(tmp_path: Path):
    """cat in.bin | py-image out.bmp — new path + pipe → output."""
    out = str(tmp_path / "out.bmp")
    assert resolve_paths([out], stdin_isatty=False) == (None, out)


def test_resolve_dash_means_stdio():
    assert resolve_paths(["-", "out.bmp"], stdin_isatty=True) == (None, "out.bmp")
    assert resolve_paths(["in.bin", "-"], stdin_isatty=True) == ("in.bin", None)


def test_resolve_too_many():
    with pytest.raises(Exception, match="Too many"):
        resolve_paths(["a", "b", "c"], stdin_isatty=True)


def test_cli_file_to_file_roundtrip(tmp_path: Path):
    src = tmp_path / "in.bin"
    bmp = tmp_path / "out.bmp"
    back = tmp_path / "back.bin"
    src.write_text(SAMPLE_BINARY)

    assert main([str(src), str(bmp)]) == 0
    assert bmp.read_bytes()[:2] == b"BM"

    assert main([str(bmp), str(back)]) == 0
    assert parse_binary_splash(back.read_bytes()) == parse_binary_splash(
        SAMPLE_BINARY.encode()
    )


def test_cli_missing_file(tmp_path: Path):
    rc = main([str(tmp_path / "nope.bin"), str(tmp_path / "x.bmp")])
    assert rc == 1


def test_cli_empty_input(tmp_path: Path, capsys):
    empty = tmp_path / "empty.bin"
    empty.write_bytes(b"")
    rc = main([str(empty), str(tmp_path / "x.bmp")])
    assert rc == 1
    err = capsys.readouterr().err
    assert "error:" in err


def test_cli_subprocess_file_roundtrip(tmp_path: Path):
    """Test-as-Lee: real entry point via python -m."""
    src = tmp_path / "in.bin"
    bmp = tmp_path / "out.bmp"
    back = tmp_path / "back.bin"
    src.write_text(SAMPLE_BINARY)

    r1 = subprocess.run(
        [sys.executable, "-m", "py_image", str(src), str(bmp)],
        capture_output=True,
    )
    assert r1.returncode == 0, r1.stderr.decode()
    assert bmp.read_bytes()[:2] == b"BM"

    r2 = subprocess.run(
        [sys.executable, "-m", "py_image", str(bmp), str(back)],
        capture_output=True,
    )
    assert r2.returncode == 0, r2.stderr.decode()
    assert parse_binary_splash(back.read_bytes()) == parse_binary_splash(
        SAMPLE_BINARY.encode()
    )


def test_cli_subprocess_stdin_stdout(tmp_path: Path):
    src = tmp_path / "in.bin"
    src.write_text(SAMPLE_BINARY)
    r = subprocess.run(
        [sys.executable, "-m", "py_image"],
        input=src.read_bytes(),
        capture_output=True,
    )
    assert r.returncode == 0, r.stderr.decode()
    assert r.stdout[:2] == b"BM"


def test_cli_subprocess_pipe_to_file(tmp_path: Path):
    src = tmp_path / "in.bin"
    out = tmp_path / "out.bmp"
    src.write_text(SAMPLE_BINARY)
    r = subprocess.run(
        [sys.executable, "-m", "py_image", str(out)],
        input=src.read_bytes(),
        capture_output=True,
    )
    assert r.returncode == 0, r.stderr.decode()
    assert out.read_bytes()[:2] == b"BM"


def test_original_one_arg_semantics_were_wrong(tmp_path: Path):
    """Document the LLM demo bug: one arg was always treated as output.

    That breaks the documented usage ``./marlinsplash.py input.bin > output.bmp``.
    """
    p = tmp_path / "input.bin"
    p.write_text("B00000000\n")
    # Fixed: existing file is input even when stdin is not a TTY
    assert resolve_paths([str(p)], stdin_isatty=False) == (str(p), None)
