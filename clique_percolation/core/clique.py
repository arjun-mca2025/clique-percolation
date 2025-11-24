# Type dependencies
from typing import Hashable, Tuple, List, Set

# External dependencies
import networkx as nx


def bron_kerbosch(graph: nx.Graph) -> List[nx.Graph]:
    """Find all maximal cliques in the given graph

    Args:
        graph (nx.Graph): The graph in which cliques are to be found

    Returns:
        List[nx.Graph]: A list of graphs that are all maximal cliques
    """
    nodes = graph.nodes()
    edges = graph.edges()

    # Initialize the set for running the Bron-Kerbosch Algorithm
    R = set()
    P = set(nodes)
    X = set()

    maximal_cliques: List[Set[Hashable]] = []
    bron_kerbosch_helper(R, P, X, graph, maximal_cliques)

    maximal_cliques_graphs: List[nx.Graph] = []
    for maximal_clique in maximal_cliques:
        edges_to_add: Set[Tuple[Hashable, Hashable]] = set()

        for u, v in edges:
            if u in maximal_clique and v in maximal_clique:
                edges_to_add.add((u, v))

        maximal_cliques_graphs.append(reconstruct_graph(maximal_clique, edges_to_add))

    return maximal_cliques_graphs


def bron_kerbosch_helper(
    R: Set[Hashable],
    P: Set[Hashable],
    X: Set[Hashable],
    graph: nx.Graph,
    cliques: List[Set[Hashable]],
) -> None:
    """Recursive function to find all the maximal cliques in the given graph

    Args:
        R (Set[Hashable]): The current set being grown
        P (Set[Hashable]): The candidate nodes that can be added
        X (Set[Hashable]): Nodes that have already been added
        graph (nx.Graph): The graph in which we have to look for maximal cliques
        cliques (List[Set[Hashable]]): List that needs to be modified with new cliques

    Returns:
        None
    """

    if not X and not P:
        # if X and P are empty
        cliques.append(R.copy())

    for v in list(P):
        neighbours_v = set(graph.neighbors(v))
        bron_kerbosch_helper(
            R | {v}, P & neighbours_v, X & neighbours_v, graph, cliques
        )

        P.remove(v)
        X.add(v)


def reconstruct_graph(
    nodes: Set[Hashable], edges: Set[Tuple[Hashable, Hashable]]
) -> nx.Graph:
    graph = nx.Graph()
    graph.add_nodes_from(nodes)
    graph.add_edges_from(edges)
    return graph
