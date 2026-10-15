# Tic-Tac-Toe — AI Edition

A desktop Tic-Tac-Toe game built with **Python and Tkinter**, featuring three AI difficulty settings and a Minimax-based opponent with alpha-beta pruning.

<p align="left">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/GUI-Tkinter-334155?style=flat-square" alt="Tkinter" />
  <img src="https://img.shields.io/badge/AI-Minimax-7C3AED?style=flat-square" alt="Minimax" />
</p>

## Features

- **Easy:** AI chooses randomly from legal moves.
- **Medium:** AI sometimes plays randomly and otherwise uses the Minimax strategy.
- **Hard:** AI uses Minimax to select an optimal move.
- Score tracking for player wins, AI wins, and draws during the current session
- Dark desktop UI with hover states and a highlighted winning line
- Separate game engine and UI modules

## Tech Stack

- Python 3
- Tkinter for the graphical interface
- Minimax with alpha-beta pruning for AI move selection
- Python standard library only

## Run Locally

1. Clone the repository:
   ```bash
   git clone https://github.com/junaidkhan051/Tic-tac-toe-game-Ai-edition.git
   cd Tic-tac-toe-game-Ai-edition
   ```
2. Run the interface:
   ```bash
   python gui.py
   ```
   On some systems, use `python3 gui.py`.

Tkinter is included with many standard Python installations. On Linux, it may need to be installed through your distribution's package manager.

## Project Structure

```text
Tic-tac-toe-game-Ai-edition/
├── engine.py   # Board state, winner checks, and AI logic
└── gui.py      # Tkinter interface and game interactions
```

## AI Approach

The Minimax algorithm evaluates possible future board states assuming both players choose strong moves. Alpha-beta pruning skips branches that cannot affect the final decision. The Easy mode is random; Medium mixes random and optimal choices; Hard uses the search strategy consistently.

## Roadmap

- Add unit tests for winner detection and legal moves
- Make move evaluation and state restoration easier to test
- Add a new-game control and optional move history
- Capture a real gameplay screenshot and attach it here

## Author

**Junaid Khan** · [GitHub](https://github.com/junaidkhan051) · [LinkedIn](https://www.linkedin.com/in/junaid-khan-46b765319/)
