"""Transcribe Sections 2 and 3 without importing any construction or search code."""
from pathlib import Path
import sys


def decode(note):
    digits = ''.join(note.split("<!-- ranks -->")[1].split("```")[1].split())
    if len(digits) != 840:
        raise ValueError("wrong number of partner digits")
    squares = {4: [], 7: []}
    for bottom in range(0,364,28):
        x = 0
        for s in map(int, "74774774" if bottom % 56 == 0 else "74747747"):
            for y in range(bottom,bottom+28,s):
                squares[s].extend([(y,x),(y,150-x-s)])
            x += s
        if x != 47:
            raise ValueError("outer slab width")
    for x, exceptions in [(47,(6,17)),(75,(3,14))]:
        y = 0
        for n in range(1,20):
            for s in map(int, "74747" if n in exceptions else "747"):
                squares[s].extend((y,u) for u in range(x,x+28,s))
                y += s
        if y != 364:
            raise ValueError("inner height")

    small, large = sorted(squares[4]), sorted(squares[7])
    if len(small) != 840 or len(large) != 840:
        raise ValueError("counts")
    used = set()
    counts = [0]*5
    contacts = 0
    for i,(y,x) in enumerate(small):
        candidates = []
        for j,(v,u) in enumerate(large):
            h = min(x+4,u+7) - max(x,u)
            k = min(y+4,v+7) - max(y,v)
            if min(h,k) == 0:
                candidates.append((j,max(h,k)))
        contacts += len(candidates)
        j,length = candidates[int(digits[i])]
        if j in used:
            raise ValueError(f"large square used twice at pair {i+1}")
        used.add(j)
        counts[length] += 1
        v,u = large[j]
        yield i+1,x,y,u,v
    if (len(used),contacts,counts) != (840,2768,[34,79,124,172,431]):
        raise ValueError("inconsistent totals")


if __name__ == "__main__":
    note = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/"docs/construction.md"
    for row in decode(note.read_text()):
        print(*row)
