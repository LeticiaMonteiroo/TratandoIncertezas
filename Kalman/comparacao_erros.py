import numpy as np
import matplotlib.pyplot as plt
from filterpy.kalman import KalmanFilter

np.random.seed(42)

tempo = np.arange(0, 50)
posicao_real = tempo * 2

gps = posicao_real + np.random.normal(0, 8, len(tempo))

kf = KalmanFilter(dim_x=2, dim_z=1)

kf.x = np.array([[0.0], [2.0]])
kf.F = np.array([[1.0, 1.0],
                 [0.0, 1.0]])
kf.H = np.array([[1.0, 0.0]])

kf.P *= 100
kf.R = 25
kf.Q = np.array([[0.1, 0.0],
                 [0.0, 0.1]])

estimativas = []

for medida in gps:
    kf.predict()
    kf.update(np.array([medida]))
    estimativas.append(kf.x[0, 0])

erro_gps = np.abs(posicao_real - gps)
erro_kalman = np.abs(posicao_real - np.array(estimativas))

plt.figure(figsize=(12, 6))

plt.plot(tempo, erro_gps, linewidth=2, label="Erro GPS")
plt.plot(tempo, erro_kalman, linewidth=3, label="Erro Kalman")

plt.title("Comparação entre os erros do GPS e do filtro de Kalman")
plt.xlabel("Tempo")
plt.ylabel("Erro absoluto")
plt.grid(True, alpha=0.3)
plt.legend()

reducao = ((erro_gps.mean() - erro_kalman.mean()) / erro_gps.mean()) * 100

plt.text(
    0.02,
    0.95,
    f"Redução média do erro: {reducao:.1f}%",
    transform=plt.gca().transAxes,
    verticalalignment="top"
)

plt.savefig(
    "Kalman/imagens/comparacao_erros.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
