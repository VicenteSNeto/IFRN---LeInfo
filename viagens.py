import networkx as nx

# 1. Criamos o mapa (Dicionário)
grafo = {
    'Centro': {'Brejo': 9.00, 'Embu': 3.00, 'Delta': 1.00},
    'Brejo':  {'Centro': 9.00, 'Areias': 4.00},
    'Delta':  {'Embu': 3.00, 'Centro': 1.00, 'Areias': 2.00},
    'Embu':   {'Delta': 3.00, 'Centro': 3.00},
    'Areias': {'Brejo': 4.00, 'Delta': 2.00}
}

# 2. Preparamos o grafo para a biblioteca NetworkX
G = nx.Graph()
for origem, conexoes in grafo.items():
    for destino, preco in conexoes.items():
        G.add_edge(origem, destino, weight=preco)

# 3. Calculamos o menor caminho (Questão 1)
custo = nx.shortest_path_length(G, source='Embu', target='Brejo', weight='weight')

print(f"Menor valor (NetworkX): R$ {custo:.2f}")