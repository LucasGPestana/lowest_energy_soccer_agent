from typing import Sequence


def calculate_euclidian_distance(p1: Sequence[int], p2: Sequence[int]) -> float:

    """Calcula a distância euclidiana entre dois pontos em R²

    Parameters
    ----------
    p1: Sequence[int]
        Coordenadas em R² do ponto 1
    
    p2: Sequence[int]
        Coordenadas em R² do ponto 2
    
    Returns
    -------
    float
        Distância euclidiana entre os dois pontos em R²

    """

    if not isinstance(p1, (list, tuple)) or not isinstance(p2, (list, tuple)):

        raise TypeError("Os pontos precisam ser sequências (listas ou tuplas)!")

    if len(p1) != 2 or len(p2) != 2:

        raise ValueError("As coordenadas precisam ser em duas dimensões!")

    y1, x1 = p1
    y2, x2 = p2

    return ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** (1 / 2)