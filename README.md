# DCOMP320 Data Structures and Algorithms

## Open the graphical interface

Double-click `DCOMP320_GUI.html` to open it in your browser. It runs offline. To regenerate the interface from the Python source and open it, run:

```bash
python3 gui.py
```

Choose a problem and use **Next**, **Previous**, **Play**, or **Reset**. The Hanoi demo supports one to ten disks. The graph tab lets you select either figure and switch between Dijkstra and Prim. Expand **Adjacency matrix** below the results to inspect the edge weights.

`gui.py` calls the existing Python algorithms and embeds their results into `gui_template.html`. JavaScript draws and replays those results. After changing the Python code, regenerate the portable page with `python3 gui.py --export DCOMP320_GUI.html`.

## Terminal demos

Use Python 3.9 or later. The project uses the standard library.

Open the extracted `dcomp320_project` folder in your terminal and run:

```bash
python3 dcomp320.py all --disks 3
```

## Where to start

| Problem | Read this file | Run this demo |
| --- | --- | --- |
| 1. Tower of Hanoi | `hanoi.py` | `python3 dcomp320.py hanoi --disks 3` |
| 2. Binary tree traversals | `tree_traversals.py` | `python3 dcomp320.py tree` |
| 3. Huffman coding | `huffman.py` | `python3 dcomp320.py huffman` |
| 4. Weighted graphs | `weighted_graphs.py` | `python3 dcomp320.py graphs` |

`dcomp320.py` reads the command and launches the selected demo. Run `python3 dcomp320.py hanoi` to enter the number of disks interactively.

## 1. Tower of Hanoi

Start with `hanoi_moves()`. Move the top **n − 1** disks to the spare peg, move disk **n** to the target, then move the smaller disks from the spare peg to the target. The recursion stops at zero disks. `show_hanoi()` uses `pop()` and `append()` to update the top of each peg's stack.

This is the easiest presentation topic. Run the three-disk demo and pause at move 4. The first three moves put disks 1 and 2 on B, letting disk 3 move from A to C. The final three moves put the smaller disks on top of disk 3. The general move count is **2ⁿ − 1**.

## 2. Binary tree traversals

`assignment_tree()` builds the 31-node tree. A node numbered **k** has children **2k** and **2k + 1** when those numbers are at most 31. Compare where the visit happens in each traversal.

- Pre-order visits root, left, right.
- In-order visits left, root, right.
- Post-order visits left, right, root.
- Level-order uses a first-in, first-out queue to visit each level from left to right.

## 3. Huffman coding

`huffman_codes()` repeatedly merges the two smallest weights using a min-heap. The first merge combines **a (2)** and **b (4)** into a node of weight 6. The code follows the finished tree, appending **0** for a left edge and **1** for a right edge. The total encoded length is the sum of each frequency multiplied by its code length, which gives **96 bits**.

## 4. Weighted graphs

`FIGURE_1` and `FIGURE_2` hold the weighted edges. `make_graph()` stores each undirected edge in both directions. `dijkstra()` takes the vertex with the smallest tentative distance and updates its neighbors when it finds a lower-cost route. In Figure 1, **A → D → H → E → J → L** costs **20**. `prim()` grows a minimum spanning tree by adding the cheapest edge from the current tree to a new vertex. The spanning-tree weights are **35** and **42**.
