import networkx as nx
import os
import json

# Dummy static call map for demonstration purposes
CALL_MAP = {
    "UI -> Controller": "repo1:Controller.java",
    "Controller -> Service1": "repo2:Service1.java",
    "Service1 -> Service2": "repo3:Service2.java",
    "Service2 -> API": "repo3:API.java"
}

def build_flow(error_point):
    G = nx.DiGraph()
    for edge, location in CALL_MAP.items():
        a, b = edge.split(" -> ")
        G.add_edge(a, b, repo=location)
    for node in G.nodes:
        G.nodes[node]['color'] = 'red' if error_point in node else 'blue'
    return G