import functools

import networkx as nx


def solver(myinput):
    return p1(myinput), p2(myinput)


@functools.lru_cache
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


def solve2(input, targets, goal):
    """
    Test rotations of the grid to find the correct placement of lights
    The light with ID 1 goes at coordinates 47,30.
    The light with ID 2 goes at coordinates 29,59.
    The light with ID 3 goes at coordinates 56,35.
    """
    network = build_network(input)
    corners = [node for node in network.nodes if network.degree(node) == 2]

    # Use distances to nodes from two corners to infer coordinates
    dA = nx.single_source_shortest_path_length(network, corners[0])
    closest_corner = min(corners[1:], key=lambda corner: dA[corner])
    dB = nx.single_source_shortest_path_length(network, closest_corner)
    coords_dict = {}
    for node in network.nodes:
        r = dA[node]
        c = dB[node]
        coords_dict[node] = r + c * 1j  # rotation is easier with complex numbers

    # translation until ID 1 light is at coordinates 47,30
    translation = targets[0] - coords_dict["1"]
    for node in coords_dict:
        coords_dict[node] += translation

    # rotate around 1 so that 2 is at the right coordinate
    angle = (targets[1] - coords_dict["1"]) / (coords_dict["2"] - coords_dict["1"])
    for node in coords_dict:
        coords_dict[node] = (
            coords_dict["1"] + (coords_dict[node] - coords_dict["1"]) * angle
        )
    # Verify that 3 ended up at the right place
    if abs(coords_dict["3"] - targets[2]) > 1e-6:
        raise ValueError("Rotation did not place ID 3 correctly")
    # That means the goal node is now at the correct coordinates
    return coords_dict[goal]


def p2(myinput: str):
    return solve2(myinput, targets=[47 + 30j, 29 + 59j, 56 + 35j], goal="2026")
