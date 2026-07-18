"""py-image: Marlin splash binary ASCII ↔ monochrome BMP converter."""

from py_image.convert import (
    ConversionError,
    binary_to_bmp,
    bmp_to_binary,
    detect_format,
    parse_binary_splash,
    pixels_to_binary,
)

__version__ = "0.1.0"

__all__ = [
    "ConversionError",
    "binary_to_bmp",
    "bmp_to_binary",
    "detect_format",
    "parse_binary_splash",
    "pixels_to_binary",
    "__version__",
]
