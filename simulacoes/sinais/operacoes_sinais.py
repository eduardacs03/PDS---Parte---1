import numpy as np
import matplotlib.pyplot as plt

n = np.arange(-10, 11)

# Sinal original
x = np.where(n >= 0, 0.8 ** n, 0)

# Deslocamento para a direita
atraso = np.where(n >= 3, 0.8 ** (n - 3), 0)

# Deslocamento para a esquerda
avanço = np.where(n >= -3, 0.8 ** (n + 3), 0)

# Reversão temporal
reverso = np.where(n <= 0, 0.8 ** (-n), 0)

# Multiplicação por constante
amplificado = 2 * x

# Inversão de amplitude
invertido = -x

# Soma de dois sinais
soma = x + amplificado

sinais = [
    (x, "Sinal original"),
    (atraso, "Atraso de 3 amostras"),
    (avanço, "Avanço de 3 amostras"),
    (reverso, "Reversão temporal"),
    (amplificado, "Amplificação"),
    (invertido, "Inversão de amplitude"),
    (soma, "Soma de sinais")
]

fig, axs = plt.subplots(len(sinais), 1, figsize=(10, 17))

for ax, (sinal, titulo) in zip(axs, sinais):
    ax.stem(n, sinal)
    ax.set_title(titulo)
    ax.set_xlabel("n")
    ax.set_ylabel("Amplitude")
    ax.grid(True)

plt.tight_layout()
plt.savefig("05_operacoes_sinais.png")
plt.show()
