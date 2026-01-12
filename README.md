# 5 Crowns Card Game

A Python implementation of the popular card game **5 Crowns** with a graphical user interface.

## Game Overview

5 Crowns is a rummy-style card game where the objective is to have the lowest score after completing all 11 rounds. Players form "books" (sets of same rank) and "runs" (consecutive cards of same suit) to go out each round.

## Features

- ✅ Full game implementation with all 11 rounds
- ✅ Rotating wild cards (3s in round 1, 4s in round 2, ..., Kings in round 11)
- ✅ Jokers are always wild
- ✅ Beautiful graphical interface using tkinter
- ✅ Score tracking across all rounds
- ✅ Valid hand checking for going out

## Requirements

- Python 3.7 or higher
- tkinter (usually included with Python)

## Installation

No external dependencies required! Just make sure you have Python installed.

## How to Run

```bash
python main.py
```

Or directly:

```bash
python gui.py
```

## How to Play

1. **Start the Game**: The game automatically starts with Round 1 (3 cards dealt)

2. **Your Turn**:
   - **Draw a card**: Click "Draw from Deck" or "Draw from Discard"
   - **Select a card**: Click on a card in your hand to select it
   - **Discard**: Click "Discard Selected Card" to end your turn

3. **Going Out**:
   - When you can arrange all your cards into valid books and/or runs, the "Go Out!" button will be enabled
   - Click it to go out and end the round
   - Your score is calculated based on remaining cards

4. **Scoring**:
   - Number cards (3-10): Face value
   - Jack: 11 points
   - Queen: 12 points
   - King: 13 points
   - Joker: 50 points
   - Current wild card: 20 points

5. **Next Round**: After each round, click "Next Round" to continue

6. **Winning**: After 11 rounds, the player with the lowest total score wins!

## Game Rules

### Valid Combinations

- **Book**: Three or more cards of the same rank (any suits)
  - Example: 7♠ 7♦ 7★
  
- **Run**: Three or more consecutive cards of the same suit
  - Example: 4♣ 5♣ 6♣

### Wild Cards

- **Jokers**: Always wild (50 points if unused)
- **Round Wild**: Changes each round
  - Round 1: 3s are wild
  - Round 2: 4s are wild
  - ...
  - Round 11: Kings are wild (20 points if unused)

## Project Structure

```
.
├── main.py          # Entry point
├── gui.py           # Graphical user interface
├── game.py          # Game logic and rules
├── cards.py        # Card and deck classes
├── requirements.txt # Dependencies (none needed)
└── README.md        # This file
```

## Game Flow

1. Round starts with cards dealt (3 cards in round 1, increasing to 13 in round 11)
2. Player draws a card (from deck or discard pile)
3. Player selects and discards a card
4. Repeat until player can go out
5. Score is calculated for unused cards
6. Next round begins
7. After 11 rounds, game ends and winner is determined

## Notes

- The game currently supports single-player mode
- The "going out" check uses a simplified algorithm - in a full implementation, you might want to manually arrange your cards
- All game rules follow the official 5 Crowns rules

## License

This is a personal project for educational purposes.

## Enjoy Playing!

Have fun playing 5 Crowns! Remember: "The game isn't over 'til the Kings go wild!" 👑
