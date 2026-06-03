import networkx as nx
import matplotlib.pyplot as plt

g = nx.DiGraph()

g.add_edge("Boa", "Boa", weight=0.75)
g.add_edge("Boa", "Instável", weight=0.20)

g.add_edge("Instável", "Boa", weight=0.20)
g.add_edge("Instável", "Instável", weight=0.60)
g.add_edge("Instável", "Ruim", weight=0.20)

g.add_edge("Ruim", "Instável", weight=0.30)
g.add_edge("Ruim", "Ruim", weight=0.60)

plt.figure(figsize=(10, 8))

pos = nx.spring_layout(g, seed=42)

cores = [
    "lightgreen",
    "gold",
    "lightcoral"
]

larguras = [
    dados["weight"] * 8
    for _, _, dados in g.edges(data=True)
]

nx.draw(
    g,
    pos,
    with_labels=True,
    node_size=5000,
    node_color=cores,
    font_size=12,
    font_weight="bold",
    width=larguras,
    arrowsize=25
)

labels = nx.get_edge_attributes(g, "weight")

nx.draw_networkx_edge_labels(
    g,
    pos,
    edge_labels=labels,
    font_size=10
)

plt.title(
    "Transições Entre Estados do Modelo HMM",
    fontsize=15
)

plt.savefig(
    "HMM/imagens/hmm_grafo.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()