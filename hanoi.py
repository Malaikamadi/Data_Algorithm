"""Recursive Tower of Hanoi and peg stacks."""

def hanoi_moves(n, source="A", spare="B", target="C"):
    """Yield each move as (disk number, source peg, target peg)."""
    if n == 0:
        return
    yield from hanoi_moves(n - 1, source, target, spare)
    yield n, source, target
    yield from hanoi_moves(n - 1, spare, source, target)


def show_hanoi(n):
    pegs = {"A": list(range(n, 0, -1)), "B": [], "C": []}

    def show_pegs():
        return "  ".join(f"{name}={stack}" for name, stack in pegs.items())

    print("Peg stacks (bottom to top)")
    print(f"Start: {show_pegs()}")
    for step, (disk, source, target) in enumerate(hanoi_moves(n), start=1):
        pegs[target].append(pegs[source].pop())
        print(f"{step:>3}. Disk {disk}: {source} -> {target}  {show_pegs()}")
    print(f"Total moves: {2**n - 1}")
