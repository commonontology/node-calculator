"""
Node Calculator -- Information bits in relational structures.

Core premise: both entities (nodes) and relationships (connections) are
first-class bits of information. A connection between two things IS a
thing, carrying 1 bit of structural information just like the nodes it
links.

Calculator 1: Nodes + pairwise connections = n(n+1)/2  (triangular numbers)
Calculator 2: + meta-connections (connections between connections)
Calculator 3: Arbitrary depth -- iterated triangular numbers
"""

import sys
from math import comb

# Force UTF-8 on Windows so box-drawing chars work in any terminal
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stdin.reconfigure(encoding="utf-8", errors="replace")


def calc_bits_by_level(n: int, depth: int) -> list[int]:
    """
    Compute the bit count at each relational level.

    Level 0: n nodes
    Level 1: C(n, 2) connections between nodes
    Level 2: C(level_1, 2) connections between connections
    ...
    Level d: C(level_{d-1}, 2)

    Returns a list of counts, one per level.
    """
    levels = [n]
    current = n
    for _ in range(depth):
        current = comb(current, 2)
        levels.append(current)
        if current <= 1:
            levels.extend([0] * (depth - len(levels) + 1))
            break
    return levels


def fmt(n: int) -> str:
    """Format large numbers with comma separators."""
    return f"{n:,}"


LEVEL_NAMES = [
    "Nodes",
    "Connections",
    "Meta-connections",
    "Meta^2-connections",
    "Meta^3-connections",
    "Meta^4-connections",
    "Meta^5-connections",
    "Meta^6-connections",
]


def level_name(i: int) -> str:
    if i < len(LEVEL_NAMES):
        return LEVEL_NAMES[i]
    return f"Meta^{i-1}-connections"


def display_breakdown(n: int, depth: int) -> None:
    """Show a full breakdown of bits at each relational level."""
    levels = calc_bits_by_level(n, depth)
    total = sum(levels)

    print(f"\n  n = {n}, depth = {depth}")
    print(f"  {'-' * 50}")

    for i, count in enumerate(levels):
        name = level_name(i)
        pct = (count / total * 100) if total > 0 else 0
        print(f"  Level {i}  {name:<22} {fmt(count):>16}  ({pct:5.1f}%)")

    print(f"  {'-' * 50}")
    print(f"  {'Total':<30} {fmt(total):>16}")
    print()


def read_int(prompt: str, *, allow_back: bool = True):
    """Read a non-negative integer from stdin. Returns None if user types 'b'."""
    while True:
        raw = input(prompt).strip()
        if allow_back and raw.lower() == "b":
            return None
        try:
            val = int(raw)
            if val < 0:
                print("  Must be non-negative.")
                continue
            return val
        except ValueError:
            print("  Please enter a valid integer.")


def run_calculator_1() -> None:
    """Nodes + Connections calculator."""
    print("\n=== Calculator 1: Nodes + Connections ===")
    print("  Formula: n + C(n,2) = n(n+1)/2")
    print()

    while True:
        n = read_int("  Enter n (or 'b' to go back): ")
        if n is None:
            return
        display_breakdown(n, depth=1)


def run_calculator_2() -> None:
    """Nodes + Connections + Meta-connections calculator."""
    print("\n=== Calculator 2: Nodes + Connections + Meta-connections ===")
    print("  Formula: n + C(n,2) + C(C(n,2), 2)")
    print()

    while True:
        n = read_int("  Enter n (or 'b' to go back): ")
        if n is None:
            return
        display_breakdown(n, depth=2)


def run_calculator_3() -> None:
    """Arbitrary-depth relational calculator."""
    print("\n=== Calculator 3: Arbitrary Depth ===")
    print("  Iterated triangular numbers -- connections all the way down.")
    print()

    while True:
        n = read_int("  Enter n (or 'b' to go back): ")
        if n is None:
            return

        depth = read_int("  Enter depth (levels of connection): ", allow_back=False)

        if n > 100 and depth > 2:
            print("  Warning: numbers grow hyper-exponentially. This may take a moment...")

        display_breakdown(n, depth)


def show_table() -> None:
    """Display a reference table comparing calculators."""
    print("\n=== Reference Table (n = 1..12) ===")
    print(f"  {'n':>3}  {'Calc 1':>10}  {'Calc 2':>16}  {'Ratio':>7}")
    print(f"  {'-' * 42}")

    for n in range(1, 13):
        c1 = sum(calc_bits_by_level(n, 1))
        c2 = sum(calc_bits_by_level(n, 2))
        ratio = c2 / c1 if c1 > 0 else 0
        print(f"  {n:>3}  {fmt(c1):>10}  {fmt(c2):>16}  {ratio:>6.1f}x")

    print()


def main() -> None:
    print()
    print("  +---------------------------------------------+")
    print("  |          NODE  CALCULATOR                    |")
    print("  |  Relationships as first-class information    |")
    print("  +---------------------------------------------+")

    while True:
        print()
        print("  [1]  Nodes + Connections")
        print("  [2]  Nodes + Connections + Meta-connections")
        print("  [3]  Arbitrary depth")
        print("  [t]  Reference table")
        print("  [q]  Quit")
        print()

        choice = input("  Select: ").strip().lower()

        if choice == "1":
            run_calculator_1()
        elif choice == "2":
            run_calculator_2()
        elif choice == "3":
            run_calculator_3()
        elif choice == "t":
            show_table()
        elif choice == "q":
            print("\n  Done.\n")
            break
        else:
            print("  Invalid choice.")


if __name__ == "__main__":
    main()
