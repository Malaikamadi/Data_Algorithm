"""Huffman coding for the assignment's symbol frequencies."""

from dataclasses import dataclass
from heapq import heappop, heappush
from itertools import count
from typing import Optional


FREQUENCIES = {"a": 2, "b": 4, "c": 8, "d": 16, "e": 16}


@dataclass
class HuffmanNode:
    symbols: str
    left: Optional["HuffmanNode"] = None
    right: Optional["HuffmanNode"] = None


def huffman_codes(frequencies):
    queue = []
    serial = count()
    for symbol, weight in sorted(frequencies.items()):
        heappush(queue, (weight, next(serial), HuffmanNode(symbol)))

    merges = []
    while len(queue) > 1:
        left_weight, _, left = heappop(queue)
        right_weight, _, right = heappop(queue)
        parent = HuffmanNode(left.symbols + right.symbols, left, right)
        total = left_weight + right_weight
        merges.append((left.symbols, left_weight, right.symbols, right_weight, total))
        heappush(queue, (total, next(serial), parent))

    codes = {}

    def assign(node, prefix):
        if node.left is None:
            codes[node.symbols] = prefix or "0"
            return
        assign(node.left, prefix + "0")
        assign(node.right, prefix + "1")

    if queue:
        assign(queue[0][2], "")
    return codes, merges


def encode(message, codes):
    return "".join(codes[symbol] for symbol in message)


def show_huffman():
    codes, merges = huffman_codes(FREQUENCIES)
    print("Huffman merges")
    for step, (left, lw, right, rw, total) in enumerate(merges, start=1):
        print(f"{step}. {left} ({lw}) + {right} ({rw}) -> {total}")
    print("\nSymbol  Frequency  Code  Bits contributed")
    for symbol, weight in FREQUENCIES.items():
        code = codes[symbol]
        print(f"{symbol:6}  {weight:9}  {code:4}  {weight * len(code):16}")
    # The brief gives counts only. Grouped symbols create one example message.
    example = "".join(symbol * weight for symbol, weight in FREQUENCIES.items())
    encoded = encode(example, codes)
    print(f"Example input:   {example}")
    print(f"Encoded example: {encoded}")
    print(f"Encoded payload length: {len(encoded)} bits")
