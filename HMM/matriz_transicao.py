import numpy as np
import matplotlib.pyplot as plt

# Matriz de transição utilizada no HMM
matriz = np.array([
    [0.75, 0.20, 0.05],
    [0.20, 0.60, 0.20],
    [0.10, 0.30, 0.60]
])

plt.figure(figsize=(6, 5))
plt.imshow(matriz)
plt.colorbar()

plt.xticks([0, 1, 2], ['Boa', 'Instável', 'Ruim'])
plt.yticks([0, 1, 2], ['Boa', 'Instável', 'Ruim'])

plt.title("Matriz De Transição")

# Exibe os valores dentro da matriz
for i in range(3):
    for j in range(3):
        plt.text(
            j,
            i,
            f"{matriz[i, j]:.2f}",
            ha='center'
        )

plt.tight_layout()
plt.savefig("matriz_transicao.png")
plt.show()
