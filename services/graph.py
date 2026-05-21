from typing import Sequence, Dict, Any, Callable


import networkx as nx


from schemas.lowest_cost_wrapper import LowestCostWrapper
from schemas.graph_wrapper import GraphWrapper


def build_position_graph(field: Sequence[Sequence[int]], elems_repr: Dict[str, Any]) -> GraphWrapper:

    """Constroí o grafo com as possíveis posições (nós) e movimentos (arestas) do jogador, a partir da representação do campo

    Parameters
    ----------
    field: List[List[int]]
        Representação do campo como uma matriz
    
    elems_repr: Dict[str, Any]
        Representações dos elementos do problema na matriz. Precisa conter as chaves 'player', 'defender', 'goal' e 'empty'.

    Returns
    -------
    GraphWrapper
        Encapsulador com um grafo direcionado cujos nós correspondem às possíveis posições do jogador no campo, e as arestas os possíveis movimentos desse jogador com base na posição no campo

    """

    required_keys = [
        "player",
        "defender",
        "goal",
        "empty"
    ]

    for key in required_keys:

        if key not in elems_repr.keys():

            raise KeyError(f"A chave {key} não foi informada!")

    rows = len(field)
    cols = len(field[0])

    MOVES = (
        (0, -1, 1),     # Esquerda
        (0, 1, 1),      # Direita
        (-1, 0, 1),     # Cima
        (-1, -1, 3),    # Diagonal superior esquerda
        (-1, 1, 3),     # Diagonal superior direita
    )

    start = None # Nó de inicio do grafo
    goal = None  # Nó alvo do grafo

    graph = nx.DiGraph()

    for i in range(rows):
        for j in range(cols):

            current = (i, j)

            # Adiciona os nós (estados) do grafo
            if field[i][j] == elems_repr["defender"]:

                continue

            if field[i][j] == elems_repr["player"]:

                start = current
            
            if field[i][j] == elems_repr["goal"]:

                goal = current
            
            graph.add_node(current)

            # Adiciona as arestas (ações) do grafo
            for di, dj, cost in MOVES:
                
                ni = i + di # Posição de y do nó vizinho
                nj = j + dj # Posição de x do nó vizinho

                # Verifica se a coordenada do vizinho na viola o limite
                if (ni >= 0 and ni < rows) and (nj >= 0 and nj < cols):

                    if field[ni][nj] != elems_repr["defender"]:

                        neighbor = (ni, nj)

                        graph.add_edge(
                            current,
                            neighbor,
                            weight=cost
                        )

    gw = GraphWrapper(
        graph,
        start,
        goal,
    )

    return gw

def estimate_lowest_cost(graph_wrapper: GraphWrapper, heuristic_function: Callable[[Any, Any], float]) -> LowestCostWrapper:

    """Estima o menor custo para atingir o nó alvo (target) de um grafo, com base em um nó de inicio (source), por meio do algoritmo a-star (A*)

    Parameters
    ----------
    graph_wrapper: GraphWrapper
        Encapsulador que agrega os dados de um grafo (grafo em si, nó de destino e nó de inicio) usados para estimar o menor custo
    
    heuristic_function: Callable[[Any, Any], float]
        Função de heurística que estima o custo de um nó até o nó alvo
    
    Returns
    -------
    LowestCostWrapper
        Encapsulador que agrega o caminho de menor custo e o valor desse custo

    """

    if not isinstance(graph_wrapper, GraphWrapper):

        raise TypeError("O argumento precisa ser do tipo GraphWrapper!")

    # Definição do menor caminho com o algoritmo a-star
    lowest_path = nx.astar_path(
        graph_wrapper.graph,
        source=graph_wrapper.source,
        target=graph_wrapper.target,
        heuristic=heuristic_function,
        weight="weigth"
    )

    # Definição do custo do menor caminho com o algoritmo a-star
    lowest_cost = nx.astar_path_length(
        graph_wrapper.graph,
        source=graph_wrapper.source,
        target=graph_wrapper.target,
        heuristic=heuristic_function,
        weight="weigth"
    )

    return LowestCostWrapper(
        lowest_path,
        lowest_cost
    )

