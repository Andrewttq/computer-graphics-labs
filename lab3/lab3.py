import matplotlib.pyplot as plt

W, H = 960, 540


def read_points(path):
    pts = []
    with open(path) as f:
        for line in f:
            if line.strip():
                x, y = map(int, line.split())
                pts.append((x, y))
    return pts


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def convex_hull(points):
    # алгоритм Ендрю (монотонний ланцюг), O(n log n)
    pts = sorted(set(points))
    if len(pts) < 3:
        return pts
    lower = []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


points = read_points("DS5.txt")
hull = convex_hull(points)
print("Точок:", len(points), " вершин оболонки:", len(hull))

# оболонку зберігаємо окремим датасетом
with open("DS5_hull.txt", "w") as f:
    for x, y in hull:
        f.write(f"{x} {y}\n")

fig = plt.figure(figsize=(W / 100, H / 100), dpi=100)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W)
ax.set_ylim(0, H)
ax.axis("off")

xs, ys = zip(*points)
ax.scatter(xs, ys, s=1, c="black", marker="s", linewidths=0)

hx = [p[0] for p in hull] + [hull[0][0]]
hy = [p[1] for p in hull] + [hull[0][1]]
ax.plot(hx, hy, color="blue", linewidth=1.5)

fig.savefig("lab3_result.png", dpi=100)
print("Збережено lab3_result.png, DS5_hull.txt")
