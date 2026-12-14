import numpy as np
import matplotlib.pyplot as plt

A = 1
f0 = 5

# Representação do sinal original
t = np.linspace(0, 1, 1000)
x = A * np.cos(2 * np.pi * f0 * t)

frequencias_amostragem = [15, 25, 50]

fig, axs = plt.subplots(3, 1, figsize=(10, 9))

for ax, fs in zip(axs, frequencias_amostragem):
    Ts = 1 / fs
    n = np.arange(0, int(fs) + 1)
    tn = n * Ts
    xn = A * np.cos(2 * np.pi * f0 * tn)

    ax.plot(t, x, label="Sinal original")
    ax.stem(tn, xn, linefmt="r-", markerfmt="ro",
            basefmt="k-", label="Amostras")

    ax.set_title(f"Amostragem com fs = {fs} Hz")
    ax.set_xlabel("Tempo (s)")
    ax.set_ylabel("Amplitude")
    ax.grid(True)
    ax.legend()

plt.tight_layout()
plt.savefig("02_amostragem.png")
plt.show()
