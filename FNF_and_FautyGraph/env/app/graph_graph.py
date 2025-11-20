import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

def BFS_time(G):
    """
        Measures BFS visit time
    """
    visit_time = [0 for _ in range(len(G))]

    queue = deque()
    for v in range(len(G)):
        queue.append((v, 0))
    while queue:
        y, time = queue.popleft()
        for w in G[y]:
            visit_time[w]=time+1
            queue.append((w,time+1))

    return visit_time

def graph(G, w):
    """
        Graphs a graph.
        Creates new graph and new data connected with it
        so original graph may be represented with nodes layer-by-layer
    """

    V = range(len(G))
    visit_time = BFS_time(G)

    #realV represents order of nodes in new graph
    V_order = sorted(V, key = lambda x: visit_time[x])

    #transposer's index represents original node and value represents new representation of node
    transposer = [None for _ in range(len(G))]
    for i, v in enumerate(V_order):
        transposer[v]=i
    E = [(transposer[i], transposer[v]) for i, vertices in enumerate(G) for v in vertices]

    #association of new nodes with alphabetical char names
    labels = {i: w[v] for i, v in enumerate(V_order)}


    node_per_layer_count = dict()
    for layer in visit_time:
        if layer in node_per_layer_count:
            node_per_layer_count[layer]+=1
        else:
            node_per_layer_count[layer]=1
    
    node_per_layer_count = sorted(list(node_per_layer_count.items()))

    # Position of nodes in 2D for "layer-by-layer" representation
    position = dict()
    m=0
    for i, n in node_per_layer_count:
        for j in range(n):
            position[m+j] = ((j)/(n), -i)  
        m+=n

    # New graph created only for graphical representation
    graphical_G = nx.DiGraph()
    graphical_G.add_nodes_from(V)
    graphical_G.add_edges_from(E)

    nx.draw_networkx_nodes(graphical_G, position, node_color='lightblue', node_size=700)

    nx.draw_networkx_edges(graphical_G, position, arrowstyle='->', arrowsize=20, edge_color='gray', width=2)

    nx.draw_networkx_labels(graphical_G, position, font_size=12, labels=labels, font_color='black')

    plt.axis('off')
    plt.savefig(w + "_graph.png")
    plt.show()
