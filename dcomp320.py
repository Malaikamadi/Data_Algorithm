"""DCOMP320 project. Run with Python 3.9+ using only the standard library."""

import argparse

from hanoi import show_hanoi
from huffman import show_huffman
from tree_traversals import show_tree
from weighted_graphs import FIGURE_1, FIGURE_2, show_graph


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("problem", choices=("hanoi", "tree", "huffman", "graphs", "all"))
    parser.add_argument("--disks", type=int, help="number of disks for Hanoi")
    args = parser.parse_args()

    if args.problem in ("hanoi", "all"):
        n = args.disks
        if n is None:
            try:
                n = int(input("Enter the number of disks: "))
            except (ValueError, EOFError):
                parser.error("enter a whole number of disks")
        if n < 1:
            parser.error("disk count must be positive")
        print("\nProblem 1 - Tower of Hanoi")
        show_hanoi(n)
    if args.problem in ("tree", "all"):
        print("\nProblem 2 - Tree traversals")
        show_tree()
    if args.problem in ("huffman", "all"):
        print("\nProblem 3 - Huffman coding")
        show_huffman()
    if args.problem in ("graphs", "all"):
        print("\nProblem 4 - Weighted graphs")
        show_graph(FIGURE_1, 1)
        print()
        show_graph(FIGURE_2, 2)


if __name__ == "__main__":
    main()
