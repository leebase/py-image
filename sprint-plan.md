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
| S1-B4 | Tests + original-bug docs | ✅ Done | Expanded to 37 passed after audit |
| S1-B5 | Smoke + README | ✅ Done | Test-as-Lee |

### Definition of Done

- [x] Planning docs not templates
- [x] CLI converts both directions
- [x] `pytest` green
- [x] README real usage
- [x] Original failure modes documented and covered

---

## Sprint 2 — Independent Review + Parser Hardening

| Attribute | Value |
|-----------|-------|
| **Focus** | Audit the MVP against the supplied format contract |
| **Status** | ✅ Complete |
| **Started** | 2026-07-18 |
| **Finished** | 2026-07-18 |

### Tasks

| ID | Task | Status | Notes |
|----|------|--------|-------|
| S2-1 | Verify Marlin context with primary sources | ✅ Done | Official docs + converter |
| S2-2 | Audit parser and serializer edge cases | ✅ Done | Silent truncation and delimiter bugs found |
| S2-3 | Harden validation and exact output | ✅ Done | Line/group errors; all groups end in comma |
| S2-4 | Add supplied example + regression tests | ✅ Done | 37 tests pass |
| S2-5 | Full checks, wheel build, Test-as-Lee | ✅ Done | All pass |

---

## Later (optional)

| Idea | Notes |
|------|-------|
| Real Marlin bootscreen fixtures | Capture from a printer config |
| Explicit width hint | Recover widths not divisible by 8 when metadata is available |
| Package publish polish | classifiers, optional alias `marlinsplash` |

---

*Update when tasks complete.*
