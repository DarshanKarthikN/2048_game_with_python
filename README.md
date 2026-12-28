# 2048

A desktop 2048-style puzzle game made with Python, Pygame, and NumPy. Slide numbered tiles around a 4-by-4 board, combine matching values, and try to build a tile worth 2048.

The game is a small, single-file project: run `2048.py` to open the game window. It does not need a separate asset folder or configuration file.

## Features

- 4-by-4 tile board in a 600-by-600 game window.
- Keyboard controls for moving tiles in all four directions.
- Matching tiles combine, and each merge adds the resulting tile's value to the score.
- New tiles appear after a move changes the board.
- A score display, game-over message, and keyboard restart.
- The game continues after you reach 2048; there is no separate victory screen.

## Requirements

- Python 3
- Pygame
- NumPy

## Installation and launch

Open a terminal in the project folder (the folder containing `2048.py` and this README).

### Windows

Install the dependencies:

```powershell
py -m pip install pygame numpy
```

Run the game:

```powershell
py 2048.py
```

If the `py` launcher is not available, use `python` instead:

```powershell
python -m pip install pygame numpy
python 2048.py
```

### macOS or Linux

Use the Python 3 command available on your system:

```bash
python3 -m pip install pygame numpy
python3 2048.py
```

The game opens in its own window. Close the window to exit.

## How to play

| Key | Action |
| --- | --- |
| Up arrow | Move tiles upward |
| Down arrow | Move tiles downward |
| Left arrow | Move tiles to the left |
| Right arrow | Move tiles to the right |
| R | Restart the game |

### Tile movement and merging

Choose a direction to slide the tiles. Tiles move as far as they can in that direction. When two tiles with the same value meet, they merge into one tile whose value is their sum—for example, two `8` tiles combine into a `16` tile.

A tile created by a merge cannot merge a second time during the same move. When a move changes the board, a new tile appears in an empty space. A move that leaves the board unchanged does not add a tile.

### New tiles and score

Each spawned tile is selected at random:

- `2` appears 75% of the time.
- `4` appears 25% of the time.

The score increases by the value of the tile produced by each merge. For example, merging two `16` tiles adds `32` points.

### Starting and ending a game

A new game starts with one `4` tile on the board and a score of zero. Press **R** at any time to reset the board and score to their starting state.

The game ends when all 16 spaces are occupied and no horizontally or vertically adjacent tiles have the same value. Reach 2048 to achieve the usual 2048 puzzle goal; the game does not stop or display a special win state at that point, and you can continue playing until there are no legal moves.

## Project structure

```text
2048/
├── 2048.py    # Game logic, drawing, keyboard input, and main loop
└── README.md  # Setup and gameplay instructions
```

## Implementation notes

- **Pygame** creates the window, draws the board and score, and handles keyboard and window events.
- **NumPy** is used to randomly choose and position new tiles.
- The board is represented as a 4-by-4 grid. The game loop processes input, updates the board and score, checks for game over, and redraws the screen.

## Troubleshooting

- **`No module named pygame` or `No module named numpy`:** Install the dependencies with the command for your platform above. Make sure you use the same Python command to install packages and run the game.
- **`python` or `py` is not recognized:** Install Python 3 and ensure the Python launcher or executable is available in your terminal, then reopen the terminal.
- **The game window does not appear:** Run the command from a desktop session that can open graphical applications, and check the terminal for an error message.

