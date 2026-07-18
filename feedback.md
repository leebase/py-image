# Feedback Log

> **AI Review Workflow**: One AI codes, another reviews and documents feedback here.
>
> Structure: Most recent feedback at top. Each entry includes reviewer, status, and actionable items.

---

## Feedback Entries (Newest First)

*(No project-specific reviews yet. Scaffold example entries removed 2026-07-18.)*

---

## Feedback Categories

Use these prefixes for consistent organization:

- **[ARCHITECTURE]** — Structural decisions, patterns, abstractions
- **[CODE]** — Implementation details, logic, algorithms
- **[API]** — Interface design, CLI arguments, public functions
- **[DOCS]** — Documentation, comments, README
- **[TEST]** — Test coverage, test quality, edge cases
- **[PERF]** — Performance, efficiency, resource usage
- **[SEC]** — Security considerations
- **[UX]** — User experience, error messages, workflow
- **[STYLE]** — Code style, formatting, naming

## Status Legend

- 🟡 **Pending** — Feedback received, action not yet taken
- 🟢 **Actioned** — Changes implemented and verified
- 🔴 **Declined** — Intentionally not addressed (include rationale)
- ⚪ **Superseded** — Overtaken by later decisions (link to new feedback)

## How to Use This File

### As a Reviewer

1. Add a new entry at the top with date and reviewer name
2. Fill findings with specific locations
3. Set status to 🟡 Pending
4. Assign action items if known

### As a Coder

1. Read feedback from top (most recent)
2. Address high priority items first
3. Update checkboxes as you complete items
4. Change status to 🟢 Actioned when complete
5. Add a brief note about what was done

### When to Decline

1. Change status to 🔴 Declined
2. Add rationale under Context/Notes
3. Tag the original reviewer for discussion

### Entry template

```markdown
### YYYY-MM-DD — Review by {REVIEWER_NAME}

**Status**: 🟡 Pending

**Scope**: [files / features]

**Findings**:

1. **[CATEGORY] Brief description**
   - **Location**: `path/to/file:line`
   - **Issue**: ...
   - **Recommendation**: ...
   - **Priority**: 🔴 High / 🟡 Medium / 🟢 Low

**Action Items**:
- [ ] Item 1

**Context/Notes**:
...
```

---

*This file is a living document. Keep feedback actionable, specific, and kind.*
