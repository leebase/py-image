# py-image Session Context

> **Purpose**: Working memory for session continuity.

---

## Snapshot

| Attribute | Value |
|-----------|-------|
| **Phase** | Phase 2 — Independent review + hardening — **complete** |
| **Mode** | 2 (Collaborative) |
| **Last Updated** | 2026-07-18 |

### Sprint Status
| Sprint | Status | Completion |
|--------|--------|------------|
| Sprint 1 — AgentFlow + Core Port | ✅ Docs + working converter | Complete |
| Sprint 2 — Review + Hardening | ✅ Format audited and fixed | Tests 37 passed |

---

## What's Happening Now

### Current Work Stream
Independently reviewed and hardened the converter against the supplied format
contract and official Marlin sources. All checks and real-user smoke paths pass.

### Recently Completed
- ✅ AgentFlow docs oriented to product
- ✅ Identified original bugs (CLI, polarity, empty input)
- ✅ Implemented `src/py_image/` (convert + CLI, Pillow-only)
- ✅ Initial MVP: 28 tests green; Test-as-Lee smoke (file/pipe/redirect/errors)
- ✅ Fixed silent acceptance of malformed groups and missing delimiters
- ✅ Output now terminates every byte group with a comma
- ✅ Exact supplied 11-group line round-trips byte-for-byte as an 88×1 BMP
- ✅ 37 tests, Black, Ruff, wheel build, and Test-as-Lee smoke green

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
| Strict token parse; partial final group only | Prevent silent pixel corruption while preserving `pad_to_byte=False` | 2026-07-18 |
| Variable group count | Official Marlin docs expose configurable bitmap width; 11 is fixture-specific | 2026-07-18 |

---

## Next Actions Queue (ranked)

| Rank | Action | Owner | Done When |
|------|--------|-------|----------|
| 1 | Optional: real Marlin bootscreen fixture | AI | Large real-world round-trip |
| 2 | Optional: explicit width metadata/hint | Later | Preserve non-byte-aligned logical width |
| 3 | Optional: PyPI polish | Later | Classifiers/version/release workflow |

---

## Environment Notes

- **Venv**: `.venv` (local); `pip install -e ".[dev]"`
- **Verify**: `pytest -v` → 37 passed
- **CLI**: `py-image` or `python -m py_image`
- **Reference specimen**: `original-code.txt` (do not import)

---

*Living document — update after meaningful work.*
