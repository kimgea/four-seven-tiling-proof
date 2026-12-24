"""Offline reproduction of the 588-pair bound. Run with Python 3 on Linux."""
import csv
from math import isqrt
from pathlib import Path
import re
import resource
import subprocess
import tempfile

root = Path(__file__).resolve().parents[1]


def limits():
    for key, limit in [(resource.RLIMIT_CPU, 90), (resource.RLIMIT_AS, 1 << 30)]:
        resource.setrlimit(key, (limit, limit))


def run(*args):
    return subprocess.run(args, check=True, cwd=root, timeout=89,
                          preexec_fn=limits, text=True, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE)


def candidates():
    for n in range(1, 589):
        area = 65 * n
        for w in range(1, isqrt(area) + 1):
            h, rem = divmod(area, w)
            if rem or (w % 4 and h % 7) or (w % 7 and h % 4):
                continue
            yield n, w, h


with (root / "docs/skyline.tsv").open() as f:
    rows = csv.reader(f, delimiter="\t")
    next(rows)
    expected = {w: stats for w, *stats in (map(int, row) for row in rows)}

needed = {w for n, w, h in candidates() if n < 588 and w > 100}
remaining = [(n, w, h) for n, w, h in candidates() if w > 100 and w not in expected]
if needed != set(expected) or remaining != [(588, 182, 210), (588, 195, 196)]:
    raise ValueError("candidate enumeration disagrees with the table")

with tempfile.TemporaryDirectory() as tmp:
    exe = str(Path(tmp) / "skyline")
    run("gcc", "-Wall", "-Wextra", "-O3", "-DAUDIT", "scripts/skyline.c", "-o", exe)
    control = run(exe, "20", "41", "5")
    if "20x41 YES" not in control.stderr or len(control.stdout.splitlines()) != 40:
        raise ValueError("4–5 positive control failed")
    for w in [*range(1, 101), *sorted(needed)]:
        result = run(exe, str(w), "0", "7")
        match = re.fullmatch(r"Hall checks (\d+) (\d+)x0 NO nodes (\d+) peak (\d+) highest (\d+)\n",
                             result.stderr)
        if not match or result.stdout:
            raise ValueError(result)
        checks, width, nodes, peak, highest = map(int, match.groups())
        if width != w or (w > 100 and expected[w] != [nodes, checks, peak, highest]):
            raise ValueError(result)
        if w >= 100:
            print(result.stderr.strip(), flush=True)
print("Remaining candidates through 588 pairs", remaining)
