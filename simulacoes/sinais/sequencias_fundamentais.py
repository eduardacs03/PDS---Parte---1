import numpy as np
import matplotlib.pyplot as plt

n = np.arange(-10, 11)

# Impulso unitário
impulso = np.zeros(len(n))
impulso[n == 0] = 1

# Degrau unitário
degrau = np.where(n >= 0, 1, 0)

# Exponencial discreta
exponencial = np.where(n >= 0, 0.8 ** n, 0)

# Senoide discreta
senoide = np.sin(0.2 * np.pi * n)

# Exponencial complexa: parte real
complexa = np.real(np.exp(1j * 0.2 * np.pi * n))

sinais = [
    (impulso, "Impulso unitário"),
    (degrau, "Degrau unitário"),
    (exponencial, "Exponencial discreta"),
    (senoide, "Senoide discreta"),
    (complexa, "Parte real da exponencial complexa")
]

fig, axs = plt.subplots(5, 1, figsize=(10, 13))

for ax, (sinal, titulo) in zip(axs, sinais):
    ax.stem(n, sinal)
    ax.set_title(titulo)
    ax.set_xlabel("n")
    ax.set_ylabel("Amplitude")
    ax.grid(True)

plt.tight_layout()
plt.savefig("04_sequencias_fundamentais.png")
plt.show()
