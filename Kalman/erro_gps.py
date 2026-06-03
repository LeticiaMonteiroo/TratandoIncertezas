import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

tempo = np.arange(0, 50)
posicao_real = tempo * 2

gps = posicao_real + np.random.normal(0, 8, len(tempo))

erro = np.abs(posicao_real - gps)

plt.figure(figsize=(12, 6))

plt.plot(
    tempo,
    erro,
    linewidth=2,
    marker="o",
    label="Erro absoluto"
)

plt.axhline(
    erro.mean(),
    linestyle="--",
    linewidth=2,
    label=f"Erro médio = {erro.mean():.2f}"
)

plt.title("Erro das leituras do GPS")
plt.xlabel("Tempo")
plt.ylabel("Erro absoluto")
plt.grid(True, alpha=0.3)
plt.legend()

plt.savefig(
    "Kalman/imagens/erro_gps.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
