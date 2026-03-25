This project is being created by Ramit Goyal (25B1049) and Pranav Raj (25B0923), first year students from Department of Computer Science and Engineering, IIT Bombay.
# Mini Game Hub

## Overview
The Mini Game Hub is a secure, multi-user gaming platform that bridges system-level Bash scripting with a graphical Python application. It uses Bash to handle user registration and SHA-256 authenticated logins, which then automatically launches a Python (Pygame) engine. 

### Current Games
* **Tic-Tac-Toe (Expanded):** Played on a 10x10 grid requiring 5-in-a-row to win.
* **Connect Four:** Played on a 7x7 grid with simulated gravity.
* **Othello (Reversi):** Played on an 8x8 grid with disc-trapping mechanics .

---

## Prerequisites
To run this project, you need a Linux/Unix environment (like Ubuntu via WSL) and Python 3 installed. 

Install the required Python libraries:
```bash
pip install pygame-ce numpy matplotlib
```

## 3-Week Project Plan

* **Week 0:** Plan the logic and distribute work for proper execution.
  
* **Week 1:** Build Bash authentication (`main.sh`), Python game engine base class (`game.py`), and NumPy-driven Tic-Tac-Toe.

* **Week 2:** Implement Connect Four, build the Bash leaderboard (`leaderboard.sh`), and integrate Matplotlib charts.

* **Week 3:** Finalize Othello logic, add inline comments, write the LaTeX report, and create the Makefile.
