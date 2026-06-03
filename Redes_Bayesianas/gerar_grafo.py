import networkx as nx
import matplotlib.pyplot as plt


def criar_rede_bayesiana():
    grafo = nx.DiGraph()

    grafo.add_edges_from([
        ("ValorAlto", "Fraude"),
        ("LocalIncomum", "Fraude"),
        ("HorarioEstranho", "Fraude"),
        ("DispositivoDesconhecido", "Fraude"),
        ("MuitasTentativas", "Fraude"),
        ("Fraude", "Bloqueio")
    ])

    return grafo


def desenhar_rede(grafo):
    plt.figure(figsize=(12, 7))

    posicoes = {
        "ValorAlto": (-2, 2),
        "LocalIncomum": (-2, 1),
        "HorarioEstranho": (-2, 0),
        "DispositivoDesconhecido": (-2, -1),
        "MuitasTentativas": (-2, -2),
        "Fraude": (1, 0),
        "Bloqueio": (4, 0)
    }

    cores_nos = [
        "#87CEEB",
        "#87CEEB",
        "#87CEEB",
        "#87CEEB",
        "#87CEEB",
        "#FFA07A",
        "#90EE90"
    ]

    nx.draw_networkx_nodes(
        grafo,
        posicoes,
        node_size=4500,
        node_color=cores_nos
    )

    nx.draw_networkx_edges(
        grafo,
        posicoes,
        arrows=True,
        arrowsize=25,
        width=2
    )

    nx.draw_networkx_labels(
        grafo,
        posicoes,
        font_size=10,
        font_weight="bold"
    )

    plt.title(
        "Rede Bayesiana para detecção de fraudes bancárias",
        fontsize=14,
        fontweight="bold"
    )

    plt.figtext(
        0.5,
        0.02,
        "Os fatores de risco influenciam a variável Fraude, que por sua vez influencia a decisão de Bloqueio.",
        ha="center",
        fontsize=9
    )

    plt.axis("off")
    plt.tight_layout()

    plt.savefig(
        "Redes_Bayesianas/imagens/rede_bayesiana_fraude.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()


if __name__ == "__main__":
    rede = criar_rede_bayesiana()
    desenhar_rede(rede)
