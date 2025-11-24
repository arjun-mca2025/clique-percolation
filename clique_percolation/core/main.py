"""
Algorithm for clique percolation:

1. Find all cliques of size k and store them in a list C.
2. Construct a helper graph. Call it H. For each clique, add a node in H.
3. For c1 in C:
    For c2 in C:
        if c1 == c2: continue
        else
            if |intersection(c1, c2)| == k-1:
                # these two cliques are adjacent
                Add an edge between c1 and c2 in H
4. Find all connected components in H. Each connected component corresponds to one community, consisting of all nodes (from the original graph) existing in that community.
"""

# Type definitions
from typing import List, Set, Hashable

# External dependencies
import networkx as nx

# Internal dependencies
from .subgraphs import get_subgraphs
from .connected_component import connected_components
from .clique import bron_kerbosch


def clique_percolation(graph: nx.Graph, size: int) -> List[Set[Hashable]]:
    # Find all maximal cliques
    maximal_cliques = bron_kerbosch(graph)

    # Find all cliques of the given size
    k_cliques: List[nx.Graph] = []
    for maximal_clique in maximal_cliques:
        subgraphs = get_subgraphs(maximal_clique, size)
        for subgraph in subgraphs:
            k_cliques.append(subgraph)

    helper_graph = nx.Graph()

    # Define a mapping
    mapping: List[nx.Graph] = []

    # Create the helper graph
    for i, k_clique in enumerate(k_cliques):
        helper_graph.add_node(i)
        mapping.append(k_clique)

    # Add edges to the helper graph based on the condition described above
    for i in range(len(k_cliques)):
        for j in range(len(k_cliques)):
            clique_i = mapping[i]
            clique_j = mapping[j]

            if len((nx.intersection(clique_i, clique_j).nodes)) == size - 1:
                # Condition satisfied
                helper_graph.add_edge(i, j)

    # Find connected components in the graph. Each component corresponds to a community

    communities = []

    for i, component in enumerate(connected_components(helper_graph)):
        clique_indices = list(
            component.nodes
        )  # Indices in mapping that form a connected component
        nodes: Set[Hashable] = set()

        for clique in [mapping[i] for i in clique_indices]:
            nodes |= set(clique.nodes)

        communities.append(nodes)

    return communities
