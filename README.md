# 🎮 Teeko AI Game Player – Minimax Implementation

This project implements an intelligent **AI player for the board game Teeko**, using the **Minimax algorithm** with heuristic evaluation and depth-limited search.  
The AI can play complete Teeko games against various difficulty levels of opponents, optimizing its move selection under time constraints.

---

## 🎯 Project Goals

- Implement an AI capable of playing **Teeko** optimally using **Minimax search**  
- Generate all legal successor game states for both phases (drop and move)  
- Design heuristic and terminal-state evaluation functions  
- Ensure the AI chooses moves within a **5-second time limit**  
- Compete successfully against easy, medium, and hard opponents  
- Extend the AI for bonus credit by challenging the expert (“Challenge”) opponent  

---

## 📘 Summary

**Teeko** is a two-player abstract strategy game played on a **5×5 grid**.  
Each player has **four markers** (black or red) and takes turns trying to form one of two winning configurations:

- **Four in a row** (horizontal, vertical, or diagonal)  
- **A 2×2 square**  

Gameplay has two distinct phases:

1. **Drop phase:** Each player alternates placing their four markers on empty spots.  
2. **Move phase:** Once all markers are placed, players move one marker per turn to an **adjacent** empty cell (no wrapping around edges).

The game ends as soon as a player meets one of the two winning conditions.  
If no one wins after all possible moves, the game is a draw.

---

## ⚙️ How It Works

1️⃣ **Successor Generation:**  
The `succ(state)` function generates all legal successor board configurations.  
- In the **drop phase**, it places the current player's marker in every available cell.  
- In the **move phase**, it identifies movable markers and creates new states by moving them to adjacent empty cells.  
- Wrapping around the edges is **not allowed**.

2️⃣ **Win Evaluation:**  
Two functions are used to check terminal states:
- `game_value(state)` returns:
  - `1` if the AI player has won  
  - `-1` if the opponent has won  
  - `0` if no one has won yet  

3️⃣ **Heuristic Evaluation:**  
`heuristic_game_value(state)` provides a floating-point score in the range **[-1, 1]** to approximate how favorable a state is when it’s non-terminal.  
It:
- Rewards configurations with connected markers or near-wins  
- Penalizes states where the opponent controls key regions  
- Uses `game_value()` internally to detect terminal wins before applying heuristic scoring  

4️⃣ **Minimax Algorithm:**  
The `max_value(state, depth)` and `min_value(state, depth)` functions recursively compute the best possible outcome under the assumption of optimal play.  
A **depth cutoff** (≈3) limits recursion to ensure the AI’s response time remains under 5 seconds.

The algorithm selects the move with:
$$
\text{best\_score} = \max_{a}(\min_{\text{opponent moves}}(\text{score}))
$$

5️⃣ **Time Constraint:**  
Execution time per move is tracked using Python’s `time.time()`; search depth is automatically limited if nearing 5 seconds.

6️⃣ **Gameplay and Testing:**  
The AI is tested against:
- **Easy Opponent:** Win ≥ 75%  
- **Medium Opponent:** Win ≥ 50%  
- **Hard Opponent:** Win ≥ 25%  
- **Challenge Opponent (Extra Credit):** Tie or win for bonus points  

---

### 🧠 Implemented Functions

| Function | Description |
|-----------|-------------|
| `make_move(self, state)` | Determines the next optimal move using Minimax and heuristic scoring |
| `succ(self, state)` | Generates all legal successor states for the current player |
| `game_value(self, state)` | Returns 1 (win), −1 (loss), or 0 (no win) for terminal states |
| `heuristic_game_value(self, state)` | Returns a heuristic float value between −1 and 1 for non-terminal states |
| `max_value(self, state, depth)` | Implements the Max player’s step in Minimax with a depth cutoff |
| `min_value(self, state, depth)` | Implements the Min player’s step in Minimax |
| `time_check(self)` | Ensures all computations complete within the 5-second move limit |
| `challenge_test` | Optional flag for enabling the challenge-level AI benchmark |

---

### 📊 Concepts Demonstrated

- Two-player **zero-sum game tree search**  
- **Minimax algorithm** with depth limitation  
- **Heuristic evaluation** for non-terminal positions  
- **Successor generation** for both drop and move phases  
- **Terminal-state detection** and scoring  
- **Time-bound decision making** under performance constraints  
- **Game theory fundamentals** applied to AI decision logic  

---

### 🧮 Skills Highlighted

Python · Minimax Algorithm · Heuristic Search · Game Theory · Artificial Intelligence · Depth-Limited Search · Time Optimization · Adversarial Reasoning
