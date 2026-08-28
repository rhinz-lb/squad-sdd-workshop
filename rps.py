#!/usr/bin/env python3
import random

MOVES = ["rock", "paper", "scissors"]


def decide(player_move, computer_move):
    if player_move == computer_move:
        return "tie"
    wins = {"rock": "scissors", "scissors": "paper", "paper": "rock"}
    if wins[player_move] == computer_move:
        return "player"
    return "computer"


def main():
    while True:
        entry = input("Enter your move (rock/paper/scissors) or quit: ").strip().lower()
        if entry in ("quit", "q"):
            print("Thanks for playing! Goodbye.")
            break
        if entry not in MOVES:
            print("Invalid move. Please type rock, paper, or scissors.")
            continue
        computer_move = random.choice(MOVES)
        outcome = decide(entry, computer_move)
        print(f"Computer chose: {computer_move}")
        if outcome == "player":
            print("You win this round!")
        elif outcome == "computer":
            print("Computer wins this round!")
        else:
            print("It's a tie!")


if __name__ == "__main__":
    main()
