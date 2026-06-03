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

plt.figure(figsize=(8, 6))

pos = nx.circular_layout(g)

nx.draw(
    g,
    pos,
    with_labels=True,
    node_size=4000
)

labels = nx.get_edge_attributes(g, "weight")

nx.draw_networkx_edge_labels(
    g,
    pos,
    edge_labels=labels
)

plt.title("Transições Do Modelo HMM")
plt.savefig("hmm_grafo.png")
plt.show()
