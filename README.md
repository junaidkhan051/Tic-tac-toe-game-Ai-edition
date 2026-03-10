# ✦ Tic-Tac-Toe ✦ AI Edition

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-1c2230?style=for-the-badge)

A professional, modern, and aesthetically pleasing Tic-Tac-Toe game built in Python. This project features a custom dark-mode user interface and an intelligent AI opponent powered by the Minimax algorithm.

## ✨ Features

- **Sleek Interface**: Beautiful dark-theme design with smooth hover effects, dynamic resizing, and modern typography.
- **Three Difficulty Levels**:
  - 🟢 **Easy**: The AI makes entirely random moves.
  - 🟡 **Medium**: A balanced mix of random moves and optimal strategies.
  - 🔴 **Hard**: The AI plays perfectly using the Minimax algorithm—it will never lose!
- **Score Tracking**: Automatically keeps track of Player (X) wins, AI (O) wins, and Draws during your gaming session.
- **Visual Feedback**: Real-time status banner, distinct colors for 'X' and 'O', and a pulsing color animation highlighting the winning line.
- **Clean Architecture**: Strong separation of concerns between game logic (`engine.py`) and user interface (`gui.py`).

## 🚀 Getting Started

### Prerequisites

Ensure you have **Python 3.x** installed on your system. Tkinter is included in the standard Python library, so no additional package installations are required.

### Installation

1. **Clone the repository** (or download the source code):
   ```bash
   git clone https://github.com/your-username/tic-tac-toe-ai.git
   cd tic-tac-toe-ai
   ```

2. **Run the game**:
   ```bash
   python gui.py
   ```
   *(On some systems, you may need to use `python3 gui.py`)*

## 🧠 How the AI Works (Minimax Algorithm)

On **Hard** difficulty, the game uses the **Minimax algorithm**, a decision rule used in artificial intelligence, game theory, and decision theory for minimizing the possible loss for a worst-case scenario. 
The AI evaluates all possible future moves and assumes the human player will also play optimally. Because Tic-Tac-Toe is a solved game, playing against this algorithm will result in either an AI win or a Draw.

## 🗂️ Project Structure

- `engine.py`: The brains of the operation. Contains the `TicTacToeLogic` class, which handles board state, win validation, empty cell tracking, and all AI decision-making mechanics.
- `gui.py`: The presentation layer. Contains the `TicTacToeGUI` class handling window rendering, canvas drawing, mouse events, animations, and score updates.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! 
If you have suggestions for improving the code or the GUI, feel free to fork the repository and open a pull request.

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

Distributed under the MIT License. See `LICENSE` for more information.

---
*If you enjoy playing or learning from this project, consider giving it a ⭐ on GitHub!*
