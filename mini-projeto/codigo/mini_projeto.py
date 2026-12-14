import numpy as np
import matplotlib.pyplot as plt
import os
import csv

# Criar pastas para os resultados
os.makedirs("../dados", exist_ok=True)
os.makedirs("../figuras", exist_ok=True)

# Parâmetros
fs = 100
Ts = 1 / fs
duracao = 2

t = np.arange(0, duracao, Ts)

# Sinal original: duas componentes de frequência
x = (
    np.cos(2 * np.pi * 5 * t)
    + 0.3 * np.cos(2 * np.pi * 15 * t)
)

# Adição de ruído
np.random.seed(42)
ruido = 0.20 * np.random.randn(len(x))
x_ruidoso = x + ruido

# Quantização uniforme
def quantizar(sinal, bits, xmin=-1.5, xmax=1.5):
    niveis = 2 ** bits
    delta = (xmax - xmin) / niveis

    indices = np.floor((sinal - xmin) / delta)
    indices = np.clip(indices, 0, niveis - 1)

    return xmin + (indices + 0.5) * delta

xq_4 = quantizar(x_ruidoso, 4)
xq_8 = quantizar(x_ruidoso, 8)

# Filtro de média móvel
def media_movel(sinal, M):
    h = np.ones(M) / M
    return np.convolve(sinal, h, mode="full")[:len(sinal)]

x_filtrado = media_movel(x_ruidoso, 5)

# Erro quadrático médio
mse_antes = np.mean((x - x_ruidoso) ** 2)
mse_depois = np.mean((x - x_filtrado) ** 2)

print("Frequência de amostragem:", fs, "Hz")
print("Período de amostragem:", Ts, "s")
print("Erro médio quadrático antes da filtragem:", mse_antes)
print("Erro médio quadrático depois da filtragem:", mse_depois)

# Gráfico 1: sinal original
plt.figure(figsize=(10, 5))
plt.plot(t, x)
plt.title("Sinal original")
plt.xlabel("Tempo (s)")
plt.ylabel("Amplitude")
plt.grid(True)
plt.tight_layout()
plt.savefig("../figuras/01_sinal_original.png")
plt.show()

# Gráfico 2: sinal com ruído
plt.figure(figsize=(10, 5))
plt.plot(t, x, label="Original")
plt.plot(t, x_ruidoso, label="Com ruído", alpha=0.6)
plt.title("Sinal original e sinal com ruído")
plt.xlabel("Tempo (s)")
plt.ylabel("Amplitude")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("../figuras/02_sinal_ruidoso.png")
plt.show()

# Gráfico 3: quantização
plt.figure(figsize=(10, 5))
plt.plot(t, x_ruidoso, label="Com ruído", alpha=0.5)
plt.step(t, xq_4, where="mid", label="Quantização 4 bits")
plt.step(t, xq_8, where="mid", label="Quantização 8 bits")
plt.title("Comparação da quantização")
plt.xlabel("Tempo (s)")
plt.ylabel("Amplitude")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("../figuras/03_quantizacao.png")
plt.show()

# Gráfico 4: filtragem
plt.figure(figsize=(10, 5))
plt.plot(t, x, label="Original")
plt.plot(t, x_ruidoso, label="Com ruído", alpha=0.4)
plt.plot(t, x_filtrado, label="Filtrado (M=5)")
plt.title("Resultado da filtragem por média móvel")
plt.xlabel("Tempo (s)")
plt.ylabel("Amplitude")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("../figuras/04_sinal_filtrado.png")
plt.show()

# Gráfico 5: comparação dos erros
plt.figure(figsize=(7, 5))
plt.bar(
    ["Antes da filtragem", "Depois da filtragem"],
    [mse_antes, mse_depois]
)
plt.title("Comparação do erro quadrático médio")
plt.ylabel("Erro médio quadrático")
plt.grid(axis="y")
plt.tight_layout()
plt.savefig("../figuras/05_comparacao_erros.png")
plt.show()

# Salvar dados em CSV
with open("../dados/dados_mini_projeto.csv", "w", newline="") as arquivo:
    escritor = csv.writer(arquivo)

    escritor.writerow([
        "tempo",
        "sinal_original",
        "sinal_ruidoso",
        "quantizado_4_bits",
        "quantizado_8_bits",
        "sinal_filtrado"
    ])

    for valores in zip(t, x, x_ruidoso, xq_4, xq_8, x_filtrado):
        escritor.writerow(valores)

print("Mini projeto concluído!")
print("Dados salvos na pasta dados.")
print("Figuras salvas na pasta figuras.")
