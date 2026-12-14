import numpy as np
import matplotlib.pyplot as plt

# Sequências de entrada
x = np.array([1, 2, 1])
h = np.array([1, 1])

# Convolução discreta
y = np.convolve(x, h)

# Índices
n_x = np.arange(len(x))
n_h = np.arange(len(h))
n_y = np.arange(len(y))

print("Sinal x[n]:", x)
print("Resposta ao impulso h[n]:", h)
print("Resultado y[n]:", y)

fig, axs = plt.subplots(3, 1, figsize=(9, 9))

axs[0].stem(n_x, x)
axs[0].set_title("Sinal de entrada x[n]")
axs[0].grid(True)

axs[1].stem(n_h, h)
axs[1].set_title("Resposta ao impulso h[n]")
axs[1].grid(True)

axs[2].stem(n_y, y)
axs[2].set_title("Resultado da convolução y[n]")
axs[2].grid(True)

for ax in axs:
    ax.set_xlabel("n")
    ax.set_ylabel("Amplitude")

plt.tight_layout()
plt.savefig("08_convolucao.png")
plt.show()
