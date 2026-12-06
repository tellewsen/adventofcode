import functools

import networkx as nx


def solver(myinput):
    return p1(myinput), p2(myinput)


@functools.lru_cache()
def build_network(myinput: str):
    network = nx.Graph()
    for line in myinput.strip().split("\n"):
        parts = line.split("-")
        node = parts[0]
        neighbors = parts[1].split(",")
        for neighbor in neighbors:
            network.add_edge(node, neighbor)
    return network


def p1(myinput: str):
    network = build_network(myinput)
    return nx.center(network)[0]


def p2(myinput: str):
    """
    Test rotations of the grid to find the correct placement of lights
    The light with ID 1 goes at coordinates 47,30.
    The light with ID 2 goes at coordinates 29,59.
    The light with ID 3 goes at coordinates 56,35.
    """
    network = build_network(myinput)
    corners = [node for node in network.nodes if network.degree(node) == 2]
    print(nx.number_of_nodes(network) ** 0.5)

    # Use distances to nodes from two corners to infer coordinates
    dA = nx.single_source_shortest_path_length(network, corners[0])
    closest_corner = min(corners[1:], key=lambda corner: dA[corner])
    dB = nx.single_source_shortest_path_length(network, closest_corner)
    coords_dict = {}
    for node in network.nodes:
        r = dA[node]
        c = dB[node]
        coords_dict[node] = (r, c)
    # But my grid is 41*41 and I'm supposed to put lights at 56,36
    # and I need more coffee to do translation and rotation.
    return None  # node_coords.get("2026", None)
