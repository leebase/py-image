# py-image

**Marlin splash binary ASCII ↔ monochrome BMP** — a small CLI that actually works.

```bash
pip install -e ".[dev]"
py-image splash.bin splash.bmp
py-image splash.bmp splash.bin
```

---

## Context: the “LLMs can’t code” example

This repo started from a specimen given as evidence that **LLMs cannot write real software**.

The file [`original-code.txt`](original-code.txt) was presented as “original C code” for a Marlin splash-screen converter. On inspection it was:

- **Not C** — a Python script using Pillow/NumPy  
- **Not correct** — broken CLI semantics, corrupted round-trips, crashes on empty input  
- **Not shippable** — silent failures, no tests, usage comments that don’t match behavior  

That is a fair criticism of *uncritically shipping model output*. It is not proof that the problem is unsolvable or that careful agent-assisted engineering cannot fix it.

### What this session was

| Item | Detail |
|------|--------|
| Goal | Turn the broken specimen into a correct, installable tool and **prove** it |
| Process | Diagnose bugs → redesign conversion/CLI → tests → smoke “as a user” → docs |
| Wall time | **~10 minutes** of focused agent work after project orientation |
| Machine | Local Python 3.14 + existing Apple clang (C toolchain was available; no C original existed) |

### What was completed in ~10 minutes

1. **Oriented the project** — product/docs from scaffold fluff to a clear MVP (Marlin binary ↔ BMP).  
2. **Diagnosed the specimen** — documented real bugs (not vibes):

   | Bug in `original-code.txt` | Effect |
   |----------------------------|--------|
   | One CLI arg always treated as **output** | `script input.bin > out.bmp` never opens the input file |
   | `f'{pixel:01b}'` on mode-1 pixels (0/255) | White pixel `255` → eight bits; round-trips trash the image |
   | Empty input | `IndexError` on `lines[0]` |
   | Missing file | Returns empty bytes; fails later, obscurely |

3. **Shipped a real package** — `src/py_image/` with:
   - Content-based format detection (`BM` → BMP, else splash text)
   - Pixel-faithful binary ↔ 1-bit BMP conversion (Pillow only)
   - CLI paths: file↔file, redirect, pipes, explicit `-` for stdio
   - Clear `error:` messages and non-zero exit codes  

4. **Proved it** — **28 automated tests** (unit + CLI + regression docs for original bugs) and a manual smoke path (file, pipe, redirect, missing/empty inputs).

5. **Left the specimen in-tree** — so anyone can compare “demo code” vs “engineered result.”

### What this does *not* claim

- That every LLM session produces production code in 10 minutes  
- That the original file was a well-known public C program (it wasn’t; no matching GitHub C twin turned up)  
- That AgentFlow markdown is required to use the tool — it’s process scaffolding for multi-session work  

The claim is narrower: **given a broken LLM artifact and a clear goal, disciplined fix + tests beat “ship the first draft.”**

---

## Independent review and revisions

The initial rewrite was independently audited on 2026-07-18 against the supplied
format description and two primary Marlin sources:

- Marlin's official [Boot and Status screens documentation](https://marlinfw.org/docs/configuration/boot_status_screen.html)
- Marlin's official [Bitmap to C/C++ Converter](https://marlinfw.org/tools/u8glib/converter.html)

The source check confirmed that Marlin bitmap width is configurable with
`CUSTOM_BOOTSCREEN_BMPWIDTH`, so the converter correctly supports arbitrary
numbers of byte groups instead of hard-coding 11. The supplied 11-group example
is 88 encoded pixels wide.

The audit found and fixed:

| Finding | Before | Revision |
|---------|--------|----------|
| Malformed input was silently accepted | Extra bits, missing commas, missing `B` prefixes, and suffix garbage could be discarded while still producing a BMP | Require comma-separated `B` groups and report the exact bad line/group |
| Output did not exactly match the supplied text contract | The final byte group had no trailing comma | Terminate every emitted group and row with `,\n` |
| Invalid library input looked successful | A zero-width row encoded as a blank line; values other than 0/1 were coerced by truthiness | Reject zero-width, ragged, and non-binary pixel rows with `ConversionError` |
| Repository checks were not all green | `black --check` failed on three files | Reformatted the codebase; Black and Ruff now pass |
| Coverage missed the real example | Only small synthetic fixtures were tested | Added the exact 11-group line and malformed-input regression cases |

Final verification: 37 tests pass, Black and Ruff pass, the wheel builds, and a
real CLI smoke test round-trips the supplied line byte-for-byte through an 88×1
monochrome BMP. The detailed audit is in
[`code-reviews/review-2026-07-18.md`](code-reviews/review-2026-07-18.md).

---

## Install & use

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"

py-image splash.bin splash.bmp
py-image splash.bmp splash.bin
py-image splash.bin > splash.bmp
cat splash.bin | py-image splash.bmp
cat splash.bin | py-image > splash.bmp
py-image - out.bmp < splash.bin
```

Format is **auto-detected** from content (`BM` magic → BMP, otherwise Marlin splash text).

### Splash binary format

```text
B11110000,B00001111,
B00000000,B11111111,
```

- One image row per line  
- Each `Bxxxxxxxx` is 8 pixels (MSB = leftmost)  
- `1` = white / on, `0` = black / off  
- Rows padded to a multiple of 8 bits on export  

### Proof on your machine

```bash
pytest -v    # expect 37 passed

printf 'B11110000,B00001111,\nB00000000,B11111111,\n' > splash.bin
py-image splash.bin splash.bmp
py-image splash.bmp splash2.bin
# splash2.bin is pixel-identical to splash.bin
```

### Library API

```python
from py_image import binary_to_bmp, bmp_to_binary, parse_binary_splash

bmp_bytes = binary_to_bmp(open("splash.bin", "rb").read())
text = bmp_to_binary(bmp_bytes)
```

---

## Layout

| Path | Role |
|------|------|
| `original-code.txt` | Flawed LLM specimen (do not use in production) |
| `src/py_image/` | Working package |
| `tests/` | Proof (`test_original_bugs.py` locks in why the demo failed) |
| `pyproject.toml` | Packaging (runtime: Pillow) |

AgentFlow docs (`AGENTS.md`, `context.md`, etc.) are optional process memory for AI-assisted development.

## Development

```bash
pytest
black src/ tests/
ruff check src/ tests/
```

---

Created 2026-07-18 · Lee Harrington  
Session: diagnose broken “LLMs can’t code” specimen → ship tested converter in ~10 minutes.
