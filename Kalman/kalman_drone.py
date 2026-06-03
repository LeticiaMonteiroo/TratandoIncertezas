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

erro_gps_medio = np.mean(np.abs(posicao_real - gps))
erro_kalman_medio = np.mean(np.abs(posicao_real - np.array(estimativas)))

plt.figure(figsize=(12, 6))

plt.plot(tempo, posicao_real, linewidth=3, label="Trajetória real")
plt.scatter(tempo, gps, s=35, alpha=0.7, label="GPS com ruído")
plt.plot(tempo, estimativas, linewidth=3, label="Estimativa Kalman")

plt.title("Rastreamento de drone utilizando filtro de Kalman")
plt.xlabel("Tempo")
plt.ylabel("Posição")
plt.grid(True, alpha=0.3)
plt.legend()

plt.text(
    0.02,
    0.95,
    f"Erro médio GPS: {erro_gps_medio:.2f}\\nErro médio Kalman: {erro_kalman_medio:.2f}",
    transform=plt.gca().transAxes,
    verticalalignment="top"
)

plt.savefig(
    "Kalman/imagens/kalman_drone.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
