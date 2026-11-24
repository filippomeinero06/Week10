import networkx as nx
from UI.automobile import Automobile

import matplotlib.pyplot as plt

# Creo il mio oggetto grafo
g = nx.Graph()  # Simple graph, un solo arco tra i nodi
# g = nx.DiGraph()    # Grafo orientato


g.add_node(1) # Inseriamo un nodo "1"
g.add_node(2)
g.add_edge(1, 2)    # Edge tra 1 e 2

# Si possono anche aggiungere prima gli archi, lui crea in automatico i nodi
g.add_edge(1, 3, peso = 5)

# Si possono aggiungere come nodi anche altri tipi di dati
g.add_node("pippo")

# Posso usare come nodi qualsiasi oggetto ...
# Purché sia hashable (quindi si implementa __hash__)
# auto = Automobile("FJ123CG", "Audi A3", "Nero")
# g.add_node(auto)

print(g)

# Disegno il grafo
'''
nx.draw(g,
        with_labels=True,
        connectionstyle="arc3,rad=.2",)
plt.show()
'''

print(g[1]) # Dizionario dei nodi connessi a 1

print(g[1][3])  # Un arco (arco che va da 1 a 3)

print(g[1][3]["peso"])  # Peso dell'arco tra 1 e 3



g.add_edge(2, 1)    # Se stampiamo gli archi rimane [(1, 2), (1, 3)]
# nx.Graph() crea un grafo semplice (non orientato)

nodi = g.nodes()    # Nodi
print(nodi)

archi = g.edges()   # Archi
print(archi)

# Controlliamo se un nodo è presente
if 7 in g.nodes():
    print("Nodo presente")
else:
    print("Nodo assente")

# Stampiamo tutti i nodi
for n in g.nodes():
    print(n)

# Calcola la densità del grafo (num archi / num archi max che si possono avere su un grafo di quel tipo)
densita = nx.density(g)
print(f"Densità: {densita}")


# Creo un multigrafo
mg = nx.MultiGraph() # Oppure MultiDiGraph (multigrafo orientato)
mg.add_node(1)
mg.add_node(2)
mg.add_edge(1, 2, peso = 5)
mg.add_edge(1, 3, peso = 7)

# Cicla solo sugli archi che esistono davvero nel grafo
for u, v, attrs in g.edges(data=True):
    print(f"Arco ({u}, {v}) -> {attrs}")
    print(f"Peso: {attrs.get('peso')}")
