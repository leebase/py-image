# Sprint Plan — py-image

---

## Sprint 1 — AgentFlow + Core Port Foundation

| Attribute | Value |
|-----------|-------|
| **Focus** | Fix LLM demo; ship proven converter |
| **Status** | ✅ Complete |
| **Started** | 2026-07-18 |
| **Finished** | 2026-07-18 |

### Tasks

#### A. AgentFlow bootstrap

| ID | Task | Status |
|----|------|--------|
| S1-A1–A6 | Product/docs orientation | ✅ Done |

#### B. Implementation

| ID | Task | Status | Notes |
|----|------|--------|-------|
| S1-B1 | Runtime dep Pillow in pyproject | ✅ Done | NumPy dev-only |
| S1-B2 | Port/fix conversion core | ✅ Done | `src/py_image/convert.py` |
| S1-B3 | CLI with correct I/O | ✅ Done | existence-aware one-arg |
| S1-B4 | Tests + original-bug docs | ✅ Done | 28 passed |
| S1-B5 | Smoke + README | ✅ Done | Test-as-Lee |

### Definition of Done

- [x] Planning docs not templates
- [x] CLI converts both directions
- [x] `pytest` green
- [x] README real usage
- [x] Original failure modes documented and covered

---

## Sprint 2 — (optional next)

| Idea | Notes |
|------|-------|
| Real Marlin bootscreen fixtures | Capture from a printer config |
| Stricter validation / width hints | Common LCD sizes 128×64 etc. |
| Package publish polish | classifiers, optional alias `marlinsplash` |

---

*Update when tasks complete.*
