# Implementation Plan: Rock-Paper-Scissors CLI Game

**Branch**: `001-rps-cli-game` | **Date**: 2026-08-28 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification from `/specs/001-rps-cli-game/spec.md`

## Summary

Build an interactive Rock-Paper-Scissors CLI game in Python. The program loops: prompt the
player for a move, pick the computer's move randomly, compare using standard RPS rules, print
the computer's move and the round result, and repeat until the player types `quit`. Single-file
Python 3 script using only the standard library. POC scope — happy path only.

## Technical Context

**Language/Version**: Python 3 (3.8+; whatever is on the workshop machine)

**Primary Dependencies**: None — Python standard library only (`random` for the computer move)

**Storage**: N/A (no persistence; state lives in the running process)

**Testing**: Manual smoke test by the Tester (run it, play a round, quit). No automated test suite for this POC.

**Target Platform**: Local terminal (Linux/macOS/Windows with Python 3)

**Project Type**: Single-file CLI application

**Performance Goals**: N/A — interactive human-speed game

**Constraints**: No external dependencies; runs with a plain `python3 <file>` invocation

**Scale/Scope**: One player, one terminal session, a handful of rounds per run

## Constitution Check

*GATE: Must pass before implementation.*

- **Speed Over Polish**: PASS — single-file stdlib script, no frameworks or build step.
- **Happy-Path First**: PASS — only valid moves and `quit` are specified; invalid-input hardening deferred.
- **Minimal Scope (YAGNI)**: PASS — no scores, config, or persistence.
- **No Gold-Plating**: PASS — no logging, tests, or extra structure beyond a working game.
- **Order Is Law**: PASS — constitution → spec → plan complete; tasks come next; no code yet.

No violations. Complexity Tracking not required.

## Project Structure

### Documentation (this feature)

```text
specs/001-rps-cli-game/
├── spec.md              # Feature specification
├── plan.md              # This file
├── tasks.md             # Created next by /speckit-tasks
└── checklists/
    └── requirements.md  # Spec quality checklist
```

### Source Code (repository root)

```text
rps.py                   # Single-file Rock-Paper-Scissors CLI game (entire app)
```

**Structure Decision**: Single-file script `rps.py` at the repository root. No package layout,
`src/`, or test directories — the whole POC is one file, consistent with the constitution's
speed-and-minimalism principles.

### Design Notes (for the Implementer)

- `MOVES = ["rock", "paper", "scissors"]`; computer move via `random.choice(MOVES)`.
- Winner logic: a move beats the one it precedes cyclically — rock→scissors, scissors→paper,
  paper→rock. Equal moves tie. A small dict/`beats` map or index math is fine.
- Main loop: prompt with `input()`, lowercase/strip the entry; `quit` (or `q`) exits with a
  goodbye message; a recognized move plays a round and prints computer move + result; anything
  else may simply reprompt (optional, not required).
- Guard the loop under `if __name__ == "__main__":` and wrap in a `main()` function.

## Complexity Tracking

No constitution violations — section intentionally empty.
