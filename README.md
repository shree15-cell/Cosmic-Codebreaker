🚀 COSMIC CODEBREAKER

The Galactic Signal Mission

An Interactive Constraint Satisfaction Problem (CSP) Based Puzzle Game Using Python

🌌 Project Overview

Cosmic Codebreaker is an interactive, space-themed puzzle game developed using Python and Streamlit. The game is based on the concept of Constraint Satisfaction Problems (CSP), an important concept in Artificial Intelligence.

The player's mission is to restore the lost communication signals of an alien spaceship by completing a 4×4 puzzle grid while satisfying a set of predefined constraints.

🎯 Objectives

- Understand and implement Constraint Satisfaction Problems.
- Apply backtracking search to solve a puzzle.
- Implement the Minimum Remaining Values (MRV) heuristic.
- Develop an interactive game using Python.
- Demonstrate how constraints help solve problems systematically.

🎮 Game Rules

1. Each row must contain the numbers 1, 2, 3 and 4 exactly once.
2. Each column must contain the numbers 1, 2, 3 and 4 exactly once.
3. Each 2×2 subgrid must contain the numbers 1, 2, 3 and 4 exactly once.
4. Pre-filled numbers cannot be changed.
5. Complete the grid while satisfying all constraints to win the mission.

🧠 CSP Formulation

The game is modelled as a Constraint Satisfaction Problem using three main components:

1. Variables

Each of the 16 cells in the 4×4 grid represents a variable.

2. Domains

Each variable can take a value from the domain:

"{1, 2, 3, 4}"

3. Constraints

- Row Constraint: No repeated number in a row.
- Column Constraint: No repeated number in a column.
- Subgrid Constraint: No repeated number in a 2×2 subgrid.

⚙️ Algorithms Used

Backtracking Algorithm

Backtracking is used to find a valid assignment for the empty cells. It assigns a value, checks the constraints and goes back whenever an assignment leads to a dead end.

Minimum Remaining Values (MRV) Heuristic

MRV selects the unassigned cell with the smallest number of available values. This helps the solver identify difficult variables earlier.

🛠️ Technologies Used

- Python
- Streamlit
- Constraint Satisfaction Problems
- Backtracking Search
- Minimum Remaining Values (MRV)

✨ Game Features

- Interactive 4×4 puzzle grid.
- Pre-filled puzzle values.
- Automatic constraint validation.
- Hint system.
- Reset mission functionality.
- Complete solution reveal.
- Victory message and celebration.
- Browser-based gameplay.

▶️ How to Run the Project

Step 1: Clone the repository.

git clone https://github.com/shree15-cell/Cosmic-Codebreaker.git

Step 2: Open the project folder.

cd Cosmic-Codebreaker

Step 3: Install the dependencies.

pip install -r requirements.txt

Step 4: Run the application.

streamlit run app.py

The game will open in your web browser.

📂 Project Structure

Cosmic-Codebreaker/
│
├── app.py
├── requirements.txt
└── README.md

🌐 Project Links

GitHub Repository:

https://github.com/shree15-cell/Cosmic-Codebreaker

Live Game:

Add your Streamlit deployment URL here after deployment.

🏆 Conclusion

Cosmic Codebreaker demonstrates the practical implementation of Constraint Satisfaction Problems through an interactive puzzle game. It combines AI problem-solving techniques, logical reasoning and Python programming to create an engaging gaming experience.

---

Project: Cosmic Codebreaker – The Galactic Signal Mission
Domain: Artificial Intelligence
Concept: Constraint Satisfaction Problem (CSP)
