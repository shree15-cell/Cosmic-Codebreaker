import streamlit as st
import copy

st.set_page_config(
    page_title="Cosmic Codebreaker",
    page_icon="🚀",
    layout="centered"
)

# ---------------- PUZZLE ----------------

INITIAL_GRID = [
    [1, 0, 0, 4],
    [0, 4, 1, 0],
    [0, 1, 4, 0],
    [4, 0, 0, 1]
]

NUMBERS = [1, 2, 3, 4]

# ---------------- CSP: DOMAIN ----------------

def get_domain(grid, row, col):
    used = set()

    for j in range(4):
        used.add(grid[row][j])

    for i in range(4):
        used.add(grid[i][col])

    start_row = (row // 2) * 2
    start_col = (col // 2) * 2

    for i in range(start_row, start_row + 2):
        for j in range(start_col, start_col + 2):
            used.add(grid[i][j])

    return [n for n in NUMBERS if n not in used]


# ---------------- CSP: MRV HEURISTIC ----------------

def find_best_cell(grid):
    best_cell = None
    best_domain = None

    for r in range(4):
        for c in range(4):
            if grid[r][c] == 0:
                domain = get_domain(grid, r, c)

                if best_domain is None or len(domain) < len(best_domain):
                    best_cell = (r, c)
                    best_domain = domain

    return best_cell, best_domain


# ---------------- CSP: BACKTRACKING ----------------

def solve_csp(grid):
    cell, domain = find_best_cell(grid)

    if cell is None:
        return True

    if not domain:
        return False

    row, col = cell

    for value in domain:
        grid[row][col] = value

        if solve_csp(grid):
            return True

        grid[row][col] = 0

    return False


def get_solution(grid):
    solution = copy.deepcopy(grid)

    if solve_csp(solution):
        return solution

    return None


# ---------------- CHECK CONSTRAINTS ----------------

def check_conflicts(grid):
    conflicts = set()

    # Check rows
    for r in range(4):
        for c in range(4):
            value = grid[r][c]

            if value == 0:
                continue

            for j in range(c + 1, 4):
                if grid[r][j] == value:
                    conflicts.add((r, c))
                    conflicts.add((r, j))

    # Check columns
    for c in range(4):
        for r in range(4):
            value = grid[r][c]

            if value == 0:
                continue

            for i in range(r + 1, 4):
                if grid[i][c] == value:
                    conflicts.add((r, c))
                    conflicts.add((i, c))

    # Check 2x2 boxes
    for box_r in range(0, 4, 2):
        for box_c in range(0, 4, 2):
            cells = []

            for r in range(box_r, box_r + 2):
                for c in range(box_c, box_c + 2):
                    if grid[r][c] != 0:
                        cells.append((r, c))

            for i in range(len(cells)):
                for j in range(i + 1, len(cells)):
                    r1, c1 = cells[i]
                    r2, c2 = cells[j]

                    if grid[r1][c1] == grid[r2][c2]:
                        conflicts.add((r1, c1))
                        conflicts.add((r2, c2))

    return conflicts


# ---------------- SESSION STATE ----------------

if "initialized" not in st.session_state:
    for r in range(4):
        for c in range(4):
            st.session_state[f"cell_{r}_{c}"] = INITIAL_GRID[r][c]

    st.session_state.hints = 0
    st.session_state.won = False
    st.session_state.initialized = True


def read_board():
    return [
        [
            st.session_state[f"cell_{r}_{c}"]
            for c in range(4)
        ]
        for r in range(4)
    ]


# ---------------- DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #090b24, #17113c, #101b36);
    color: white;
}

h1, h2, h3, p, label {
    color: white !important;
}

.block-container {
    max-width: 850px;
    padding-top: 2rem;
}

div[data-testid="stMetric"] {
    background: #24234d;
    padding: 15px;
    border-radius: 12px;
}

.stButton button {
    border-radius: 10px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)


# ---------------- GAME TITLE ----------------

st.title("🚀 COSMIC CODEBREAKER")
st.subheader("🌌 The Galactic Signal Mission")

st.write(
    "An alien spaceship has lost its communication signals. "
    "Your mission is to restore the four signals and save the galaxy!"
)

st.divider()


# ---------------- GAME INFORMATION ----------------

col1, col2, col3 = st.columns(3)

col1.metric("🪐 Grid Size", "4 × 4")
col2.metric("💡 Hints Used", st.session_state.hints)
col3.metric("🎯 Signals", "1 - 4")

st.info("""
**MISSION RULES**

1. Each row must contain 1, 2, 3 and 4 exactly once.
2. Each column must contain 1, 2, 3 and 4 exactly once.
3. Each 2×2 sector must contain 1, 2, 3 and 4 exactly once.
4. Pre-filled numbers cannot be changed.
""")

st.subheader("🛸 Galactic Signal Grid")


# ---------------- RESET AND HINT ----------------

col1, col2 = st.columns(2)

with col1:
    if st.button("🔄 RESET MISSION", use_container_width=True):
        for r in range(4):
            for c in range(4):
                st.session_state[f"cell_{r}_{c}"] = INITIAL_GRID[r][c]

        st.session_state.hints = 0
        st.session_state.won = False
        st.rerun()

with col2:
    if st.button("💡 GET A HINT", use_container_width=True):
        current = read_board()
        conflicts = check_conflicts(current)

        if conflicts:
            st.warning("Resolve your conflicting numbers before requesting a hint.")

        else:
            solution = get_solution(current)

            if solution is None:
                st.warning("No valid completion exists for your current entries.")

            else:
                cell, domain = find_best_cell(current)

                if cell is None:
                    st.info("All cells are already filled!")

                else:
                    r, c = cell
                    st.session_state[f"cell_{r}_{c}"] = solution[r][c]
                    st.session_state.hints += 1
                    st.session_state.won = False
                    st.rerun()


# ---------------- INTERACTIVE GRID ----------------
st.subheader("🛸 Galactic Signal Grid")

st.markdown("""
<style>
div[data-testid="stHorizontalBlock"] {
    flex-wrap: nowrap !important;
    gap: 4px !important;
}

div[data-testid="column"] {
    min-width: 0 !important;
    width: 25% !important;
    flex: 1 1 25% !important;
}

div[data-testid="stSelectbox"] {
    min-width: 0 !important;
}

div[data-testid="stSelectbox"] label {
    font-size: 10px !important;
}

div[data-testid="stSelectbox"] div[data-baseweb="select"] {
    min-width: 0 !important;
}
</style>
""", unsafe_allow_html=True)

for r in range(4):
    cols = st.columns(4, gap="small")

    for c in range(4):
        with cols[c]:
            key = f"cell_{r}_{c}"

            st.selectbox(
                f"R{r+1} C{c+1}",
                options=[0, 1, 2, 3, 4],
                format_func=lambda x: "—" if x == 0 else str(x),
                key=key,
                disabled=(INITIAL_GRID[r][c] != 0)
            )

# ---------------- ANSWER VALIDATION ----------------

st.divider()

if st.button("⚡ CHECK MY SOLUTION", use_container_width=True):

    board = read_board()
    conflicts = check_conflicts(board)

    if conflicts:
        st.error(
            "❌ Signal conflict detected! "
            "Check your rows, columns and 2×2 sectors."
        )

    elif any(0 in row for row in board):
        st.warning(
            "⚠️ Mission incomplete! Fill all the empty cells."
        )

    else:
        st.session_state.won = True

        st.success(
            "🏆 MISSION SUCCESSFUL! "
            "You restored the Galactic Communication System!"
        )

        st.balloons()


# ---------------- SOLUTION REVEAL ----------------

def reveal_complete_solution():

    solution = get_solution(INITIAL_GRID)

    if solution is not None:

        for r in range(4):
            for c in range(4):
                st.session_state[f"cell_{r}_{c}"] = solution[r][c]

        st.session_state.won = True
        st.session_state.revealed = True

    else:
        st.session_state.revealed = False


with st.expander("🔐 REVEAL MISSION SOLUTION"):

    st.write("Need help? Reveal one complete valid solution.")

    st.button(
        "🚀 REVEAL COMPLETE SOLUTION",
        on_click=reveal_complete_solution,
        use_container_width=True
    )

    if st.session_state.get("revealed", False):
        st.success("🏆 COMPLETE SOLUTION REVEALED! Check the Galactic Signal Grid above.")
# ---------------- FOOTER ----------------

st.divider()

st.markdown("""
<div style="text-align:center;">
    <h3>🌠 GALAXY SAVED!</h3>
    <p>Powered by Constraint Satisfaction Problems</p>
    <p>Python | Backtracking | MRV | Streamlit</p>
</div>
""", unsafe_allow_html=True)