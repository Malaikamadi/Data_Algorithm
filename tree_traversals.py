"""Four traversals of the assignment's binary tree."""

from collections import deque
from dataclasses import dataclass
from typing import Optional


@dataclass
class TreeNode:
    value: int
    left: Optional["TreeNode"] = None
    right: Optional["TreeNode"] = None


def assignment_tree(value=1):
    # In the supplied figure, node k has children 2k and 2k + 1 if present.
    if value > 31:
        return None
    return TreeNode(value, assignment_tree(2 * value), assignment_tree(2 * value + 1))


def preorder(node):
    if node is not None:
        yield node.value
        yield from preorder(node.left)
        yield from preorder(node.right)


def inorder(node):
    if node is not None:
        yield from inorder(node.left)
        yield node.value
        yield from inorder(node.right)


def postorder(node):
    if node is not None:
        yield from postorder(node.left)
        yield from postorder(node.right)
        yield node.value


def level_order(root):
    if root is None:
        return
    queue = deque([root])
    while queue:
        node = queue.popleft()
        yield node.value
        for child in (node.left, node.right):
            if child is not None:
                queue.append(child)


def show_tree():
    root = assignment_tree()
    for title, traversal in (
        ("Pre-order", preorder),
        ("In-order", inorder),
        ("Post-order", postorder),
        ("Level-order", level_order),
    ):
        print(f"{title:11} {' -> '.join(map(str, traversal(root)))}")
