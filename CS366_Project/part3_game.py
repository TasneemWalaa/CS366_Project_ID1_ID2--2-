# Part 3 - "Win-a-Coupon" Game AI
# Lecture 06: Minimax and Alpha-Beta pruning
# The AI plays X (MAX), the customer plays O (MIN).
# Scores: X wins = +1, O wins = -1, draw = 0.
from data import *

# the 8 winning lines (3 in a row, column or diagonal)
LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8),
         (0, 3, 6), (1, 4, 7), (2, 5, 8),
         (0, 4, 8), (2, 4, 6)]

INFINITY = 1000      # a number bigger than any score (used for alpha and beta)


def winner(board):
    """Return 'X' or 'O' if someone has 3 in a row, otherwise None."""
    for a, b, c in LINES:
        if board[a] in ("X", "O") and board[a] == board[b] and board[b] == board[c]:
            return board[a]
    return None


def empty_cells(board):
    """Indexes of the empty cells, in order 0 -> 8."""
    cells = []
    for i in range(9):
        if board[i] not in ("X", "O"):
            cells.append(i)
    return cells


def score_if_finished(board):
    """Return +1 / -1 / 0 if the game is over, or None if it is not over."""
    who = winner(board)
    if who == "X":
        return 1
    if who == "O":
        return -1
    if len(empty_cells(board)) == 0:
        return 0                      # full board = draw
    return None


# ------------------------------------------------------------------
# a. MINIMAX
# ------------------------------------------------------------------
minimax_calls = 0                     # counts the function calls


def minimax(board, x_turn):
    """Value of the board. x_turn = True when it is X's (MAX) turn."""
    global minimax_calls
    minimax_calls = minimax_calls + 1

    result = score_if_finished(board)
    if result is not None:            # leaf: the game is over
        return result

    if x_turn:                        # MAX node: take the maximum
        best = -INFINITY
        for cell in empty_cells(board):
            board[cell] = "X"
            value = minimax(board, False)
            board[cell] = " "         # undo the move
            if value > best:
                best = value
        return best
    else:                             # MIN node: take the minimum
        best = INFINITY
        for cell in empty_cells(board):
            board[cell] = "O"
            value = minimax(board, True)
            board[cell] = " "
            if value < best:
                best = value
        return best


# ------------------------------------------------------------------
# b. ALPHA-BETA
# ------------------------------------------------------------------
alphabeta_calls = 0


def alphabeta(board, x_turn, alpha, beta):
    """Same as minimax, but stops looking at a branch when alpha >= beta."""
    global alphabeta_calls
    alphabeta_calls = alphabeta_calls + 1

    result = score_if_finished(board)
    if result is not None:
        return result

    if x_turn:                        # MAX node: updates alpha
        best = -INFINITY
        for cell in empty_cells(board):
            board[cell] = "X"
            value = alphabeta(board, False, alpha, beta)
            board[cell] = " "
            if value > best:
                best = value
            if best > alpha:
                alpha = best
            if alpha >= beta:         # CUT: MIN will never let us come here
                break
        return best
    else:                             # MIN node: updates beta
        best = INFINITY
        for cell in empty_cells(board):
            board[cell] = "O"
            value = alphabeta(board, True, alpha, beta)
            board[cell] = " "
            if value < best:
                best = value
            if best < beta:
                beta = best
            if alpha >= beta:         # CUT: MAX already has something better
                break
        return best


def show_board(board):
    for row in range(3):
        line = ""
        for col in range(3):
            cell = board[row * 3 + col]
            if cell not in ("X", "O"):
                cell = str(row * 3 + col)     # show the index of empty cells
            line = line + " " + cell
        print("  " + line)


print("=" * 55)
print("PART 3 - WIN-A-COUPON GAME AI  (X = AI, O = customer)")
print("=" * 55)
print("Start board (numbers = empty cells), X to move:")
show_board(BOARD)

moves = empty_cells(BOARD)
print("\nPossible moves for X:", moves)

# ---- a. minimax value of every move ----
board = list(BOARD)                    # work on a copy
minimax_calls = 0
minimax_values = {}
best_move = -1
best_value = -INFINITY
print("\na. MINIMAX")
for cell in moves:                     # try the empty cells in order 0 -> 8
    board[cell] = "X"
    value = minimax(board, False)      # after X moves it is O's turn
    board[cell] = " "
    minimax_values[cell] = value
    print("   X plays cell", cell, "-> minimax value =", value)
    if value > best_value:             # '>' keeps the FIRST best move
        best_value = value
        best_move = cell
print("   Best move for X: cell", best_move, "(value", best_value, ")")
print("   Nodes visited (function calls):", minimax_calls)

# ---- b. alpha-beta ----
board = list(BOARD)
alphabeta_calls = 0
ab_best_move = -1
ab_best_value = -INFINITY
alpha = -INFINITY
beta = INFINITY
print("\nb. ALPHA-BETA")
for cell in moves:
    board[cell] = "X"
    value = alphabeta(board, False, alpha, beta)
    board[cell] = " "
    print("   X plays cell", cell, "-> returned value =", value)
    if value > ab_best_value:
        ab_best_value = value
        ab_best_move = cell
    if ab_best_value > alpha:          # the root is a MAX node: update alpha
        alpha = ab_best_value
print("   Best move for X: cell", ab_best_move, "(value", ab_best_value, ")")
print("   Nodes visited (function calls):", alphabeta_calls)
print("   (a move that is not better than the best one so far may show only")
print("    a bound, because the rest of its branch was pruned.)")

# ---- comparison ----
print("\nCOMPARISON")
print("   Same best move :", best_move == ab_best_move)
print("   Same best value:", best_value == ab_best_value)
print("   Minimax visited    :", minimax_calls, "nodes")
print("   Alpha-beta visited :", alphabeta_calls, "nodes")
print("   Nodes saved        :", minimax_calls - alphabeta_calls)
