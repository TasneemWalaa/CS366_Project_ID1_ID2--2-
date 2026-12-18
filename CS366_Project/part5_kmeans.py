# Part 5 - Where Should We Open New Hubs?
# Lectures 09-10: K-Means and the Python library for K-Means
# K = 3, Euclidean distance.
import math
from data import *
import matplotlib.pyplot as plt

K = 3


def distance(p, q):
    """Euclidean distance between two points (x, y)."""
    return math.sqrt((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2)


def assign_clusters(points, centroids):
    """For every point, return the number (0, 1 or 2) of its nearest centroid."""
    labels = []
    for p in points:
        best_cluster = 0
        best_distance = distance(p, centroids[0])
        for i in range(1, len(centroids)):
            d = distance(p, centroids[i])
            if d < best_distance:          # '<' : a tie keeps the first centroid
                best_distance = d
                best_cluster = i
        labels.append(best_cluster)
    return labels


def new_centroids(points, labels, old_centroids):
    """Each new centroid = the mean (average) of the points of its cluster."""
    result = []
    for i in range(len(old_centroids)):
        sum_x = 0
        sum_y = 0
        count = 0
        for j in range(len(points)):
            if labels[j] == i:
                sum_x = sum_x + points[j][0]
                sum_y = sum_y + points[j][1]
                count = count + 1
        if count == 0:                     # empty cluster: keep the old centroid
            result.append(old_centroids[i])
        else:
            result.append((sum_x / count, sum_y / count))
    return result


def round_point(p):
    return (round(p[0], 2), round(p[1], 2))


def same_centroids(a, b):
    """True if the two lists of centroids are the same (no change)."""
    for i in range(len(a)):
        if distance(a[i], b[i]) > 0.000001:
            return False
    return True


def sse(points, labels, centroids):
    """Sum of squared distances from each point to its centroid (smaller = better)."""
    total = 0
    for j in range(len(points)):
        total = total + distance(points[j], centroids[labels[j]]) ** 2
    return total


def kmeans(points, start_centroids, show=True):
    """K-Means from scratch. Returns (final centroids, labels)."""
    centroids = list(start_centroids)
    iteration = 0
    while True:
        iteration = iteration + 1
        labels = assign_clusters(points, centroids)       # step 1: assign
        updated = new_centroids(points, labels, centroids)  # step 2: move
        if show:
            print("\n  Iteration", iteration)
            print("    centroids used :", [round_point(c) for c in centroids])
            for i in range(len(centroids)):
                members = []
                for j in range(len(points)):
                    if labels[j] == i:
                        members.append(points[j])
                print("    cluster", i + 1, ":", members)
            print("    new centroids  :", [round_point(c) for c in updated])
        if same_centroids(centroids, updated):             # nothing moved: stop
            if show:
                print("    Centroids did not change -> stop.")
            return updated, labels
        centroids = updated


def draw(ax, points, labels, centroids, title):
    colors = ["red", "green", "blue"]
    for j in range(len(points)):
        ax.scatter(points[j][0], points[j][1], color=colors[labels[j]], s=60)
    for i in range(len(centroids)):
        ax.scatter(centroids[i][0], centroids[i][1], color=colors[i], marker="*",
                   s=450, edgecolors="black", linewidths=1.5)
    ax.set_title(title)
    ax.set_xlabel("x (km)")
    ax.set_ylabel("y (km)")
    ax.grid(True)


print("=" * 55)
print("PART 5 - WHERE SHOULD WE OPEN NEW HUBS?  (K-Means, K = 3)")
print("=" * 55)

# ---------------- a. K-Means from scratch ----------------
print("\na. K-Means from scratch, start =", INITIAL_CENTROIDS)
final_centroids, final_labels = kmeans(CUSTOMERS, INITIAL_CENTROIDS)
print("\n  Final hubs (centroids):", [round_point(c) for c in final_centroids])
print("  SSE =", round(sse(CUSTOMERS, final_labels, final_centroids), 2))

# ---------------- b. Plot ----------------
fig, ax = plt.subplots(figsize=(6, 5))
draw(ax, CUSTOMERS, final_labels, final_centroids,
     "Customers by cluster (stars = new hubs)")
plt.savefig("part5_clusters.png", dpi=120)
print("\nb. Plot saved as part5_clusters.png")

# ---------------- c. Library check ----------------
print("\nc. Library check with sklearn.cluster.KMeans")
from sklearn.cluster import KMeans            # allowed ONLY in this part

model = KMeans(n_clusters=K, init=INITIAL_CENTROIDS, n_init=1)
model.fit(CUSTOMERS)
library_centroids = []
for c in model.cluster_centers_:
    library_centroids.append((float(c[0]), float(c[1])))
print("  sklearn hubs :", [round_point(c) for c in library_centroids])
print("  my hubs      :", [round_point(c) for c in final_centroids])
print("  Same hubs?   :", same_centroids(library_centroids, final_centroids))

# ---------------- d. Bad start ----------------
print("\nd. Bad start, start =", BAD_CENTROIDS)
bad_centroids, bad_labels = kmeans(CUSTOMERS, BAD_CENTROIDS)
print("\n  Final hubs (bad start):", [round_point(c) for c in bad_centroids])
good_sse = sse(CUSTOMERS, final_labels, final_centroids)
bad_sse = sse(CUSTOMERS, bad_labels, bad_centroids)
print("  SSE good start =", round(good_sse, 2), "| SSE bad start =", round(bad_sse, 2))
if bad_sse > good_sse + 0.000001:
    print("  -> The bad start gives a WORSE result (bigger SSE).")
else:
    print("  -> Both starts give the same result.")

fig, axes = plt.subplots(1, 2, figsize=(11, 5))
draw(axes[0], CUSTOMERS, final_labels, final_centroids,
     "Part (a): good start, SSE = " + str(round(good_sse, 1)))
draw(axes[1], CUSTOMERS, bad_labels, bad_centroids,
     "Part (d): bad start, SSE = " + str(round(bad_sse, 1)))
plt.tight_layout()
plt.savefig("part5_bad_start.png", dpi=120)
print("  Plot saved as part5_bad_start.png")
plt.show()
