# External dependencies
import streamlit as st
import networkx as nx

# Internal dependencies
from clique_percolation.utils import draw_graph
from clique_percolation import clique_percolation

# Define the title for the Streamlit window
st.title("Clique Percolation Method (CPM) for Community Detection")

# Define controls
k = st.sidebar.slider("Percolation Constant", min_value=1, max_value=10, value=1)
dataset = st.sidebar.selectbox("Graph Dataset", ["Toy (Overlapping)", "Caveman"])
spring_k = st.sidebar.slider(
    "Spring Constant", min_value=0.1, max_value=3.0, step=0.2, value=2.7
)

if dataset == "Toy (Overlapping)":
    graph = nx.Graph()
    graph.add_edges_from(
        [
            (1, 2),
            (2, 3),
            (3, 1),  # Forms a tringle
            (3, 4),
            (4, 5),
            (5, 3),  # Forms another triangle
            # Node 3 is common to both the 3-cliques, and should therefore appear in both the identified communities
        ]
    )
elif dataset == "Caveman":
    graph = nx.connected_caveman_graph(4, 8)


communities = clique_percolation(graph, k)
if len(communities) == 0:
    communities = None

draw_graph(graph, communities=communities, title=dataset, spring_k=spring_k)
