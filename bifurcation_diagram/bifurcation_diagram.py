

import matplotlib.pyplot as plt

a = 1
b = 0.3

a_points = []
x_points = []

while a <= 1.5:

    x = 0
    y = 0

    for i in range(2500):

        x_new = 1 - (a*x**2) + y
        y_new = b*x

        x = x_new
        y = y_new

        if abs(x) > 1e6 or abs(y) > 1e6:
            break

        if i >= 2000:
            a_points.append(a)
            x_points.append(x)

    a = round(a + 0.001, 3)

plt.figure(figsize=(6, 6))
plt.scatter(a_points, x_points, s=0.1, color="black")
plt.xlabel("a", fontweight='bold')
plt.ylabel("x", fontweight='bold')
plt.title("Bifurcation Diagram")
plt.show()
