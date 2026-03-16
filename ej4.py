import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-5, 5, 1000)

y1 = x
y2 = x**2
y3 = x**3

plt.plot(x, y1, label="y = x")
plt.plot(x, y2, label="y = x^2")
plt.plot(x, y3, label="y = x^3")

plt.legend()
plt.show()