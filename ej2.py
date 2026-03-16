import matplotlib.pyplot as plt
import numpy as np

x = np.array([1, 2, 3, 4])
y = np.array([10, 20, 25, 50])

plt.plot(x, y)

plt.title("Mi primer gráfico")  
plt.xlabel("abscisas")         
plt.ylabel("ordenadas")         

plt.show()