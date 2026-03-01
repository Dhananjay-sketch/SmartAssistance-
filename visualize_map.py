import json
import networkx as nx
import matplotlib.pyplot as plt

with open("campus.json") as f:
    campus = json.load(f)

G = nx.Graph()

for node, edges in campus["paths"].items():
    for e in edges:
        dist = campus["distances"].get(f"{node}-{e}", 1)
        G.add_edge(node, e, weight=dist)

pos = nx.spring_layout(G, seed=42)
nx.draw_networkx_nodes(G, pos, node_size=800, node_color="skyblue")
nx.draw_networkx_labels(G, pos, font_size=8, font_weight="bold")
nx.draw_networkx_edges(G, pos)
nx.draw_networkx_edge_labels(G, pos, edge_labels={(u, v): d["weight"] for u, v, d in G.edges(data=True)})

plt.title("EPCET Smart Campus Map - AI Navigator")
plt.axis("off")
plt.show()

