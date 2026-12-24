"""Standalone verification of the 4–7 rectangle using the standard library."""
from pathlib import Path
import sys


def verify(lines):
    cells = bytearray(150*364)
    count = corners = 0
    for count, line in enumerate(lines, 1):
        number, x, y, u, v = map(int, line.split())
        if number != count:
            raise ValueError(f"Unexpected pair ID on line {count}")
        # Twice the absolute center distances. Side lengths sum to 11.
        dx = abs(2*x + 4 - (2*u + 7))
        dy = abs(2*y + 4 - (2*v + 7))
        if max(dx, dy) != 11:
            raise ValueError(f"Pair {count} is separated or overlaps")
        corners += dx == dy
        for a, b, side in [(x, y, 4), (u, v, 7)]:
            if a < 0 or b < 0 or a+side > 150 or b+side > 364:
                raise ValueError(f"Pair {count} out of bounds")
            for j in range(b, b+side):
                for i in range(a, a+side):
                    index = 150*j+i
                    if cells[index]:
                        raise ValueError(f"Overlap at {i}, {j} in pair {count}")
                    cells[index] = 1
    if 0 in cells or count != 840:
        raise ValueError("Incomplete rectangle")
    return count-corners, corners


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/"docs/pairs.txt"
    with path.open() as lines:
        edges, corners = verify(lines)
    print(f"150 x 364 verified. All 54600 cells covered once. {edges} edge + {corners} corner pairs.")
