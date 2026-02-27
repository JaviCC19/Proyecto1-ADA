import subprocess
import time
import numpy as np
import matplotlib.pyplot as plt

# Entradas válidas en tu formato unario a0b
inputs = [
    "11",
    "111",
    "11111",
    "11111111",
    "1111111111111",
    "11111111111111111111"
]

sizes = []
times = []

for inp in inputs:
    start = time.perf_counter()

    subprocess.run(
        ["./bin/turing_machine_simulator",
         "docs/file_format/fibonacci.yaml",
         inp],
        stdout=subprocess.DEVNULL
    )

    end = time.perf_counter()

    execution_time = end - start

    sizes.append(len(inp))
    times.append(execution_time)

    print(f"Input size: {len(inp)}  Time: {execution_time:.6f} seconds")

# Convertir a numpy
sizes = np.array(sizes)
times = np.array(times)

# Ajuste polinomial grado 2
coefficients = np.polyfit(sizes, times, 2)
poly = np.poly1d(coefficients)

# Valores suaves para dibujar curva
x_smooth = np.linspace(min(sizes), max(sizes), 200)
y_smooth = poly(x_smooth)

# Graficar
plt.figure()
plt.scatter(sizes, times)
plt.plot(x_smooth, y_smooth)
plt.xlabel("Tamaño de entrada (N)")
plt.ylabel("Tiempo de ejecución (segundos)")
plt.title("Análisis empírico - Máquina de Turing Fibonacci")
plt.show()

print("\nRegresión cuadrática aproximada:")
print(f"T(N) ≈ {coefficients[0]:.6e}N² + {coefficients[1]:.6e}N + {coefficients[2]:.6e}")