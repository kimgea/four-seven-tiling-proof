"""Independently audit the paper, layout, matching and minimum corner count."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys

DOCS = Path(__file__).resolve().parents[1] / "docs"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def contacts(rows):
    """All A-B contacts, measured by intersecting closed intervals."""
    graph = []
    for x, y, _, _ in rows:
        row = {}
        for j, (_, _, u, v) in enumerate(rows):
            dx = min(x+4, u+7) - max(x, u)
            dy = min(y+4, v+7) - max(y, v)
            if min(dx, dy) == 0:
                row[j] = dx + dy
        graph.append(row)
    return graph


def geometry(rows):
    tiles = [(x,y,4) for x,y,_,_ in rows] + [(u,v,7) for _,_,u,v in rows]
    require(len(rows) == 840, "wrong pair count")
    require(all(0 <= x <= 150-s and 0 <= y <= 364-s for x,y,s in tiles), "bounds")
    for (x,y,s),(u,v,t) in combinations(tiles, 2):
        require(x+s <= u or u+t <= x or y+s <= v or v+t <= y, "overlap")
    require(sum(s*s for _,_,s in tiles) == 150*364, "area")
    require([(y,x) for x,y,_,_ in rows] == sorted((y,x) for x,y,_,_ in rows),
            "expected order by small square, y then x")


def weights(graph):
    """Find integer labels. Soundness rests on check_weights below."""
    p = [0]*len(graph)
    for _ in graph:
        q = [int(row[i] == 0)-p[i] for i,row in enumerate(graph)]
        new = [min(int(d == 0)-q[j] for j,d in row.items()) for row in graph]
        if p == new:
            return list(zip(p,q))
        p = new
    raise ValueError("no stable weights found")


def check_weights(graph, labels):
    require(len(labels) == len(graph), "missing labels")
    for i,row in enumerate(graph):
        for j,d in row.items():
            require(labels[i][0]+labels[j][1] <= int(d == 0), f"weight at {i+1},{j+1}")
    require(sum(a+b for a,b in labels) == 34, "weight sum")


def ranks(rows, graph):
    # One digit per small square. Candidates include already assigned squares.
    key = lambda j: (rows[j][3], rows[j][2])
    return ''.join(str(sorted(row, key=key).index(i)) for i,row in enumerate(graph))


def main():
    data = (DOCS / "pairs.txt").read_text()
    records = [list(map(int,l.split())) for l in data.splitlines()]
    require([r[0] for r in records] == list(range(1,841)), "IDs")
    rows = [r[1:] for r in records]
    geometry(rows)
    graph = contacts(rows)
    lengths = Counter(row.get(i) for i,row in enumerate(graph))
    require(lengths == {0:34,1:79,2:124,3:172,4:431}, "contact lengths")
    if sys.argv[1:] == ["--weights"]:
        for i,(a,b) in enumerate(weights(graph),1):
            print(i,a,b)
        return
    if sys.argv[1:] == ["--ranks"]:
        digits = ranks(rows,graph)
        for i in range(0,len(digits),42):
            print(digits[i:i+42])
        return
    require(len(sys.argv)==1, "usage: audit.py [--weights|--ranks]")
    labels = [tuple(map(int,l.split())) for l in (DOCS/"weights.txt").read_text().splitlines()]
    require([i for i,a,b in labels] == list(range(1,841)), "weight IDs")
    check_weights(graph, [(a,b) for i,a,b in labels])
    viewer = (DOCS/"tiling.html").read_text().split('id="data">\n')[1].split('</script>')[0]
    require(data == viewer, "viewer and certificate differ")
    paper = (DOCS/"construction.md").read_text()
    digits = paper.split('<!-- ranks -->')[1].split('```')[1]
    require(''.join(digits.split()) == ranks(rows,graph), "paper and matching differ")
    print("Checked 1410360 square pairs, area 54600, matching, viewer and paper.")
    print("Checked",sum(map(len,graph)),"weight inequalities. Fixed-layout minimum: 34.")


if __name__ == "__main__":
    main()
