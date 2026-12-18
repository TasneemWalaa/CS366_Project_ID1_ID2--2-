# Part 2 - Delivery Route Planning
# Lectures 03-05: state space, blind search (BFS, DFS), heuristic search (Greedy, A*)
from data import *

START = "Smouha"
GOAL = "Abu Qir"

# ------------------------------------------------------------------
# a. STATE SPACE (this is also written in the report)
#   State           : the district where the driver is now (e.g. "Smouha")
#   Initial state   : "Smouha"  (the kitchen)
#   Goal state      : "Abu Qir" (the customer)
#   Actions         : drive along one road to a neighbouring district
#   Path cost       : sum of the road distances in km
#   Stopping cond.  : the goal district is expanded
# ------------------------------------------------------------------

# ---- build the map: graph[district] = {neighbour: km, ...} ----
# (ROADS works in both directions, so we add every road twice)
graph = {}
for a in ROADS:
    for b in ROADS[a]:
        km = ROADS[a][b]
        if a not in graph:
            graph[a] = {}
        if b not in graph:
            graph[b] = {}
        graph[a][b] = km
        graph[b][a] = km


def neighbours(city):
    """Neighbours of a city in ALPHABETICAL order."""
    names = list(graph[city].keys())
    names.sort()
    return names


# ------------------------------------------------------------------
# b. BLIND SEARCH
# ------------------------------------------------------------------
def bfs(start, goal):
    """Breadth-First Search: a queue (first in, first out)."""
    queue = [(start, [start], 0)]          # (city, path so far, km so far)
    expanded = []
    while len(queue) > 0:
        city, path, km = queue.pop(0)      # take from the FRONT
        if city in expanded:               # never expand a district twice
            continue
        expanded.append(city)
        if city == goal:                   # goal taken out of the queue: stop
            return path, km, expanded
        for nxt in neighbours(city):       # alphabetical order
            if nxt not in expanded:
                queue.append((nxt, path + [nxt], km + graph[city][nxt]))
    return None, 0, expanded


def dfs(start, goal):
    """Depth-First Search: a stack (last in, first out)."""
    stack = [(start, [start], 0)]
    expanded = []
    while len(stack) > 0:
        city, path, km = stack.pop()       # take from the TOP
        if city in expanded:
            continue
        expanded.append(city)
        if city == goal:
            return path, km, expanded
        # push in REVERSE alphabetical order, so that the alphabetically
        # first neighbour ends on the top of the stack and is visited first
        reverse_names = neighbours(city)
        reverse_names.reverse()
        for nxt in reverse_names:
            if nxt not in expanded:
                stack.append((nxt, path + [nxt], km + graph[city][nxt]))
    return None, 0, expanded


# ------------------------------------------------------------------
# c. HEURISTIC SEARCH
# ------------------------------------------------------------------
def pick_best(open_list):
    """Return the entry with the smallest value.
    Entry = (value, city, path, km). A tie is broken by the city name (A to Z)."""
    best = open_list[0]
    for entry in open_list:
        if entry[0] < best[0] or (entry[0] == best[0] and entry[1] < best[1]):
            best = entry
    return best


def greedy(start, goal):
    """Greedy Best-First: f(n) = h(n)."""
    open_list = [(H_ABU_QIR[start], start, [start], 0)]
    expanded = []
    while len(open_list) > 0:
        entry = pick_best(open_list)
        open_list.remove(entry)
        h, city, path, km = entry
        if city in expanded:
            continue
        expanded.append(city)
        if city == goal:
            return path, km, expanded
        for nxt in neighbours(city):
            if nxt not in expanded:
                new_km = km + graph[city][nxt]
                open_list.append((H_ABU_QIR[nxt], nxt, path + [nxt], new_km))
    return None, 0, expanded


def a_star(start, goal):
    """A*: f(n) = g(n) + h(n), g = km driven so far."""
    open_list = [(0 + H_ABU_QIR[start], start, [start], 0)]
    expanded = []
    while len(open_list) > 0:
        entry = pick_best(open_list)
        open_list.remove(entry)
        f, city, path, g = entry
        if city in expanded:
            continue
        expanded.append(city)
        if city == goal:
            return path, g, expanded
        for nxt in neighbours(city):
            if nxt not in expanded:
                new_g = g + graph[city][nxt]
                new_f = new_g + H_ABU_QIR[nxt]
                open_list.append((new_f, nxt, path + [nxt], new_g))
    return None, 0, expanded


# ------------------------------------------------------------------
# d. COMPARISON
# ------------------------------------------------------------------
print("=" * 60)
print("PART 2 - DELIVERY ROUTE PLANNING:", START, "->", GOAL)
print("=" * 60)

algorithms = [("BFS", bfs), ("DFS", dfs), ("Greedy Best-First", greedy), ("A*", a_star)]
results = []

for name, function in algorithms:
    path, km, expanded = function(START, GOAL)
    results.append((name, path, km, expanded))
    print("\n" + name)
    print("  Path     :", " -> ".join(path))
    print("  Distance :", km, "km")
    print("  Expanded :", ", ".join(expanded), "(" + str(len(expanded)), "nodes)")

# ---- summary table ----
print("\n" + "-" * 60)
print("SUMMARY TABLE")
print("-" * 60)
print("%-18s %-8s %-8s %s" % ("Algorithm", "km", "Nodes", "Path"))
shortest = results[0][2]
for r in results:
    if r[2] < shortest:
        shortest = r[2]
for name, path, km, expanded in results:
    mark = ""
    if km == shortest:
        mark = "  <- shortest"
    print("%-18s %-8s %-8s %s%s" % (name, km, len(expanded), " > ".join(path), mark))

# ---- is h(n) admissible? ----
# h is admissible if it never OVERestimates the real remaining distance.
# We find the real shortest distance from every city to Abu Qir by trying
# the roads again and again until nothing gets shorter.
real = {}
for city in graph:
    real[city] = 1000000
real[GOAL] = 0
changed = True
while changed:
    changed = False
    for city in graph:
        for nxt in graph[city]:
            if real[nxt] + graph[city][nxt] < real[city]:
                real[city] = real[nxt] + graph[city][nxt]
                changed = True

print("\nIs h(n) admissible?  (h must be <= real distance to Abu Qir)")
admissible = True
cities = list(graph.keys())
cities.sort()
for city in cities:
    ok = H_ABU_QIR[city] <= real[city]
    if not ok:
        admissible = False
    print("  %-11s h = %-5s real = %-5s %s" % (city, H_ABU_QIR[city], real[city], "OK" if ok else "TOO HIGH"))
print("  -> h(n) is admissible:", admissible)
