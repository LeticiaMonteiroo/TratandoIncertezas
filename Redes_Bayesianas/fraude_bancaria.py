from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination

modelo = DiscreteBayesianNetwork([
    ("ValorAlto", "Fraude"),
    ("LocalIncomum", "Fraude"),
    ("HorarioEstranho", "Fraude"),
    ("DispositivoDesconhecido", "Fraude"),
    ("MuitasTentativas", "Fraude"),
    ("Fraude", "Bloqueio")
])

cpd_valor = TabularCPD("ValorAlto", 2, [[0.70], [0.30]])
cpd_local = TabularCPD("LocalIncomum", 2, [[0.80], [0.20]])
cpd_horario = TabularCPD("HorarioEstranho", 2, [[0.75], [0.25]])
cpd_dispositivo = TabularCPD("DispositivoDesconhecido", 2, [[0.85], [0.15]])
cpd_tentativas = TabularCPD("MuitasTentativas", 2, [[0.90], [0.10]])

# Gera automaticamente as probabilidades de fraude para as 32 combinações possíveis
probabilidades_fraude = []

for i in range(32):
    fatores_risco = bin(i).count("1")
    probabilidade = min(0.01 + fatores_risco * 0.18, 0.95)
    probabilidades_fraude.append(probabilidade)

cpd_fraude = TabularCPD(
    variable="Fraude",
    variable_card=2,
    values=[
        [1 - p for p in probabilidades_fraude],
        probabilidades_fraude
    ],
    evidence=[
        "ValorAlto",
        "LocalIncomum",
        "HorarioEstranho",
        "DispositivoDesconhecido",
        "MuitasTentativas"
    ],
    evidence_card=[2, 2, 2, 2, 2]
)

cpd_bloqueio = TabularCPD(
    variable="Bloqueio",
    variable_card=2,
    values=[
        [0.95, 0.15],
        [0.05, 0.85]
    ],
    evidence=["Fraude"],
    evidence_card=[2]
)

modelo.add_cpds(
    cpd_valor,
    cpd_local,
    cpd_horario,
    cpd_dispositivo,
    cpd_tentativas,
    cpd_fraude,
    cpd_bloqueio
)

print(f"\nModelo válido: {modelo.check_model()}")

inferencia = VariableElimination(modelo)


def perguntar(texto):
    while True:
        resposta = input(texto).strip().lower()

        if resposta in ["s", "n"]:
            return 1 if resposta == "s" else 0

        print("Digite apenas s ou n.")


print("\nSistema antifraude bancário\n")

evidencias = {
    "ValorAlto": perguntar("Valor alto? (s/n): "),
    "LocalIncomum": perguntar("Local incomum? (s/n): "),
    "HorarioEstranho": perguntar("Horário estranho? (s/n): "),
    "DispositivoDesconhecido": perguntar("Dispositivo desconhecido? (s/n): "),
    "MuitasTentativas": perguntar("Muitas tentativas de acesso? (s/n): ")
}

resultado_fraude = inferencia.query(
    variables=["Fraude"],
    evidence=evidencias
)

resultado_bloqueio = inferencia.query(
    variables=["Bloqueio"],
    evidence=evidencias
)

prob_fraude = resultado_fraude.values[1] * 100
prob_bloqueio = resultado_bloqueio.values[1] * 100

print("\nResultado da análise")
print(f"Probabilidade de fraude: {prob_fraude:.2f}%")
print(f"Probabilidade de bloqueio: {prob_bloqueio:.2f}%")

if prob_fraude >= 70:
    classificacao = "Risco alto"
elif prob_fraude >= 40:
    classificacao = "Risco moderado"
else:
    classificacao = "Risco baixo"

print(f"Classificação: {classificacao}")
