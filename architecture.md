# py-image Architecture

> Technical decisions and tradeoffs. Update when a choice would confuse a future reader.

---

## System Overview

```text
CLI (argv / stdin)
        │
        ▼
   I/O load (bytes)
        │
        ▼
  Format detect ── BM magic? ──yes──► bmp_to_binary ──► text stdout/file
        │
        no
        ▼
  binary_to_bmp ──► BMP bytes stdout/file
```

**Domain formats:**

| Format | Shape | Notes |
|--------|-------|-------|
| Marlin splash binary | ASCII lines of `Bxxxxxxxx` groups | 1 bit/pixel; MSB leftmost |
| BMP | Monochrome mode `1` | Pillow BMP; 0 black, 255 white |

---

## Package layout

```text
src/py_image/
  __init__.py      # public API
  convert.py       # parse + convert (no CLI)
  cli.py           # argparse + path resolution
  main.py          # console_scripts entry
  __main__.py      # python -m py_image
tests/
  test_convert.py
  test_cli.py
  test_original_bugs.py   # documents LLM demo failures
original-code.txt           # flawed specimen (not imported)
```

---

## Decisions

### 2026-07-18 — Reference specimen is broken Python, not C

**Decision:** Treat `original-code.txt` as a negative example to fix, not as behavioral gold for every quirk.

**Rationale:** Session assumed C; file is Python with CLI/pixel bugs. Goal is a correct tool, not a perfect clone of broken behavior.

**Consequences:** Round-trip pixel fidelity is the contract; we intentionally diverge from original bugs.

---

### 2026-07-18 — Pillow only (no NumPy at runtime)

**Decision:** Runtime dependency is `Pillow` alone. NumPy is optional dev (for documenting original bugs).

**Rationale:** Fewer deps; original NumPy path contributed to the mode-1 polarity footgun.

**Alternatives rejected:** Pure stdlib BMP (more code); Pillow+NumPy as required (unnecessary).

---

### 2026-07-18 — One-arg path resolution uses file existence

**Decision:** A single path that `is_file()` is always **input**. A single path that does not exist, with non-TTY stdin, is **output**. Explicit `-` means stdio.

**Rationale:** Original always treated one arg as output (broken). Pure `isatty` rules break non-interactive `tool in.bin > out`.

**Consequences:** `cat x \| py-image existing.bmp` treats existing file as input (use `py-image - existing.bmp` for overwrite-from-stdin).

---

### 2026-07-18 — Pad rows to multiple of 8 on export

**Decision:** When encoding splash text, right-pad each row with zeros to a full byte.

**Rationale:** Firmware/U8Glib byte arrays are byte-oriented; partial last groups are awkward.

**Consequences:** Width 5 becomes width 8 after binary→BMP→binary; document in README.

---

### 2026-07-18 — Structured parse of `B` groups

**Decision:** Parse only comma-separated `B` groups. Every non-final group must
contain exactly 8 bits; the final group may contain 1–8 bits for the library's
documented `pad_to_byte=False` mode. Emit a trailing comma after every group.

**Rationale:** The supplied contract uses `Bxxxxxxxx,` groups, and permissive
regex searching silently discarded malformed data. Exact token validation
prevents a corrupt BMP from looking like a successful conversion. Marlin's
official documentation also exposes `CUSTOM_BOOTSCREEN_BMPWIDTH`, so group count
must remain variable rather than being fixed at 11.

**Alternatives rejected:** Raw `0`/`1` stripping and unanchored regex matching
were rejected because both turn typos into undetected pixel changes. Enforcing
exactly 11 groups was rejected because Marlin supports configurable widths.

**Consequences:** Malformed lines now fail with a line/group-specific
`ConversionError`. Optional whitespace, blank lines, lowercase `b`, optional
input trailing commas, and a partial final group remain accepted.

---

## Proof strategy

1. **Unit tests** — parse, convert, polarity, ragged/empty errors  
2. **CLI tests** — path resolution, file round-trip, subprocess entry points  
3. **Original-bug tests** — lock in “why the demo failed”  
4. **Manual smoke** — file, redirect, pipe, dash, missing file, empty  

---

*Append new dated decision sections; do not rewrite history without a note.*
