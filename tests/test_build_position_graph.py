import unittest


from services.graph import build_position_graph


class TestBuildPositionGraph(unittest.TestCase):

    """Representa testes unitários aplicados a função de construir um grafo de posição"""

    def test_success(self) -> None:

        """Testa situação em que a função é executada corretamente"""

        field = [
            [3, 2, 3],
            [3, 1, 3],
            [3, 0, 3],
        ]

        elems_repr = {
            "player": 0,
            "defender": 1,
            "goal": 2,
            "empty": 3,
        }

        gw = build_position_graph(field, elems_repr)

        expected_nodes = [
            (0, 0), (0, 1), (0, 2), 
            (1, 0), (1, 2),
            (2, 0), (2, 1), (2, 2),
            ]

        self.assertEqual(gw.source, (2, 1))
        self.assertEqual(gw.target, (0, 1))
        self.assertEqual(list(gw.graph.nodes), expected_nodes)