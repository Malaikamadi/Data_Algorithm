"""Generate and open the interactive browser GUI using the project algorithms."""

import argparse
import json
from pathlib import Path
import tempfile
import webbrowser

from hanoi import hanoi_moves
from huffman import FREQUENCIES, encode, huffman_codes
from tree_traversals import assignment_tree, inorder, level_order, postorder, preorder
from weighted_graphs import FIGURE_1, FIGURE_2, dijkstra, make_graph, prim, shortest_path


def graph_data(edges):
    graph = make_graph(edges)
    vertices = sorted(graph)
    distances, previous, trace = dijkstra(graph, "A")
    return {
        "edges": edges,
        "vertices": vertices,
        "matrix": [[0 if a == b else graph[a].get(b, "–") for b in vertices] for a in vertices],
        "routes": [[vertex, distances[vertex], shortest_path(previous, "A", vertex)]
                   for vertex in vertices],
        "trace": trace,
        "mst": prim(graph, "A"),
    }


def project_data():
    root = assignment_tree()
    codes, merges = huffman_codes(FREQUENCIES)
    sample = "".join(symbol * weight for symbol, weight in FREQUENCIES.items())
    return {
        "hanoi": {n: list(hanoi_moves(n)) for n in range(1, 11)},
        "traversals": {name: list(visit(root)) for name, visit in (
            ("Pre-order", preorder), ("In-order", inorder),
            ("Post-order", postorder), ("Level-order", level_order))},
        "frequencies": FREQUENCIES,
        "codes": codes,
        "merges": merges,
        "sample": sample,
        "encoded": encode(sample, codes),
        "graphs": [graph_data(FIGURE_1), graph_data(FIGURE_2)],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--export", type=Path, help="Write a portable HTML page without opening it")
    args = parser.parse_args()
    template = Path(__file__).with_name("gui_template.html").read_text(encoding="utf-8")
    page = template.replace("/* PROJECT_DATA */", json.dumps(project_data(), ensure_ascii=False))
    if args.export:
        path = args.export
    else:
        path = Path(tempfile.mkdtemp(prefix="dcomp320-")) / "DCOMP320_GUI.html"
    path.write_text(page, encoding="utf-8")
    if not args.export:
        webbrowser.open(path.resolve().as_uri())
    print(path.resolve())


if __name__ == "__main__":
    main()
