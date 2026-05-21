import unittest


from utils.metrics import calculate_euclidian_distance


import pytest


class TestCalculateEuclidianDistance(unittest.TestCase):

    """Representa testes unitários aplicados a função de calcular distância euclidiana"""

    def test_success(self) -> None:

        """Testa situação em que a função é executada corretamente"""

        dst1 = calculate_euclidian_distance((1, 2), (1, 2))
        dst2 = calculate_euclidian_distance((4, 2), (7, 1))

        self.assertEqual(dst1, 0)
        self.assertEqual(round(dst2, 2), 3.16)
    
    def test_points_not_sequence_type(self) -> None:

        """Testa situação em que os pontos passados a função não são do tipo Sequence"""

        with pytest.raises(TypeError):

            dst = calculate_euclidian_distance(1, (7, 1))
            dst = calculate_euclidian_distance((4, 2), "ABC")