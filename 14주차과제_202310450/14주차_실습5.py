#실습5
import numpy as np
import matplotlib.pyplot as plt

A= np.array([[0,-1],[1,0]])
u= np.array([4,1])
v= np.array([2,3])

print("T(u) =", A@u)
print("T(v) =", A@v)
print("T(u+v) =", A@(u+v))
print("덧셈 관계 일치:",
      np.allclose(A@(u+v), A@u + A@v))

#평행사변형: 원점 -> u -> u+v -> v
P=np.column_stack(([0,0],u,u+v,v))
Q= A@P

plt.figure(figsize=(8, 6))
plt.fill(P[0], P[1], color="tab:blue", alpha=0.3, label="Original")
plt.fill(Q[0], Q[1], color="tab:orange", alpha=0.3, label="Rotated 90 degrees")
plt.scatter(P[0], P[1], color="tab:blue")
plt.scatter(Q[0], Q[1], color="tab:orange")
plt.axhline(0, color="black", linewidth=0.8)
plt.axvline(0, color="black", linewidth=0.8)
plt.axis("equal")
plt.grid(alpha=0.3)
plt.legend()
plt.show()