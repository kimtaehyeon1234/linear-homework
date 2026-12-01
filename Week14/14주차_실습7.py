#실습7
import numpy as np
import matplotlib.pyplot as plt

# 각 열이 문자 N의 꼭짓점
D = np.array([
    [0, 0.5, 0.5, 6, 6, 5.5, 5.5, 0],
    [0, 0, 6.42, 0, 8, 8, 1.58, 8]
])

A = np.array([[1, 0.25], [0, 1]])  # 층밀림
S = np.array([[0.75, 0], [0, 1]])  # 가로만 0.75배

AD = A @ D
SAD = S @ AD  # 층밀림 → 가로 축소

print("합성행렬:\n", S @ A)
print("변환된 좌표:\n", np.round(SAD, 4))

fig, axes = plt.subplots(1, 3, figsize=(12, 5))
titles = ["Original N", "Sheared N", "Sheared + x scaled to 75%"]

for ax, points, title in zip(axes, [D, AD, SAD], titles):
    ax.fill(points[0], points[1],
            color="lightpink", edgecolor="tab:blue")
    ax.axhline(0, color="black", linewidth=0.8)
    ax.axvline(0, color="black", linewidth=0.8)
    ax.set_xlim(-1, 9)
    ax.set_ylim(-1, 9)
    ax.set_aspect("equal")
    ax.grid(alpha=0.3)
    ax.set_title(title)

plt.tight_layout()
plt.show()