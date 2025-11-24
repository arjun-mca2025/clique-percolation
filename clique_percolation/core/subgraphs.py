# Type dependencies
from typing import List

# External dependencies
import networkx as nx
from itertools import combinations


def get_subgraphs(graph: nx.Graph, size: int) -> List[nx.Graph]:
    """Get all subgraphs of the given graph of a particular size

    Args:
        graph (nx.Graph): The graphs whose subgraphs are to be returned
        size (int): The number of nodes that need to be present in each of those subgraphs

    Returns:
        List[nx.Graph]: List of subgraphs of the desired size
    """
    nodes = set(graph.nodes())
    edges = set(graph.edges())

    subgraphs: List[nx.Graph] = []  # Initialize subsets as an empty list

    for node_subset in combinations(nodes, size):
        subgraph = nx.Graph()
        subgraph.add_nodes_from(set(node_subset))

        for u, v in edges:
            if u in node_subset and v in node_subset:
                subgraph.add_edge(u, v)

        subgraphs.append(subgraph)

    return subgraphs
