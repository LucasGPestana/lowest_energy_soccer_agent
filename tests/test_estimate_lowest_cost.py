import unittest


from schemas.graph_wrapper import GraphWrapper

from services.graph import estimate_lowest_cost


import networkx as nx


class TestEstimateLowestCost(unittest.TestCase):

    """Representa testes unitários aplicados a função de estimar o menor custo"""

    def test_success(self) -> None:

        """Testa situação em que a função é executada corretamente"""

        """Campo representado
        
        [
            [3, 2, 3],
            [3, 1, 3],
            [3, 0, 3]
        ]

        0 - Player
        1 - Defender
        2 - Goal
        3 - Empty

        """

        graph = nx.DiGraph()

        start = (2, 1)
        goal = (0, 1)

        moves = [
            (0, 1, 1),
            (0, -1, 1),
            (-1, 0, 1),
            (-1, -1, 3),
            (-1, 1, 3),
        ]

        # Adiciona os nós
        for i in range(3):
            for j in range(3):

                current = (i, j)

                if current == (1, 1):

                    continue

                graph.add_node(current)

                # Adiciona as arestas

                for di, dj, cost in moves:

                    ni = i + di
                    nj = j + dj

                    if (ni >= 0 and ni < 3) and (nj >= 0 and nj < 3):

                        if (ni, nj) != (1, 1):

                            graph.add_edge(current, (ni, nj), weigth=cost)

        gw = GraphWrapper(
            graph,
            start,
            goal,
        )

        h = lambda x, y: ((x[1] - y[1]) ** 2 + (x[0] - y[0]) ** 2) ** (1/2)

        lcw = estimate_lowest_cost(gw, h)

        expected_path = [
            (2, 1), (2, 2),
            (1, 2), (0, 2), (0, 1)
        ]

        self.assertEqual(lcw.lowest_cost_path, expected_path)
        self.assertEqual(lcw.lowest_cost, 4)

        