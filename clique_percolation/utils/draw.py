from typing import List, Set, Dict, Hashable
import networkx as nx


def draw_graph(
    graph: nx.Graph,
    communities: List[Set[Hashable]] | None = None,
    title: str = "",
    spring_k: float = 1,
):
    import streamlit as st
    from matplotlib import colormaps
    import matplotlib.pyplot as plt

    pos = nx.spring_layout(graph, seed=10, k=spring_k)

    figure = plt.figure(figsize=(8, 7))
    ax = figure.add_subplot()
    ax.set_title(title)

    if communities is None:
        nx.draw(graph, pos, ax=ax, with_labels=True, node_color="lightblue")
    else:
        community_mapping = get_community_mapping(communities)
        node_colors = [community_mapping[n] for n in graph.nodes()]

        nx.draw(
            graph,
            pos,
            ax=ax,
            with_labels=True,
            node_color=node_colors,
            cmap=colormaps.get_cmap("Set3"),
        )

    st.pyplot(figure)


def get_community_mapping(communities: List[Set[Hashable]]) -> Dict[int, int]:
    community_mapping = {}

    for i, community in enumerate(communities):
        for node in community:
            community_mapping[node] = i

    return community_mapping
