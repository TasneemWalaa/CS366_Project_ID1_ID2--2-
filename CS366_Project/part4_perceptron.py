# Part 4 - Late-Order Predictor
# Lectures 07-08: machine learning, neural networks and perceptron learning
from data import *
import matplotlib.pyplot as plt

# settings given in the project sheet
W0 = [0, 0, 0]          # starting weights [w0 (bias), w1 (distance), w2 (rush hour)]
ETA = 1                 # learning rate
MAX_ITER = 100          # at most 100 passes over the data


def step(x):
    """Binary step activation: f(x) = 1 if x > 0, else 0."""
    if x > 0:
        return 1
    return 0


def predict(weights, distance, rush):
    """Perceptron output Y = f(w0*1 + w1*x1 + w2*x2). The bias input x0 is 1."""
    total = weights[0] * 1 + weights[1] * distance + weights[2] * rush
    return step(total)


print("=" * 55)
print("PART 4 - LATE-ORDER PREDICTOR (single perceptron)")
print("=" * 55)

# ---------------- a. Training ----------------
weights = list(W0)
print("\na. Training   (eta =", ETA, ", start weights =", weights, ")")

for iteration in range(1, MAX_ITER + 1):
    errors = 0
    for point in TRAIN:                        # points in the given order
        distance = point[0][0]
        rush = point[0][1]
        d = point[1]                           # desired output (the label)
        x = [1, distance, rush]                # X = [x0 = 1, x1, x2]
        y = predict(weights, distance, rush)   # actual output Y(n)
        if y != d:                             # misclassified point
            errors = errors + 1
            # Wnew = Wold + eta * [d(n) - Y(n)] * X(n)
            for i in range(3):
                weights[i] = weights[i] + ETA * (d - y) * x[i]
    print("   Iteration", iteration, "-> weights =", weights, ", errors =", errors)
    if errors == 0:                            # a pass with no errors: stop
        print("   No errors in this iteration -> training finished.")
        break

print("\n   Final weights: w0 =", weights[0], ", w1 =", weights[1], ", w2 =", weights[2])
print("   Decision line:", str(weights[0]) + " + " + str(weights[1]) + "*x1 + " + str(weights[2]) + "*x2 = 0")

# check on the training data
wrong = 0
for point in TRAIN:
    if predict(weights, point[0][0], point[0][1]) != point[1]:
        wrong = wrong + 1
print("   Wrong answers on the training data:", wrong)

# ---------------- b. Prediction ----------------
print("\nb. Prediction for the new orders in TEST")
for order in TEST:
    distance = order[0]
    rush = order[1]
    y = predict(weights, distance, rush)
    if rush == 1:
        rush_text = "rush hour"
    else:
        rush_text = "no rush"
    if y == 1:
        answer = "late"
    else:
        answer = "on time"
    print("   distance =", distance, "km,", rush_text, "->", answer)

# ---------------- c. Plot ----------------
late_x = []
late_y = []
ontime_x = []
ontime_y = []
for point in TRAIN:
    if point[1] == 1:
        late_x.append(point[0][0])
        late_y.append(point[0][1])
    else:
        ontime_x.append(point[0][0])
        ontime_y.append(point[0][1])

plt.figure(figsize=(7, 4.5))
plt.scatter(ontime_x, ontime_y, color="green", s=80, label="on time (0)")
plt.scatter(late_x, late_y, color="red", s=80, label="late (1)")

# the line  w0 + w1*x1 + w2*x2 = 0  ->  x2 = -(w0 + w1*x1) / w2
if weights[2] != 0:
    line_x = [0, 11]
    line_y = []
    for x1 in line_x:
        line_y.append(-(weights[0] + weights[1] * x1) / weights[2])
    plt.plot(line_x, line_y, color="blue", label="decision line")
else:                                          # w2 = 0: vertical line x1 = -w0/w1
    plt.axvline(-weights[0] / weights[1], color="blue", label="decision line")

plt.xlim(0, 11)
plt.ylim(-0.5, 1.5)
plt.yticks([0, 1])
plt.xlabel("Distance (km)")
plt.ylabel("Rush hour (0 = no, 1 = yes)")
plt.title("Late-order perceptron: training points and decision line")
plt.legend()
plt.grid(True)
plt.savefig("part4_plot.png", dpi=120)
print("\nc. Plot saved as part4_plot.png")
plt.show()
