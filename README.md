# Amulet of Ages - Python text adventure

A short text adventure that runs in the terminal. You stand at the edge of a mysterious forest looking for the legendary Amulet of Ages and have to pick a path. What you pick up on the way decides whether you survive the monster at the end, and the game keeps a score. When the run is over it shows your total score and asks if you want to play again.

## What it does

- Prints the story line by line with a short pause between lines
- Two branches: a narrow overgrown path (a monster) and an uphill path (a random item)
- Inventory: if you are carrying the sword, you beat the monster
- Score: +10 for winning the fight, -5 for losing, shown at the end of the run
- Play-again loop that resets the inventory and the score

## Technologies

- Python 3
- Standard library only (`time` for the delayed printing, `random` for the item on the right path)

## How to run

```bash
python3 adventure_game.py
```

Type `1` for the left path or `2` for the right path at the prompt, and `yes` or `no` when it asks whether to play again. Lines print with a two second pause, so a full run takes a little while.
