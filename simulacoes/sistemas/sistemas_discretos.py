import numpy as np
import matplotlib.pyplot as plt

n = np.arange(-10, 11)

# Sinal de entrada
x = np.where(n >= 0, 1, 0)

# Sistema 1: y[n] = 2x[n]
y1 = 2 * x

# Sistema 2: y[n] = x[n] + x[n-1]
x_atrasado = np.zeros(len(x))
x_atrasado[1:] = x[:-1]
y2 = x + x_atrasado

# Sistema 3: y[n] = x[n+1]
x_avancado = np.zeros(len(x))
x_avancado[:-1] = x[1:]
y3 = x_avancado

fig, axs = plt.subplots(3, 1, figsize=(10, 9))

resultados = [
    (y1, "Sistema sem memória: y[n] = 2x[n]"),
    (y2, "Sistema com memória: y[n] = x[n] + x[n-1]"),
    (y3, "Sistema não causal: y[n] = x[n+1]")
]

for ax, (y, titulo) in zip(axs, resultados):
    ax.stem(n, y)
    ax.set_title(titulo)
    ax.set_xlabel("n")
    ax.set_ylabel("Amplitude")
    ax.grid(True)

plt.tight_layout()
plt.savefig("07_sistemas_discretos.png")
plt.show()
