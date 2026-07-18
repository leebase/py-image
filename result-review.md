# py-image Result Review

> **Running log of completed work.** Newest entries at the top.
>
> Each entry documents what was built, why it matters, and how to verify it works.

---

## 2026-07-18 — Independent audit and format hardening

### What Was Built

Audited the MVP against the supplied `Bxxxxxxxx,` contract and official Marlin
bootscreen documentation/converter. Replaced permissive regex searching with
line/group validation, made every emitted group comma-terminated, rejected
zero-width and non-binary pixel rows, and added the exact supplied 11-group
fixture plus malformed-input regressions.

### Why It Matters

The previous implementation passed its happy-path tests but silently discarded
several classes of malformed input. The converter now fails clearly instead of
producing a plausible but corrupted BMP, and its emitted text exactly follows
the supplied row terminator contract.

### How to Verify

```bash
source .venv/bin/activate
pytest -v                         # 37 passed
black --check src/ tests/         # pass
ruff check src/ tests/            # pass
python -m pip wheel . --no-deps   # wheel builds
```

The full finding record is `code-reviews/review-2026-07-18.md`. Test-as-Lee also
proved file, redirect, pipe, malformed/empty error, and exact 11-group round-trip
paths through the installed `py-image` entry point.

---

## 2026-07-18 — Fixed LLM demo; working converter with proof

### What Was Built

Rewrote the broken specimen in `original-code.txt` into an installable package:

- `src/py_image/convert.py` — parse, binary↔BMP, clear `ConversionError`s
- `src/py_image/cli.py` — path resolution (file/pipe/redirect/`-`)
- Console script `py-image` (Pillow-only runtime)
- Tests: `tests/test_convert.py`, `test_cli.py`, `test_original_bugs.py`

### Why It Matters

Shows the “LLM can’t code” example can be fixed with engineering discipline: diagnose bugs, correct design, automate proof.

### Bugs fixed vs original

| Original bug | Fix |
|--------------|-----|
| One arg always = output | Existing file = input; pipe + new path = output; `-` = stdio |
| Mode-1 `255` → multi-bit via `f'{p:01b}'` | Map 0→0, nonzero→1 before encoding |
| Empty input `IndexError` | Explicit `ConversionError` |
| Missing file silent empty | `Input file not found` |
| NumPy required | Pillow only at runtime |

### How to Verify

```bash
source .venv/bin/activate   # or: python -m venv .venv && pip install -e ".[dev]"
pytest -v                   # expect 28 passed

printf 'B11110000,B00001111,\nB00000000,B11111111\n' > /tmp/s.bin
py-image /tmp/s.bin /tmp/s.bmp
py-image /tmp/s.bmp /tmp/s2.bin
# /tmp/s2.bin matches pixel data of /tmp/s.bin
```

---

## 2026-07-18 — AgentFlow docs oriented to real product

### What Was Built

Replaced “new project” / scaffold placeholders with product-specific AgentFlow documentation for **py-image** as a Marlin splash binary ↔ monochrome BMP converter.

| File | Action |
|------|--------|
| `product-definition.md` | Created — vision, MVP, constraints, use cases |
| `project-plan.md` | Rewrote — phases 0–4, risks, success metrics |
| `sprint-plan.md` | Created — Sprint 1 tasks (docs done, impl queued) |
| `architecture.md` | Created — port-first, format model, package layout target |
| `context.md` | Rewrote — current focus, decisions, next actions |
| `WHERE_AM_I.md` | Rewrote — phase/health vs real MVP criteria |
| `README.md` | Rewrote — product description and target CLI usage |
| `feedback.md` | Cleared scaffold/example entries |

### Why It Matters

Any agent or human can now orient without chat history. The mistaken “C program” label is corrected: `original-code.txt` is Python. Implementation work has a clear Definition of Done.

### How to Verify

```bash
ls product-definition.md architecture.md sprint-plan.md
grep -n "Marlin\|splash\|original-code" product-definition.md project-plan.md context.md WHERE_AM_I.md README.md
# Sprint 1-A tasks should be marked done; 1-B still todo
grep "S1-A\|S1-B" sprint-plan.md
```

---

## 2026-07-18 — Project Scaffolded

**Project initialized** with init-agent.

### Created

| File | Purpose |
|------|---------|
| `AGENTS.md` | AI agent guide and conventions |
| `WHERE_AM_I.md` | Quick orientation for agents |
| `feedback.md` | Human feedback capture |
| `README.md` | Project documentation |
| `context.md` | Session working memory |
| `result-review.md` | This file - running log |
| Python package skeleton under `src/py-image/` | Placeholder CLI |

### How to Verify

1. Check scaffold files exist: `ls *.md src/py-image/`
2. Read `AGENTS.md` for conventions

---

*Add new entries above this line. Keep the newest work at the top.*
