import numpy as np
import matplotlib.pyplot as plt

# Sinal de entrada
t = np.linspace(0, 1, 1000)
x = np.sin(2 * np.pi * 5 * t)

bits_lista = [3, 4, 8]

fig, axs = plt.subplots(3, 1, figsize=(10, 9))

for ax, bits in zip(axs, bits_lista):

    # Número de níveis
    L = 2 ** bits

    # Faixa de quantização
    xmin = -1
    xmax = 1

    # Intervalo entre níveis
    delta = (xmax - xmin) / L

    # Quantização uniforme
    indices = np.floor((x - xmin) / delta)
    indices = np.clip(indices, 0, L - 1)

    xq = xmin + (indices + 0.5) * delta

    ax.plot(t, x, label="Sinal original")
    ax.step(t, xq, where="mid", label=f"Quantizado ({bits} bits)")

    ax.set_title(f"Quantização com {bits} bits")
    ax.set_xlabel("Tempo (s)")
    ax.set_ylabel("Amplitude")
    ax.grid(True)
    ax.legend()

plt.tight_layout()
plt.savefig("03_quantizacao.png")
plt.show()
