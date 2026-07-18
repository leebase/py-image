# py-image Product Definition

> **Vision and constraints.** Stable product-level document.
> For roadmap and phases, see `project-plan.md`. For session state, see `context.md`.

---

## One-Sentence Summary

**py-image** is a Python CLI that converts between Marlin firmware splash-screen binary ASCII format and monochrome BMP images.

---

## Problem

Marlin firmware splash screens are stored as a compact ASCII binary format (`B00001111,...` byte groups). Editing them is awkward without round-tripping to a standard image format (BMP) that ordinary tools can open. The reference implementation lives in `original-code.txt` as a standalone script; this project packages that behavior as an installable, testable Python package.

---

## Users

| User | Need |
|------|------|
| Firmware / 3D-printer hackers | Edit splash screens as images, export back to Marlin binary |
| CI / scripts | Non-interactive stdin/stdout and file-based conversion |
| Future maintainers | Clear package layout, tests, and AgentFlow handoff docs |

---

## Core Use Cases

1. **Binary → BMP**: Read Marlin splash binary (file or stdin), write a monochrome BMP (file or stdout).
2. **BMP → Binary**: Read a monochrome BMP, write Marlin splash binary ASCII.
3. **Pipes**: Support the classic Unix patterns (stdin only, file in/out, redirect).

Reference usage from `original-code.txt`:

```text
./marlinsplash.py input.bin output.bmp
./marlinsplash.py input.bmp output.bin
./marlinsplash.py input.bin > output.bmp
cat input.bin | ./marlinsplash.py output.bmp
cat input.bin | ./marlinsplash.py > output.bmp
```

---

## MVP Definition

MVP is met when:

- [x] Package installs via `pip install -e .` and exposes a CLI entry point
- [x] Bidirectional conversion is pixel-faithful for valid inputs (not bug-compatible with broken original)
- [x] File and stdin/stdout I/O paths work as documented
- [x] Automated tests cover convert-roundtrip and format detection
- [x] README documents install and usage

---

## Non-Goals (for MVP)

- Color or multi-bit-depth image support (monochrome only)
- GUI or web UI
- Writing Marlin C source headers / full firmware integration
- Preserving arbitrary BMP metadata beyond pixel data needed for conversion

---

## Constraints

| Constraint | Detail |
|------------|--------|
| Language | Python ≥ 3.10 |
| Runtime deps | Pillow only (NumPy not required at runtime) |
| API stability | No external consumers yet — internal package layout may change until MVP |
| AgentFlow | Project memory lives in markdown; update after meaningful work |
| Guardrails | No new runtime deps without explicit permission (`AGENTS.md`) |

---

## Success Metrics

- Round-trip: binary → BMP → binary preserves pixel data for fixture inputs
- CLI arg/IO behavior matches documented usage patterns
- Tests pass under `pytest`
- A new agent can orient from `WHERE_AM_I.md` + `context.md` without chat history

---

## Source of Truth

| Artifact | Role |
|----------|------|
| `original-code.txt` | Reference implementation (standalone Python script named marlinsplash in comments) |
| This file | Product scope and MVP |
| `architecture.md` | Technical decisions for the port |
| `sprint-plan.md` | Current execution tasks |

**Note:** `original-code.txt` is a **Python** LLM demo with known bugs—not C, and not behavioral gold. The product is a correct converter with tests; the specimen remains for comparison only.

---

*Update when product scope changes. Not every session.*
