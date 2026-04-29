# Multi-Game Hub (Connect4, TicTacToe, Othello)

By Ramit Goyal (25B1049) and Pranav raj (25B1023), first year IIT Bombay CSE students.
A simple interactive game hub built with Python, Pygame, and Bash. This project includes user authentication, score tracking, and visual statistics.

## 📂 Project Structure
- `hub/main.sh`: The entry point for the project (handles login).
- `hub/game.py`: The main GUI menu to select games.
- `hub/games/`: Folder containing game logic (Connect4, TicTacToe, Othello).
- `hub/history.csv`: Stores game results for the leaderboard.
- `plot.py`: Generates Matplotlib charts for wins and popularity.

## 🚀 How to Run
1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
2. **Run**:
   ```bash
   bash hub/main.sh
