# WHERE_AM_I — py-image

> Product-level orientation. Session GPS: `context.md`.

---

## Project Health

| Attribute | Value |
|-----------|-------|
| **Project** | py-image |
| **Current Phase** | Phase 1 complete (MVP converter) |
| **Overall Status** | 🟢 Working tool with automated proof |
| **Last Updated** | 2026-07-18 |

---

## Progress Against Product Goals

### MVP Criteria

| Criterion | Status | Notes |
|-----------|--------|-------|
| Installable CLI | ✅ | `pip install -e .` → `py-image` |
| Binary → BMP | ✅ | 1-bit BMP via Pillow |
| BMP → Binary | ✅ | Pixel-faithful; mode-1 polarity fixed |
| File + stdin/stdout I/O | ✅ | Incl. `-`, pipes, redirects |
| Round-trip tests | ✅ | 28 pytest cases |
| Real README usage | ✅ | Documented + smoke-tested |

---

## Sprint Position

| Sprint | Focus | Status |
|--------|-------|--------|
| Sprint 1 | Docs + fix original + prove | ✅ Done |

---

## What "Done" Looks Like

- [x] MVP criteria met for converter CLI
- [x] Users can convert splash binary ↔ BMP via CLI/pipes
- [x] Tests and README complete for that path
- [x] AgentFlow memory accurate for handoff

Optional later: real-world Marlin bootscreen fixtures, packaging polish.

---

*Update on milestones.*
