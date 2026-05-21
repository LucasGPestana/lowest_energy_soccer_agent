import networkx as nx


from typing import Any


class GraphWrapper:

    """Representa um encapsulador de dados associados a um grafo"""

    def __init__(self, graph: nx.Graph, source: Any, target: Any) -> None:

        """Inicializa os atributos de instância de GraphWrapper

        Parameters
        ----------
        graph: networkx.Graph
            Grafo do encapsulador
        
        source: Any
            Nó de início do grafo para busca
        
        target: Any
            Nó destino do grafo

        """

        self.__graph = graph
        self.__source = source
        self.__target = target
    
    @property
    def graph(self) -> nx.Graph:

        """Obtém o grafo do encapsulador

        Returns
        -------
        networkx.Graph
            Grafo do encapsulador

        """

        return self.__graph
    
    @property
    def source(self) -> Any:

        """Obtém o nó de inicio do grafo

        Returns
        -------
        Any
            Nó de inicio do grafo

        """

        return self.__source
    
    @property
    def target(self) -> Any:

        """Obtém o nó destino do grafo

        Returns
        -------
        Any
            Nó destino do grafo

        """

        return self.__target