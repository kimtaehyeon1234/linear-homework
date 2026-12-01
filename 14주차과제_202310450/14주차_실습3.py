#실습3
import numpy as np
import matplotlib.pyplot as plt

# 삼각형의 꼭짓점을 열로 배치
V = np.array([[-1, 3, 2], [4, 1, 6]])
A = np.array([[0, -1], [-1, 0]]) 
W = A @ V

print("반사된 꼭짓점:\n", W.T)

plt.figure(figsize=(7, 7))
plt.fill(V[0], V[1], color="tab:blue", alpha=0.3, label="Original")
plt.fill(W[0], W[1], color="tab:orange", alpha=0.3, label="Reflected")
plt.scatter(V[0], V[1], color="tab:blue")
plt.scatter(W[0], W[1], color="tab:orange")
plt.plot([-7,7],[7,-7],"r--", label="y= -x")
plt.axhline(0, color="black")
plt.axvline(0, color="black")
plt.axis("equal")
plt.grid(alpha=0.3)
plt.legend()
plt.title("Reflection across the x-axis")
plt.show()