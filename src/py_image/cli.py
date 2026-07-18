"""Command-line interface for py-image."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from py_image import __version__
from py_image.convert import ConversionError, convert_auto


def resolve_paths(
    args: list[str],
    *,
    stdin_isatty: bool,
) -> tuple[str | None, str | None]:
    """Map positional args to (input_path, output_path).

    ``None`` means stdin / stdout. A lone ``-`` means that endpoint is a pipe.

    Single-argument rules (so scripts and interactive use both work)::

        py-image in.bin > out.bmp
            → input file (whether or not stdin is a TTY), if in.bin exists
        cat in.bin | py-image out.bmp
            → out.bmp is output when stdin is a pipe and out.bmp is not an
              existing file
        py-image - out.bmp
            → stdin → out.bmp (explicit)
    """
    if len(args) > 2:
        raise ConversionError(
            "Too many arguments: expected [input] [output] "
            "(use '-' for stdin/stdout)"
        )
    if len(args) == 0:
        return None, None
    if len(args) == 2:
        in_p = None if args[0] == "-" else args[0]
        out_p = None if args[1] == "-" else args[1]
        return in_p, out_p

    arg = args[0]
    if arg == "-":
        return None, None

    # One path: prefer "existing file = input" so `tool in.bin > out` works
    # even when the shell is non-interactive (stdin not a TTY).
    if Path(arg).is_file():
        return arg, None
    if not stdin_isatty:
        # Piped data + destination path that does not exist yet
        return None, arg
    # Interactive, missing file → treat as input (clear "not found" later)
    return arg, None


def read_input(path: str | None) -> bytes:
    if path is None:
        return sys.stdin.buffer.read()
    p = Path(path)
    if not p.is_file():
        raise ConversionError(f"Input file not found: {path}")
    return p.read_bytes()


def write_output(
    data: bytes | str,
    path: str | None,
    *,
    as_binary: bool,
) -> None:
    if as_binary:
        payload = data if isinstance(data, bytes) else data.encode("utf-8")
        if path is None:
            sys.stdout.buffer.write(payload)
            sys.stdout.buffer.flush()
        else:
            Path(path).write_bytes(payload)
    else:
        text = data if isinstance(data, str) else data.decode("utf-8")
        if path is None:
            sys.stdout.write(text)
            sys.stdout.flush()
        else:
            Path(path).write_text(text, encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="py-image",
        description=(
            "Convert Marlin splash binary ASCII ↔ monochrome BMP. "
            "Format is auto-detected from content (BMP magic BM)."
        ),
        epilog="""
examples:
  py-image splash.bin splash.bmp
  py-image splash.bmp splash.bin
  py-image splash.bin > splash.bmp
  cat splash.bin | py-image splash.bmp
  cat splash.bin | py-image > splash.bmp
""",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    parser.add_argument(
        "paths",
        nargs="*",
        metavar="PATH",
        help="[input] [output]; omit either end to use stdin/stdout",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    parser = build_parser()
    ns = parser.parse_args(argv)

    try:
        in_path, out_path = resolve_paths(
            list(ns.paths),
            stdin_isatty=sys.stdin.isatty(),
        )
        raw = read_input(in_path)
        if not raw:
            raise ConversionError("Empty input")

        out, out_fmt = convert_auto(raw)
        write_output(out, out_path, as_binary=(out_fmt == "bmp"))
        return 0
    except ConversionError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    except BrokenPipeError:
        # e.g. piped to `head`
        try:
            sys.stdout.close()
        except Exception:
            pass
        return 0
    except OSError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
