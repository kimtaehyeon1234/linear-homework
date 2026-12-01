#실습2
import numpy as np
import matplotlib.pyplot as plt

# 각 점의 꼭짓점: (-1,4), (3,1), (2,6)
V = np.array([[-1, 3, 2], [4, 1, 6]])
A = np.array([[1, 0], [0, -1]])  # x축 반사행렬
W = A @ V

print("반사된 꼭짓점:\n", W.T)

plt.figure(figsize=(6, 7))
plt.fill(V[0], V[1], color="tab:blue", alpha=0.3, label="Original")
plt.fill(W[0], W[1], color="tab:orange", alpha=0.3, label="Reflected")
plt.scatter(V[0], V[1], color="tab:blue")
plt.scatter(W[0], W[1], color="tab:orange")
plt.axhline(0, color="black")
plt.axvline(0, color="black")
plt.axis("equal")
plt.grid(alpha=0.3)
plt.legend()
plt.title("Reflection across the x-axis")
plt.show()