from typing import Sequence, Any


class LowestCostWrapper:

    """Representa um encapsulador dos dados associados ao menor custo de um grafo"""

    def __init__(self, lowest_cost_path: Sequence[Any], lowest_cost: int) -> None:

        """Inicializa os atributos de instância de LowerCostWrapper

        Parameters
        ----------
        lowest_cost_path: Sequence[Any]
            Sequência com caminho de menor custo no grafo
        
        lowest_cost: int
            Valor do menor custo no grafo

        """

        self.__lowest_cost_path = lowest_cost_path
        self.__lowest_cost = lowest_cost
    
    @property
    def lowest_cost_path(self) -> Sequence[Any]:

        """Obtém a sequência com caminho de menor custo no grafo

        Returns
        -------
        Sequence[Any]
            Sequência com caminho de menor custo no grafo

        """

        return self.__lowest_cost_path
    
    @property
    def lowest_cost(self) -> int:

        """Obtém o valor do menor custo no grafo

        Returns
        -------
        int
            Valor do menor custo no grafo

        """

        return self.__lowest_cost