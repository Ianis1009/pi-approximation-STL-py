
import csv
import math
import sys
import matplotlib.pyplot as plt
import os

N = int(sys.argv[1]) if len(sys.argv) > 1 else 10000

x_in, y_in = [], []
x_out, y_out = [], []

with open("puncte.csv", newline="") as f:
    reader = csv.DictReader(f)

    for row in reader:
        x = float(row["x"])
        y = float(row["y"])

        if int(row["in_circle"]) == 1:
            x_in.append(x)
            y_in.append(y)
        else:
            x_out.append(x)
            y_out.append(y)

plt.figure(figsize=(8, 8))

plt.scatter(x_in, y_in, color="green", s=8, label="In cerc")
plt.scatter(x_out, y_out, color="red", s=8, label="In afara")

t = [i * math.pi / 2 / 200 for i in range(201)]
x_arc = [math.cos(a) for a in t]
y_arc = [math.sin(a) for a in t]

plt.plot(x_arc, y_arc, color="black")

total = len(x_in) + len(x_out)
pi = 4 * len(x_in) / total

plt.title(f"N = {N}, Pi aproximat = {pi:.6f}")
plt.xlabel("x")
plt.ylabel("y")
plt.xlim(0, 1)
plt.ylim(0, 1)
plt.gca().set_aspect("equal")
plt.legend()
plt.grid(True, alpha=0.2)

os.makedirs("plots", exist_ok=True)
nume_fisier = f"plots/aproximare_pi_step_{N}.png"
plt.savefig(nume_fisier, dpi=200)
print(f"Grafic salvat: {nume_fisier}")

plt.show()
