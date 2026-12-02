"""Adjacency matrices, Dijkstra's shortest paths, and Prim's spanning trees."""

from heapq import heappop, heappush
from math import inf


# Each tuple is one undirected weighted edge transcribed from page 3.
FIGURE_1 = (
    ("A", "D", 4), ("B", "C", 2), ("B", "D", 8), ("C", "E", 5),
    ("C", "J", 10), ("D", "F", 6), ("D", "G", 3), ("D", "H", 9),
    ("D", "K", 6), ("E", "H", 4), ("E", "I", 9), ("E", "J", 2),
    ("F", "G", 1), ("F", "K", 7), ("G", "K", 4), ("H", "I", 3),
    ("H", "K", 6), ("I", "J", 7), ("J", "L", 1),
)
FIGURE_2 = (
    ("A", "B", 2), ("A", "D", 15), ("A", "I", 9), ("B", "C", 3),
    ("B", "D", 5), ("B", "E", 17), ("C", "E", 12), ("C", "F", 18),
    ("D", "E", 4), ("D", "G", 6), ("E", "F", 13), ("E", "G", 11),
    ("E", "H", 7), ("F", "H", 14), ("G", "H", 19), ("G", "I", 8),
    ("G", "J", 1), ("H", "J", 16), ("I", "J", 1),
)


def make_graph(edges):
    graph = {}
    for a, b, weight in edges:
        graph.setdefault(a, {})[b] = weight
        graph.setdefault(b, {})[a] = weight
    return graph


def dijkstra(graph, start):
    distances = dict.fromkeys(graph, inf)
    previous = {}
    distances[start] = 0
    queue = [(0, start)]
    trace = []

    while queue:
        distance, vertex = heappop(queue)
        if distance != distances[vertex]:
            continue
        updates = {}
        for neighbor, weight in graph[vertex].items():
            candidate = distance + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                previous[neighbor] = vertex
                updates[neighbor] = candidate
                heappush(queue, (candidate, neighbor))
        trace.append((vertex, distance, updates))

    return distances, previous, trace


def shortest_path(previous, start, target):
    path = [target]
    while path[-1] != start:
        if path[-1] not in previous:
            return []
        path.append(previous[path[-1]])
    return path[::-1]


def prim(graph, start):
    visited = set()
    queue = [(0, start, start)]
    tree = []
    while queue:
        weight, parent, vertex = heappop(queue)
        if vertex in visited:
            continue
        visited.add(vertex)
        if vertex != start:
            tree.append((parent, vertex, weight))
        for neighbor, edge_weight in graph[vertex].items():
            if neighbor not in visited:
                heappush(queue, (edge_weight, vertex, neighbor))
    if len(visited) != len(graph):
        raise ValueError("Prim requires a connected graph.")
    return tree


def show_graph(edges, number):
    graph = make_graph(edges)
    vertices = sorted(graph)
    print(f"Figure {number}")
    print("Adjacency matrix (dash means no edge)")
    print("   " + "".join(f"{vertex:>4}" for vertex in vertices))
    for a in vertices:
        row = [0 if a == b else graph[a].get(b, "-") for b in vertices]
        print(f"{a:>3}" + "".join(f"{weight:>4}" for weight in row))

    print("\nDijkstra from A")
    distances, previous, trace = dijkstra(graph, "A")
    for step, (vertex, cost, updates) in enumerate(trace, start=1):
        changes = ", ".join(f"{neighbor}={value}" for neighbor, value in sorted(updates.items()))
        print(f"{step:>2}. Settle {vertex} at {cost}. Improved: {changes or '-'}")
    print("\nVertex  Cost  Shortest path from A")
    for vertex in vertices:
        path = " -> ".join(shortest_path(previous, "A", vertex))
        print(f"{vertex:6}  {distances[vertex]:4}  {path or 'Unreachable'}")
    if "L" in graph:
        path = " -> ".join(shortest_path(previous, "A", "L"))
        print(f"A to L: {path} (cost {distances['L']})")
    else:
        print("Figure 2 ends at vertex J. A to L applies to Figure 1.")

    print("\nPrim minimum spanning tree from A")
    tree = prim(graph, "A")
    for step, (a, b, weight) in enumerate(tree, start=1):
        print(f"{step:>2}. {a} -- {b}, weight {weight}")
    print(f"Total spanning-tree weight: {sum(weight for _, _, weight in tree)}")
