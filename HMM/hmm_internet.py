import numpy as np
from hmmlearn import hmm

# Observações coletadas ao longo do tempo
# 0 = Rápida, 1 = Média, 2 = Lenta
observacoes = np.array([
    [0],
    [0],
    [1],
    [1],
    [2],
    [2],
    [1],
    [0]
])

modelo = hmm.CategoricalHMM(
    n_components=3,
    random_state=42
)

# Estados ocultos da rede
# 0 = Boa, 1 = Instável, 2 = Ruim
modelo.startprob_ = np.array([0.6, 0.3, 0.1])

modelo.transmat_ = np.array([
    [0.75, 0.20, 0.05],
    [0.20, 0.60, 0.20],
    [0.10, 0.30, 0.60]
])

modelo.emissionprob_ = np.array([
    [0.70, 0.25, 0.05],
    [0.25, 0.50, 0.25],
    [0.05, 0.25, 0.70]
])

estados = modelo.predict(observacoes)

nomes_estado = {
    0: "Boa",
    1: "Instável",
    2: "Ruim"
}

nomes_obs = {
    0: "Rápida",
    1: "Média",
    2: "Lenta"
}

print("\n=== Monitor De Internet ===\n")

with open("resultados.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("Tempo | Observação | Estado\n")
    arquivo.write("--------------------------------\n")

    for i, estado in enumerate(estados):
        obs = observacoes[i][0]

        linha = (
            f"{i+1:^5} | "
            f"{nomes_obs[obs]:^10} | "
            f"{nomes_estado[estado]}"
        )

        print(linha)
        arquivo.write(linha + "\n")

print("\nResultados salvos em resultados.txt")
