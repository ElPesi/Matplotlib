import matplotlib.pyplot as plt

tamanios = [5, 10, 50, 100, 200, 300, 400, 500]

# Ejemplo de tiempos INVENTADOS
tiempos_python = [0.001, 0.005, 0.2, 1.5, 10, 35, 80, 150]
tiempos_numpy = [0.0005, 0.001, 0.01, 0.05, 0.2, 0.5, 1, 2]

plt.plot(tamanios, tiempos_python, label="Python puro")
plt.plot(tamanios, tiempos_numpy, label="NumPy")
plt.xlabel("Tamaño de la matriz")
plt.ylabel("Tiempo de ejecución")
plt.title("Comparación de rendimiento")
plt.legend()
plt.show()

