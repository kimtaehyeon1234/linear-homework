#실습4
import numpy as np
import matplotlib.pyplot as plt

phi = np.deg2rad(50)
c, s = np.cos(phi), np.sin(phi)
A = np.array([[c, -s], [s, c]])

# 주어진 다섯 점을 회전
x = np.array([-2, -1, 0, 0.5, 3])
y = np.array([x, x**2])
W = A @ y
print("회전된 다섯 점:\n", np.round(W.T, 4))

# 부드러운 곡선으로 그리기
t = np.linspace(-2, 3, 300)
curve = np.array([t, t**2])
rotated = A @ curve

plt.figure(figsize=(7, 7))
plt.plot(curve[0], curve[1], color="tab:blue", label="Original")
plt.plot(rotated[0], rotated[1], color="tab:orange", label="Rotated 50 degrees")
plt.scatter(y[0], y[1], color="tab:blue")
plt.scatter(W[0], W[1], color="tab:orange")
plt.axhline(0, color="black", linewidth=0.8)
plt.axvline(0, color="black", linewidth=0.8)
plt.axis("equal")
plt.grid(alpha=0.3)
plt.legend()
plt.show()