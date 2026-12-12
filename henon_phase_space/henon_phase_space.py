
import matplotlib.pyplot as plt

x=0
y=0
a=1.4
b=0.3
N=50000

x_values = []
y_values = []

for i in range(N):

    x_new = 1 - a*x**2 + y
    y_new = b*x

    x = x_new
    y = y_new

    x_values.append(x)
    y_values.append(y)


plt.figure(figsize=(8, 6))
plt.scatter(x_values, y_values, s=0.2, color="black")
plt.xlabel("x",fontweight='bold')
plt.ylabel("y",fontweight='bold')
plt.title("Henon Map (a=1.4, b=0.3)")

plt.show()
