# Squad Decisions

## Active Decisions

### 2026-08-28T07:23:45Z: POC-speed team working agreement
**By:** Robér Hinz (via Squad Coordinator, Init Mode)
**What:**
- This squad ships proof-of-concept apps fast — NOT for production. Prioritize speed and a working demo over robustness, scale, or polish.
- **Definition of done:** the app runs and the happy path works end-to-end. No gold-plating.
- **Spec-kit is mandatory; no work happens outside it.** SpecKit (Spec-Kit Expert) owns and drives the workflow: constitution → specify → plan → tasks → implement. Uses `clarify` only when a spec is genuinely ambiguous; skips `analyze`.
- **Never skip ahead:** no planning before specs exist, no code before tasks exist. The rest of the team follows SpecKit's artifacts.
- **Tester** runs only a quick happy-path smoke test — no edge cases, no coverage chasing — then moves on.
- **Model assignments:** Lead & SpecKit → Claude Opus 4.8 (deep reasoning/architecture where mistakes cost most); Implementer → Claude Sonnet 4.6 (coding + speed/cost for high volume); Tester, Admin & Coordinator → Claude Haiku 4.5 (fastest/cheapest for lightweight routine work).
- **First objective:** interactive Rock-Paper-Scissors CLI app in Python.
**Why:** Establishes the team's operating contract and model policy at casting time so every agent inherits it.

### 2026-08-28T07:38:29Z: Spec Kit artifacts for Rock-Paper-Scissors CLI
**By:** SpecKit (Spec-Kit Expert)
**Status:** Proposed
**Context:** First build for the team: an interactive Rock-Paper-Scissors CLI game in Python. Drove the Spec Kit workflow through constitution → specify → plan → tasks. POC ethos: speed, happy-path only, no gold-plating.
**Decision / Artifacts produced:**
- **Feature branch**: `001-rps-cli-game`
- **Constitution**: `.specify/memory/constitution.md` (v1.0.0 — lean POC principles: speed over polish, happy-path first, minimal scope, no gold-plating, order-is-law)
- **Spec**: `specs/001-rps-cli-game/spec.md` (+ `checklists/requirements.md`) — happy path only, 7 functional requirements, 2 user stories (play a round P1, replay+quit P2)
- **Plan**: `specs/001-rps-cli-game/plan.md` — Python 3, standard library only, single-file `rps.py` at repo root, no external deps
- **Tasks**: `specs/001-rps-cli-game/tasks.md` — 10 dependency-ordered tasks (Setup → Foundational → US1 → US2 → Polish) for the Implementer

#### Notes
- **clarify**: SKIPPED — RPS happy path is unambiguous; no build-blocking ambiguity.
- **analyze**: SKIPPED per team convention.
- Next: hand `tasks.md` to the Implementer to write `rps.py`; Tester smoke-tests the happy path.

### 2026-08-28T07:38:29Z: RPS CLI Build
**By:** Implementer
**Branch**: 001-rps-cli-game
**Summary:** Implemented `rps.py` at the repo root per tasks.md (T001–T009 completed).
**Decisions Made:**
- T001–T009 all implemented in a single file `rps.py` (standard library only, no external deps).
- T009 (invalid input hint) implemented as it's a one-liner and keeps the happy path clean.
- T010 is a manual smoke test delegated to the Tester; not skipped, just not automatable here.
- No extra features, no abstractions beyond what the tasks required.
**Status:** All tasks complete. File passes syntax check and piped smoke test end-to-end.

## Governance

- All meaningful changes require team consensus
- Document architectural decisions here
- Keep history focused on work, decisions focused on direction
