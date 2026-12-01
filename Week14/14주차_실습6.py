#실습6
import numpy as np
import matplotlib.pyplot as plt

P= np.array(([0,2,2,0],[0,0,2,2]))
A= np.array(([1,3],[0,1])) #층밀림 행렬
Q= A @ P

print("반사된 꼭짓점:\n", Q.T)

plt.figure(figsize=(10, 4))
plt.fill(P[0], P[1], color="tab:blue", alpha=0.3, label="Original square")
plt.fill(Q[0], Q[1], color="tab:orange", alpha=0.3, label="Shared")
plt.scatter(P[0], P[1], color="tab:blue")
plt.scatter(Q[0], Q[1], color="tab:orange")
plt.axhline(0, color="black",linewidth=0.8)
plt.axvline(0, color="black",linewidth=0.8)
plt.axis("equal")
plt.grid(alpha=0.3)
plt.legend()
plt.title("Horizontal shear: x'x+3y, y'=y")
plt.show()