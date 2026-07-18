# WHERE_AM_I — py-image

> Product-level orientation. Session GPS: `context.md`.

---

## Project Health

| Attribute | Value |
|-----------|-------|
| **Project** | py-image |
| **Current Phase** | Phase 2 review + hardening complete |
| **Overall Status** | 🟢 Audited tool with strict validation and automated proof |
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
| Round-trip tests | ✅ | 37 pytest cases |
| Real README usage | ✅ | Documented + smoke-tested |
| Strict input validation | ✅ | Malformed groups fail with line/group errors |
| Supplied 11-group fixture | ✅ | Byte-exact round-trip through 88×1 BMP |

---

## Sprint Position

| Sprint | Focus | Status |
|--------|-------|--------|
| Sprint 1 | Docs + fix original + prove | ✅ Done |
| Sprint 2 | Independent review + hardening | ✅ Done |

---

## What "Done" Looks Like

- [x] MVP criteria met for converter CLI
- [x] Users can convert splash binary ↔ BMP via CLI/pipes
- [x] Tests and README complete for that path
- [x] AgentFlow memory accurate for handoff
- [x] Official Marlin context checked and audit findings recorded
- [x] 37 tests + formatter + linter + wheel + CLI smoke pass

Optional later: real-world Marlin bootscreen fixtures, packaging polish.

---

*Update on milestones.*
