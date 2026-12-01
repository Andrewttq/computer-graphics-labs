from collections import deque

import matplotlib.pyplot as plt
import numpy as np
from scipy.spatial import Voronoi

W, H = 960, 540


def read_points(path):
    pts = []
    with open(path) as f:
        for line in f:
            if line.strip():
                x, y = map(int, line.split())
                pts.append((x, y))
    return pts


def find_regions(points):
    # зв'язані області: обхід в ширину по 8 сусідах
    left = set(points)
    regions = []
    while left:
        start = left.pop()
        queue = deque([start])
        region = [start]
        while queue:
            x, y = queue.popleft()
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    nb = (x + dx, y + dy)
                    if nb in left:
                        left.remove(nb)
                        queue.append(nb)
                        region.append(nb)
        regions.append(region)
    return regions


points = read_points("DS5.txt")
regions = find_regions(points)

# центр ваги = середнє по кожній координаті
centers = np.array([np.mean(r, axis=0) for r in regions])
print("Зв'язаних областей:", len(regions))
np.savetxt("DS5_centers.txt", centers, fmt="%.2f")

vor = Voronoi(centers)


def draw_base(ax):
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis("off")
    xs, ys = zip(*points)
    ax.scatter(xs, ys, s=1, c="black", alpha=0.1, marker="s", linewidths=0)


def draw_centers(ax):
    # круги діаметром 5 пкс (s - площа в pt^2, 5 px = 3.6 pt при dpi 100)
    ax.scatter(centers[:, 0], centers[:, 1], s=3.6 ** 2, c="red", zorder=3)


def draw_voronoi(ax):
    center = centers.mean(axis=0)
    far = 2000
    for (p1, p2), (v1, v2) in zip(vor.ridge_points, vor.ridge_vertices):
        if v1 >= 0 and v2 >= 0:
            a, b = vor.vertices[v1], vor.vertices[v2]
        else:
            # нескінченне ребро: продовжуємо від вершини в напрямку від центру
            v = v1 if v1 >= 0 else v2
            a = vor.vertices[v]
            t = centers[p2] - centers[p1]
            n = np.array([-t[1], t[0]]) / np.linalg.norm(t)
            mid = (centers[p1] + centers[p2]) / 2
            if np.dot(mid - center, n) < 0:
                n = -n
            b = a + n * far
        ax.plot([a[0], b[0]], [a[1], b[1]], color="blue", linewidth=1)


# 1) центри ваги
fig = plt.figure(figsize=(W / 100, H / 100), dpi=100)
ax = fig.add_axes([0, 0, 1, 1])
draw_base(ax)
draw_centers(ax)
fig.savefig("lab4_centers.png", dpi=100)

# 2) діаграма Вороного
fig = plt.figure(figsize=(W / 100, H / 100), dpi=100)
ax = fig.add_axes([0, 0, 1, 1])
draw_base(ax)
draw_voronoi(ax)
draw_centers(ax)
fig.savefig("lab4_voronoi.png", dpi=100)
print("Збережено lab4_centers.png, lab4_voronoi.png")
