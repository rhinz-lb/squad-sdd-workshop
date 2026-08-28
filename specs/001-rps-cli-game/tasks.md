---

description: "Task list for the Rock-Paper-Scissors CLI game"
---

# Tasks: Rock-Paper-Scissors CLI Game

**Input**: Design documents from `/specs/001-rps-cli-game/`

**Prerequisites**: plan.md (required), spec.md (required for user stories)

**Tests**: No automated tests for this POC. Validation is a manual smoke test by the Tester.

**Organization**: Tasks are grouped by user story. The whole app is one file, `rps.py`, at the
repository root, so tasks touch the same file and are mostly sequential.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2)

## Path Conventions

- Single-file CLI at repo root: `rps.py`. No `src/` or `tests/` directories (POC — see plan.md).

---

## Phase 1: Setup

- [ ] T001 Create `rps.py` at the repository root with a shebang (`#!/usr/bin/env python3`), `import random`, a `main()` function, and an `if __name__ == "__main__": main()` guard.
- [ ] T002 In `rps.py`, define `MOVES = ["rock", "paper", "scissors"]` as the list of valid moves.

## Phase 2: Foundational (blocking prerequisites)

- [ ] T003 In `rps.py`, implement a `decide(player_move, computer_move)` helper that returns the round outcome ("player", "computer", or "tie") using standard rules: rock beats scissors, scissors beats paper, paper beats rock; equal moves tie. (Satisfies FR-004)

## Phase 3: User Story 1 — Play a round (Priority: P1) 🎯 MVP

**Goal**: Player enters a valid move and immediately sees the computer's move and who won.

**Independent Test**: Run `python3 rps.py`, type `rock` (or `paper`/`scissors`), and confirm it prints the computer's move and the correct win/lose/tie result.

- [ ] T004 [US1] In `main()`, prompt the player for a move each iteration using `input(...)`, then normalize the entry with `.strip().lower()`. (Satisfies FR-001, FR-002)
- [ ] T005 [US1] In `main()`, generate the computer's move with `random.choice(MOVES)`. (Satisfies FR-003)
- [ ] T006 [US1] In `main()`, call `decide(...)` and print the computer's move plus the round result — player wins, computer wins, or tie — in a clear, friendly message. (Satisfies FR-005, SC-002)

## Phase 4: User Story 2 — Keep playing and quit (Priority: P2)

**Goal**: Player can play repeated rounds and exit cleanly by typing `quit`.

**Independent Test**: Play two rounds, then type `quit`; confirm the program prints a goodbye message and exits without error.

- [ ] T007 [US2] Wrap the prompt/round logic in `main()` in a loop so the player is prompted again after each round and can play multiple consecutive rounds. (Satisfies FR-006, SC-003)
- [ ] T008 [US2] In the loop, when the normalized entry is `quit` (accept `q` as well), print a goodbye message and break/return to exit cleanly. (Satisfies FR-007)

## Phase 5: Polish (minimal)

- [ ] T009 Optional: if the entry is neither a valid move nor `quit`, print a brief hint and reprompt (do NOT add heavy validation — happy path is the priority per the constitution).
- [ ] T010 Manual smoke test: run `python3 rps.py`, play one round of each result type where possible, then `quit`, and confirm no errors. (Handoff to Tester)

---

## Dependencies & Execution Order

- **Setup (T001–T002)** → **Foundational (T003)** → **US1 (T004–T006)** → **US2 (T007–T008)** → **Polish (T009–T010)**.
- US1 is the MVP: after T006 the game plays a single round end-to-end.
- US2 builds directly on US1's round logic (same `main()` loop), so it follows US1.
- All tasks edit the single file `rps.py`, so there is little parallelism; run them in order.

## Implementation Strategy

- Deliver the MVP first: complete Phases 1–3 to get one playable round (US1).
- Then add Phase 4 (US2) for replay + quit — this completes the full happy path from the spec.
- Phase 5 is optional/minimal; the Tester's smoke test (T010) is the definition-of-done check.
