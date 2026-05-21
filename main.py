from utils.metrics import calculate_euclidian_distance

from services.graph import build_position_graph, estimate_lowest_cost

# Representação do campo em matriz
field = [
    [" ", " ", " ", " ", "G"],
    [" ", "D", " ", "D", " "],
    ["D", " ", "D", " ", " "],
    [" ", "D", " ", " ", " "],
    ["P", " ", " ", " ", " "],
]

# Representações dos elementos
elems_repr = {
    "player": "P",
    "defender": "D",
    "goal": "G",
    "empty": " "
}

try:

    # Constroi o grafo de posições
    gw = build_position_graph(field, elems_repr)

    print(gw.graph)
    print(gw.source)
    print(gw.target)

    # Estima o menor custo com os dados do grafo
    lcw = estimate_lowest_cost(gw, calculate_euclidian_distance)

    print(" -> ".join([f"{node}" for node in lcw.lowest_cost_path]))
    print(lcw.lowest_cost)

except ValueError as exc:

    print(exc)

except TypeError as exc:

    print(exc)

except Exception as exc:

    print(exc)