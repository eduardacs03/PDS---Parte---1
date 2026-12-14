import numpy as np
import matplotlib.pyplot as plt

# Parâmetros do sinal
A = 1
f0 = 5
fs = 20

# Sinal contínuo (aproximado por muitos pontos)
t = np.linspace(0, 1, 1000)
x_continuo = A * np.cos(2 * np.pi * f0 * t)

# Sinal discreto
n = np.arange(0, 21)
x_discreto = A * np.cos(2 * np.pi * f0 * n / fs)

# Gráfico
plt.figure(figsize=(10, 5))
plt.plot(t, x_continuo, label="Sinal contínuo")
plt.stem(n / fs, x_discreto, linefmt="r-", markerfmt="ro",
         basefmt="k-", label="Sinal discreto")

plt.title("Sinal contínuo e sinal discreto")
plt.xlabel("Tempo (s)")
plt.ylabel("Amplitude")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("01_sinais_continuos_discretos.png")
plt.show()
