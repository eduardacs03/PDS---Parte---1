import numpy as np
import matplotlib.pyplot as plt

# Sinal de entrada
n = np.arange(0, 50)
x = np.sin(2 * np.pi * 0.08 * n) + 0.3 * np.random.randn(len(n))

# Função de média móvel causal
def media_movel(sinal, M):
    h = np.ones(M) / M
    return np.convolve(sinal, h, mode="full")[:len(sinal)]

# Diferentes tamanhos de janela
valores_M = [3, 5, 10]

plt.figure(figsize=(11, 7))
plt.plot(n, x, label="Sinal original", alpha=0.6)

for M in valores_M:
    y = media_movel(x, M)
    plt.plot(n, y, label=f"Média móvel M={M}")

plt.title("Filtro de média móvel")
plt.xlabel("Amostra n")
plt.ylabel("Amplitude")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("09_filtro_media_movel.png")
plt.show()

# Respostas ao impulso
fig, axs = plt.subplots(3, 1, figsize=(9, 8))

for ax, M in zip(axs, valores_M):
    h = np.ones(M) / M
    ax.stem(np.arange(M), h)
    ax.set_title(f"Resposta ao impulso: M={M}")
    ax.set_xlabel("n")
    ax.set_ylabel("h[n]")
    ax.grid(True)

plt.tight_layout()
plt.savefig("09_respostas_impulso_media_movel.png")
plt.show()
