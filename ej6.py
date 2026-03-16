import matplotlib.pyplot as plt
import numpy as np

datos = np.random.randint(0, 100, 1000)

plt.hist(datos, bins=50)
plt.show()