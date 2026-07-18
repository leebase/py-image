# py-image Project Plan

> **Strategic roadmap** — stable, long-term planning document.
>
> For tactical execution, see `sprint-plan.md`. For product vision, see `product-definition.md`.

---

## Project Overview

**py-image** packages Marlin splash-screen conversion (binary ASCII ↔ monochrome BMP) as an installable Python CLI, starting from the reference script in `original-code.txt`.

Philosophy: **Incremental Delivery** — port behavior first, then tests, then polish.

---

## Objectives

### Primary Objective

Deliver a correct, installable CLI that round-trips Marlin splash binary and BMP the same way the reference script does.

### Secondary Objectives

- Automated tests with fixtures so regressions are caught early
- Clear CLI UX and error messages
- AgentFlow project memory kept current so any agent can continue the work

---

## Non-Negotiable Constraints

- Python package layout under `src/`
- No new runtime dependencies without explicit human permission
- Match reference conversion semantics unless a documented bug-fix is approved
- Tests required before calling a feature done

---

## Development Phases

### Phase 0 — Bootstrap / Orientation

**Status**: COMPLETE (this session)

**Goals**:
- Scaffold AgentFlow + Python package skeleton
- Define product from `original-code.txt`
- Fill planning docs out of “new project” template form

**Deliverables**:
- `product-definition.md`, updated `project-plan.md`, `sprint-plan.md`, `architecture.md`
- Accurate `context.md` / `WHERE_AM_I.md` / `README.md`

---

### Phase 1 — Core Port (MVP)

**Status**: COMPLETE

**Goal**: Working CLI with reference-equivalent conversion and basic tests.

**Core components**:
1. Format detection (BMP magic `BM` vs binary splash text)
2. `binary_to_bmp` / `bmp_to_binary` conversion
3. CLI + file/stdin/stdout I/O
4. Unit/integration tests with sample fixtures

**Success Criteria**:
- `pip install -e .` exposes the CLI
- Round-trip tests pass
- Documented usage works for file and pipe modes

---

### Phase 2 — Hardening

**Status**: CORE HARDENING COMPLETE; optional width metadata remains

**Goal**: Robust edge-case handling and maintainable package structure.

**Components**:
- Explicit error messages for invalid dimensions, empty input, non-monochrome BMP
- Structured package modules (e.g. convert / io / cli) if still monolithic
- Optional: dependency reduction review (Pillow-only vs NumPy)

**Success Criteria**:
- Clear failures on bad input (no silent garbage)
- Test coverage on error paths

---

### Phase 3 — Polish & Release Prep

**Goal**: Ship-ready package.

**Success Criteria**:
- README complete with examples
- Version/changelog policy decided
- Optional PyPI metadata polish

---

### Phase 4 — Future (Optional)

**Potential**:
- PNG support in addition to BMP
- Marlin C-array header export
- Inverse tooling (preview, resize/pad to common LCD sizes)

*Not required for MVP.*

---

## Architecture Principles

1. **Tiny First** — port reference behavior before redesign
2. **Explicit State** — format choice from content, not only file extension
3. **Human Authority** — Mode 2: implement routine work; ask on scope/deps
4. **Audit Everything** — decisions in `architecture.md`
5. **Artifacts Over Chat** — AgentFlow files are the handoff

---

## Core Components

| Component | Responsibility |
|-----------|----------------|
| Conversion core | Binary splash ↔ BMP pixel mapping |
| I/O layer | Files, stdin, stdout (binary-safe) |
| CLI | Args, usage errors, entry point |
| Tests | Fixtures, round-trip, I/O modes |

Planning / memory:

- `context.md` — session working memory
- `result-review.md` — completed work log
- `sprint-plan.md` — tactical tasks
- `product-definition.md` — vision and MVP
- `architecture.md` — technical decisions

---

## Risks

| Risk | Mitigation |
|------|------------|
| Reference script has subtle I/O bugs | Port faithfully first; fix under explicit decision |
| Pillow/NumPy deps vs “no new deps” | Already in reference; lock as MVP deps in pyproject when implementing |
| Scope creep (extra formats, GUI) | MVP checklist gates Phase 1 |
| Mislabel “C program” confusion | Document that source is Python; treat as behavioral reference |

---

## Success Metrics

- Round-trip fidelity on fixtures
- CLI I/O parity with reference usage patterns
- Green `pytest` in CI-local runs
- Agent can resume from docs alone

---

## Current Status

**Phase**: Phase 2 hardening complete
**Mode**: 2 (Collaborative)
**Next Milestone**: Optional real-world Marlin fixture or package release polish

---

## Guiding Philosophy

> Match the reference, package it cleanly, prove it with tests.

Keep implementations minimal. Validate before scaling.

---

*End of Project Plan*
