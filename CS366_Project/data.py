"""
CS366 – Course Project: "AlexEats" Smart Delivery System
Starter data file. Import it in your code:   from data import *
Do NOT change the data.
"""

# ---------------------------------------------------------------------------
# PART 1 – Python basics & lists: today's orders
# (order_id, customer_name, district, number_of_items, price_EGP)
# ---------------------------------------------------------------------------
ORDERS = [
    (101, "Ahmed", "Smouha", 3, 245),
    (102, "Mariam", "Sporting", 1, 90),
    (103, "Omar", "Sidi Bishr", 5, 410),
    (104, "Nour", "Smouha", 2, 160),
    (105, "Youssef", "Montaza", 4, 330),
    (106, "Mariam", "Sporting", 2, 175),
    (107, "Salma", "Abu Qir", 6, 520),
    (108, "Ahmed", "Smouha", 1, 75),
    (109, "Karim", "Mandara", 3, 260),
    (110, "Nour", "Smouha", 4, 300),
    (111, "Hana", "Roushdy", 2, 140),
    (112, "Omar", "Sidi Bishr", 2, 150),
]

# ---------------------------------------------------------------------------
# PART 2 – Search: the road map (undirected graph)
# Road distances in km. The kitchen is in SMOUHA, the customer is in ABU QIR.
# ---------------------------------------------------------------------------
ROADS = {
    "Smouha": {"Sporting": 2.5, "Sidi Gaber": 2.0, "Victoria": 6.5},
    "Sporting": {"Smouha": 2.5, "Cleopatra": 1.5, "Sidi Gaber": 2.0},
    "Sidi Gaber": {"Smouha": 2.0, "Sporting": 2.0, "Roushdy": 2.5},
    "Cleopatra": {"Sporting": 1.5, "Roushdy": 2.0},
    "Roushdy": {"Sidi Gaber": 2.5, "Cleopatra": 2.0, "Victoria": 3.5, "Sidi Bishr": 4.0},
    "Victoria": {"Smouha": 6.5, "Roushdy": 3.5, "Sidi Bishr": 2.5},
    "Sidi Bishr": {"Roushdy": 4.0, "Victoria": 2.5, "Mandara": 3.0, "Miami": 1.5},
    "Miami": {"Sidi Bishr": 1.5, "Mandara": 3.5},
    "Mandara": {"Sidi Bishr": 3.0, "Miami": 3.5, "Montaza": 2.5},
    "Montaza": {"Mandara": 2.5, "Abu Qir": 6.0},
    "Abu Qir": {"Montaza": 6.0},
}
START, GOAL = "Smouha", "Abu Qir"

# Heuristic h(n): straight-line ("as the crow flies") distance in km from n to Abu Qir
H_ABU_QIR = {
    "Smouha": 16.0, "Sporting": 16.5, "Sidi Gaber": 15.0, "Cleopatra": 15.5,
    "Roushdy": 13.5, "Victoria": 11.0, "Sidi Bishr": 10.0, "Miami": 10.5,
    "Mandara": 7.5, "Montaza": 5.5, "Abu Qir": 0.0,
}

# ---------------------------------------------------------------------------
# PART 3 – Games: "Win-a-Coupon" Tic-Tac-Toe inside the app
# The app's AI plays 'X' (MAX), the customer plays 'O' (MIN). It is X's turn.
# Cells are numbered 0..8 (left to right, top to bottom). ' ' = empty.
# Scores: X wins = +1, O wins = -1, draw = 0
# ---------------------------------------------------------------------------
BOARD = [' ', ' ', ' ', 'O', 'X', ' ', 'O', ' ', 'X']
AI, HUMAN = 'X', 'O'

# ---------------------------------------------------------------------------
# PART 4 – Perceptron: will the order arrive LATE?
# features: (distance_km, rush_hour)   rush_hour: 1 = yes, 0 = no
# label: 1 = late, 0 = on time
# ---------------------------------------------------------------------------
TRAIN = [
    ((2, 0), 0), ((8, 1), 1), ((3, 1), 0), ((9, 0), 1), ((5, 0), 0), ((6, 1), 1),
    ((1, 1), 0), ((7, 0), 1), ((4, 0), 0), ((5, 1), 1), ((2, 1), 0), ((10, 0), 1),
]
TEST = [(3, 0), (7, 1), (6, 0), (4, 1)]
W0 = [0.0, 0.0, 0.0]   # [w0 (bias), w1 (distance), w2 (rush_hour)]
ETA = 1                # learning rate (1 keeps every number an integer)
MAX_ITER = 100

# ---------------------------------------------------------------------------
# PART 5 – K-Means: where should we open 3 new delivery hubs?
# Customer locations on the city grid (x, y) in km
# ---------------------------------------------------------------------------
CUSTOMERS = [
    (1, 2), (2, 1), (2, 3), (3, 2),
    (8, 8), (9, 7), (7, 9), (8, 10),
    (12, 2), (13, 3), (11, 1), (12, 4),
]
K = 3
INITIAL_CENTROIDS = [(1, 2), (9, 7), (8, 10)]
# Used in task 5(d): a 'bad' starting point
BAD_CENTROIDS = [(1, 2), (2, 1), (8, 8)]
