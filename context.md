# py-image Session Context

> **Purpose**: Working memory for session continuity.

---

## Snapshot

| Attribute | Value |
|-----------|-------|
| **Phase** | Phase 1 — Core Port (MVP) — **implemented** |
| **Mode** | 2 (Collaborative) |
| **Last Updated** | 2026-07-18 |

### Sprint Status
| Sprint | Status | Completion |
|--------|--------|------------|
| Sprint 1 — AgentFlow + Core Port | ✅ Docs + working converter | Tests 28 passed |

---

## What's Happening Now

### Current Work Stream
Delivered a production-quality rewrite of the broken LLM demo in `original-code.txt`. Proven with pytest + manual smoke.

### Recently Completed
- ✅ AgentFlow docs oriented to product
- ✅ Identified original bugs (CLI, polarity, empty input)
- ✅ Implemented `src/py_image/` (convert + CLI, Pillow-only)
- ✅ 28 tests green; Test-as-Lee smoke (file/pipe/redirect/errors)

### In Progress
- None required for MVP proof

### Blocked
- None

---

## Decisions Locked

| Decision | Rationale | Date |
|----------|-----------|------|
| Specimen is broken Python demo, not C | File content + no public C twin | 2026-07-18 |
| Fix & prove, don't clone bugs | “LLM inability” example → show correct engineering | 2026-07-18 |
| Runtime dep: Pillow only | Simpler than original Pillow+NumPy | 2026-07-18 |
| One-arg: existing file = input | Fixes redirect use in non-TTY shells | 2026-07-18 |

---

## Next Actions Queue (ranked)

| Rank | Action | Owner | Done When |
|------|--------|-------|----------|
| 1 | Optional: commit this work | Human/AI | Clean git history |
| 2 | Optional: real Marlin bootscreen fixture | AI | Large real-world round-trip |
| 3 | Optional: Phase 2 hardening / PyPI polish | Later | — |

---

## Environment Notes

- **Venv**: `.venv` (local); `pip install -e ".[dev]"`
- **Verify**: `pytest -v` → 28 passed
- **CLI**: `py-image` or `python -m py_image`
- **Reference specimen**: `original-code.txt` (do not import)

---

*Living document — update after meaningful work.*
