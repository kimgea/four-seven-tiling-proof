"""Draw the paired tiles as a landscape SVG. Read pairs.txt on stdin."""
from collections import Counter, defaultdict
from itertools import combinations
import sys

palette = ("#6bcbe1", "#ffcc6a", "#cde978", "#fc8882", "#d9a3ed", "#76d7b4")
cells = {}
vertices = defaultdict(set)
tiles = {}
markers = []
for line in sys.stdin:
    i, x, y, u, v = map(int, line.split())
    # Rotate clockwise into SVG coordinates, so the origin is at top left.
    tiles[i] = [(y, x, 4), (v, u, 7)]
    for a, b, s in tiles[i]:
        for j in range(a, a+s+1):
            for k in range(b, b+s+1):
                vertices[j, k].add(i)
                if j < a+s and k < b+s:
                    if (j, k) in cells:
                        raise ValueError("overlapping cells")
                    cells[j, k] = i
    if abs(2*x-2*u-3) == abs(2*y-2*v-3) == 11:
        markers.append((max(y, v), max(x, u), 1 if (x-u)*(y-v)>0 else -1))
if (len(tiles), len(cells), len(markers)) != (840, 54600, 34):
    raise ValueError("unexpected certificate")

# Different pairs touching even at one vertex receive different colors.
neighbors = {i: set() for i in tiles}
for group in vertices.values():
    for i, j in combinations(group, 2):
        neighbors[i].add(j)
        neighbors[j].add(i)
forbidden = {i: set() for i in tiles}
colors = {}
usage = Counter()
while forbidden:
    i = max(forbidden, key=lambda j: (len(forbidden[j]), len(neighbors[j]), -j))
    excluded = forbidden.pop(i)
    available = [c for c in palette if c not in excluded]
    colors[i] = min(available, key=lambda c: usage[c])
    usage[colors[i]] += 1
    for j in neighbors[i]:
        if j in forbidden:
            forbidden[j].add(colors[i])

print('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 364 150"
 width="1456" height="600" role="img" aria-labelledby="title desc">
<title>840 pairs of squares in a rectangle</title>
<desc>Each pair shares a color. Black diagonal ticks mark the 34 point contacts.
The rectangle is rotated clockwise.</desc>
<g shape-rendering="crispEdges">''')
for i, squares in tiles.items():
    path = ''.join(f'M{a} {b}h{s}v{s}h-{s}Z' for a,b,s in squares)
    print(f'<path fill="{colors[i]}" d="{path}"/>')
print('</g><g fill="none" stroke="#182334" stroke-width=".27" stroke-linecap="round">')
# Draw only boundaries between different pair IDs, merging straight runs.
for vertical, width, height in [(True,364,150), (False,150,364)]:
    def owner(a,b):
        return cells.get((a,b) if vertical else (b,a))
    for a in range(1,width):
        start = None
        for b in range(height+1):
            if owner(a-1,b) != owner(a,b):
                if start is None:
                    start = b
            elif start is not None:
                cmd = f'M{a} {start}v' if vertical else f'M{start} {a}h'
                print(f'<path d="{cmd}{b-start}"/>')
                start = None
print('<rect width="364" height="150" stroke-width=".8"/>')
for a,b,d in markers:
    path = f'M{a-1} {b-d}l2 {2*d}'
    print(f'<path d="{path}" stroke="white" stroke-width="1.28"/>')
    print(f'<path d="{path}" stroke-width=".68"/>')
print('</g></svg>')
