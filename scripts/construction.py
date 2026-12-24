"""The 150 by 364 construction. Coordinates start at the lower left."""
from pair import assign


def geometry():
    for i in range(13):
        x = 0
        for s in map(int, ("74774774", "74747747")[i % 2]):
            for y in range(28*i, 28*(i+1), s):
                yield x, y, s
                yield 150-x-s, y, s
            x += s
    for left, tall in [(47, {6, 17}), (75, {3, 14})]:
        y = 0
        for i in range(1, 20):
            for s in map(int, "74747" if i in tall else "747"):
                for x in range(left, left+28, s):
                    yield x, y, s
                y += s


if __name__ == "__main__":
    for i, pair in enumerate(assign(list(geometry())), 1):
        print(i, *pair)
