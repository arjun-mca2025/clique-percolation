# Type definitions
from typing import List, Hashable

# External dependencies
import networkx as nx
from collections import deque


def connected_components(graph: nx.Graph) -> List[nx.Graph]:
    nodes = list(graph.nodes())
    connected_components: List[nx.Graph] = []
    visited = dict(zip(nodes, [False] * len(nodes)))

    for startNode in nodes:
        if visited[startNode]:
            continue

        component_nodes: List = []

        queue = deque()
        queue.append(startNode)

        while queue:
            # "Visit" the start node
            visited[startNode] = True
            component_nodes.append(startNode)

            for neighbour in graph.neighbors(startNode):
                if not visited[neighbour]:
                    queue.append(neighbour)

            startNode = queue.pop()

        component_graph = nx.Graph()
        component_graph.add_nodes_from(component_nodes)
        connected_components.append(component_graph)

    return connected_components
