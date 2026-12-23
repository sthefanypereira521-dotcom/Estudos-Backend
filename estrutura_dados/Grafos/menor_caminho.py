from collections import deque


def encontrar_menor_caminho(grafo, inicio, destino):
    # A fila guarda caminhos que ainda precisamos explorar.
    fila = deque([[inicio]])
    visitados = {inicio}

    while fila:
        caminho = fila.popleft()
        lugar_atual = caminho[-1]

        if lugar_atual == destino:
            return caminho

        for vizinho in grafo.get(lugar_atual, []):
            if vizinho not in visitados:
                visitados.add(vizinho)
                novo_caminho = caminho + [vizinho]
                fila.append(novo_caminho)

    return None


# Cada cidade lista as cidades que podem ser alcançadas diretamente.
# Como todos os caminhos contam igual, a busca em largura encontra o menor.
grafo = {
    "casa": ["praca", "mercado"],
    "praca": ["escola"],
    "mercado": ["parque"],
    "escola": ["parque"],
    "parque": [],
}

caminho = encontrar_menor_caminho(grafo, "casa", "parque")
print(caminho)

# Frase de memorizacao: BFS explora por camadas; primeiro caminho encontrado e o menor.
