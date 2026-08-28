# Feature Specification: Rock-Paper-Scissors CLI Game

**Feature Branch**: `001-rps-cli-game`

**Created**: 2026-08-28

**Status**: Draft

**Input**: User description: "Interactive Rock-Paper-Scissors CLI game in Python. The player types their move (rock, paper, or scissors); the computer picks randomly; the program prints who won each round; the player can keep playing rounds and quit when done."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Play a round of Rock-Paper-Scissors (Priority: P1)

A player runs the program in a terminal, is prompted for a move, types `rock`, `paper`, or
`scissors`, and immediately sees the computer's move and who won that round.

**Why this priority**: This is the entire game. Without it there is no product.

**Independent Test**: Run the program, type a valid move, and confirm it prints the computer's
move and the round result (win / lose / tie).

**Acceptance Scenarios**:

1. **Given** the game is running and prompting for a move, **When** the player types `rock` and the computer picks `scissors`, **Then** the program prints the computer's move and that the player won.
2. **Given** the game is running, **When** the player types `paper` and the computer picks `paper`, **Then** the program prints that the round is a tie.
3. **Given** the game is running, **When** the player types `scissors` and the computer picks `rock`, **Then** the program prints that the player lost.

---

### User Story 2 - Keep playing and quit when done (Priority: P2)

After each round the player is prompted again, can play as many rounds as they want, and can
type `quit` to exit the game cleanly.

**Why this priority**: Replay and a clean exit make it an interactive game rather than a
one-shot script; still small and part of the happy path.

**Independent Test**: Play two rounds in a row, then type `quit`, and confirm the program ends
without error.

**Acceptance Scenarios**:

1. **Given** a round just finished, **When** the program prompts again, **Then** the player can enter another move and play a new round.
2. **Given** the game is prompting for a move, **When** the player types `quit`, **Then** the program prints a goodbye message and exits.

---

### Edge Cases

- Happy-path POC: robust handling of invalid moves and unexpected input is out of scope. A
  simple reprompt on unrecognized input is acceptable but not required.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST prompt the player to enter a move each round.
- **FR-002**: System MUST accept the moves `rock`, `paper`, and `scissors` from the player.
- **FR-003**: System MUST select the computer's move randomly from `rock`, `paper`, `scissors`.
- **FR-004**: System MUST determine the round outcome using standard rules (rock beats scissors, scissors beats paper, paper beats rock; equal moves tie).
- **FR-005**: System MUST print the computer's move and the round result (player wins, computer wins, or tie) after each round.
- **FR-006**: System MUST let the player play repeated rounds until they choose to stop.
- **FR-007**: System MUST let the player quit by entering `quit`, exiting with a goodbye message.

### Key Entities *(include if feature involves data)*

- **Move**: One of `rock`, `paper`, or `scissors`.
- **Round**: A single play consisting of the player's move, the computer's move, and the outcome.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A player can complete a full round (enter move → see result) in a single interaction.
- **SC-002**: For a valid move, the program always prints the computer's move and a correct win/lose/tie result.
- **SC-003**: A player can play multiple consecutive rounds and then exit cleanly by entering `quit`.

## Assumptions

- The player enters well-formed input (a valid move or `quit`); extensive input validation is out of scope for this POC.
- The game runs interactively in a single terminal session; no scores are persisted between runs.
- No score tracking or tallies are required beyond per-round results (kept minimal per the constitution).
