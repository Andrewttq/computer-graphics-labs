import matplotlib.pyplot as plt

W, H = 960, 540


def read_points(path):
    xs, ys = [], []
    with open(path) as f:
        for line in f:
            if line.strip():
                x, y = map(int, line.split())
                xs.append(x)
                ys.append(y)
    return xs, ys


xs, ys = read_points("DS5.txt")
print("Кількість точок:", len(xs))

# полотно 960x540 пкс
fig = plt.figure(figsize=(W / 100, H / 100), dpi=100)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W)
ax.set_ylim(0, H)  # (0;0) внизу зліва, Y вгору
ax.axis("off")

ax.scatter(xs, ys, s=1, c="black", marker="s", linewidths=0)

fig.savefig("lab2_result.png", dpi=100)
print("Збережено lab2_result.png")
