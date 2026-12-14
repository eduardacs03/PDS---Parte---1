import numpy as np
import matplotlib.pyplot as plt

n = np.arange(-20, 21)

# Sinal exponencial
x = np.where(n >= 0, 0.8 ** n, 0)

# Energia do sinal
energia = np.sum(np.abs(x) ** 2)

# Potência média no intervalo observado
potencia = np.mean(np.abs(x) ** 2)

print("Energia do sinal:", energia)
print("Potência média no intervalo:", potencia)

plt.figure(figsize=(10, 5))
plt.stem(n, x)
plt.title("Energia e potência de um sinal discreto")
plt.xlabel("n")
plt.ylabel("Amplitude")
plt.grid(True)
plt.tight_layout()
plt.savefig("06_energia_potencia.png")
plt.show()
