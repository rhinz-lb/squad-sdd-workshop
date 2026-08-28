<!--
Sync Impact Report
- Version change: (initial) → 1.0.0
- Modified principles: none (initial ratification)
- Added sections: Core Principles (I–V), Constraints & Scope, Development Workflow, Governance
- Removed sections: none
- Follow-up TODOs: none
-->

# Squad SDD Workshop Constitution

## Core Principles

### I. Speed Over Polish
This is a POC-speed shop, not a production shop. Always favor the fastest path to a
working demo over robustness, scale, or elegance. Ship first, refine never (unless
asked). Optimization, abstraction, and polish are out of scope by default.

### II. Happy-Path First
Build only the primary success path. Edge cases, invalid input handling, and failure
recovery are NOT built unless they are part of the demoed happy path. When in doubt,
assume well-behaved input and move on.

### III. Minimal Scope (YAGNI)
Build the smallest thing that makes the demo work. No feature is added "for later."
No configuration, extensibility, or generality beyond what the current demo requires.
Every artifact is trimmed to just enough.

### IV. No Gold-Plating
Definition of done is: the app runs and the happy path works end-to-end. Nothing more.
No extra logging, metrics, tests, docs, or hardening beyond that bar. Reject any work
that exceeds the demo requirement.

### V. Order Is Law
No planning before specs exist; no code before tasks exist. The spec-kit workflow runs
in strict order (constitution → specify → plan → tasks → implement). Nobody skips ahead.
`clarify` is used only for genuine, build-blocking ambiguity; `analyze` is skipped.

## Constraints & Scope

- Prefer the standard library and single-file solutions; avoid external dependencies
  unless the demo cannot work without them.
- Keep artifacts (spec.md, plan.md, tasks.md) minimal and unambiguous.
- Interactive CLI apps target Python 3 with the standard library only unless stated.

## Development Workflow

- Each phase is driven through its matching spec-kit skill and produces the owning artifact.
- Artifacts are the single source of truth the rest of the team follows.
- The Implementer writes code from tasks.md; the Tester smoke-tests the happy path.

## Governance

This constitution supersedes ad-hoc practice for POC work. Amendments are made by
updating this file with a version bump and a Sync Impact Report. Versioning follows
semantic rules: MAJOR for principle removals/redefinitions, MINOR for added or expanded
guidance, PATCH for clarifications. Compliance check is simple: if work exceeds the
happy-path demo bar, it violates this constitution.

**Version**: 1.0.0 | **Ratified**: 2026-08-28 | **Last Amended**: 2026-08-28
