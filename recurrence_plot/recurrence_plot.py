
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_excel(r"*********.xlsx")

df = df.dropna(subset=["Discharge"])
dis = df["Discharge"].to_numpy()
N = len(dis)

l = 0
target_RR = 5

low = 0
high = np.max(dis) - np.min(dis)

for i in range(40):
    mid = (low + high) / 2
    count = 0

    for j in range(0, N, 500):
        d = np.abs(dis[j:j+500, None] - dis[None, :])
        count += np.sum(d <= mid)

    RR = count / (N * N) * 100

    if RR < target_RR:
        low = mid
    else:
        high = mid

h = high

recurrence = np.zeros((N, N), dtype=np.uint8)

for j in range(0, N, 500):
    d = np.abs(dis[j:j+500, None] - dis[None, :])
    recurrence[j:j+500, :] = ((d > l) & (d <= h)).astype(np.uint8)


plt.figure(figsize=(7, 7))
plt.imshow(recurrence, cmap="binary", origin="lower", interpolation="nearest")

plt.xlabel("Day", fontweight="bold")
plt.ylabel("Day", fontweight="bold")
plt.title("Recurrence Plot - ###### River")

plt.colorbar(label="Recurrence (0 or 1)")
plt.tight_layout()
plt.show()

