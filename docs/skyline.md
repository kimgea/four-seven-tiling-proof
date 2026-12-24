# Segment contact requires at least 588 pairs

24 December 2026 · Computer-assisted exclusion for squares of sides 4 and 7

**Theorem.** Suppose a finite rectangle is dissected into pairs of squares, one of each size per pair, with disjoint interiors and a positive-length common segment within each pair. Offsets may vary and incidental contacts are allowed. Then the area is at least 38,220. At equality the only dimensions left by these tests, up to rotation, are 182 × 210 and 195 × 196. Neither is known here to work.

The [original question](https://math.stackexchange.com/questions/5091694/for-what-m-n-is-it-possible-to-tile-a-rectangle-with-a-union-of-2-squares-of) says touching. [Friedman's page](https://erich-friedman.github.io/mathmagic/0520.html) still listed 4 and 7 as open at recheck. I found no resolution of the segment variant in this review. This is no priority claim. The [point-contact construction](construction.md) answers a different convention.

## Reduction to widths

The [alignment proof](boundary.md#coordinates) makes the coordinates integral without a grid assumption. For W ≤ H and N pairs we have WH = 65N. Weight unit cells by i^x z^y for i and z of orders four and seven. Every square has zero sum. Factoring the rectangle sum and swapping axes gives

    (4 divides W or 7 divides H) and (7 divides W or 4 divides H).

Loop over 1 ≤ N ≤ 588 and divisors W ≤ √(65N), applying both tests. Below 588 the only candidate widths above 100 are the 19 in the [table](skyline.tsv). The same program checks widths 1 through 100 directly. For widths below 28 the repetition argument in the [boundary lemmas](boundary.md) also reduces the problem to checked widths between 28 and 54. At 588 the list is 105, 140, 182, 195. The first two are in the table.

Any finite solution can be stacked vertically forever without changing its pairs. Thus it suffices to exclude an upward half-strip at each listed width. The computation has no target height and imposes no interior seams, periodicity or panel pattern.

## Exhaustion argument

The [program](../scripts/skyline.c) stores the height of the filled portion of each unit column. In a completion, a maximal flat interval flanked on each side by a taller column or wall must refill along its floor with whole square sides. Nothing can extend sideways past either flank or down into filled cells. Therefore its leftmost vacancy has only two choices, 4 or 7, and the remaining floor length must be a sum of 4s and 7s. If any such interval fails this test the branch dies.

Finish the bottom from left to right. At later steps choose the eligible floor minimizing x + y at its left end, breaking ties by smaller x. Any completion supplies a choice at this position, so other placement orders need not be explored. All columns strictly to its left are already filled past y. Otherwise a lowest column there with height at most y would give a strictly earlier eligible floor. This also justifies reading the left portion of row y in the wall tests.

Use the [boundary lemmas](boundary.md#wall-runs). For A of side 4 and B of side 7 the bottom begins and ends with B. End runs adjacent to A have length one or at least four. Between successive A's there are two or at least five B's. Reflect the bottom if necessary to keep the lexicographically smaller word. Side walls cannot have consecutive A's. A wall A forces a synchronized row of seven A's reaching 28 units inward. Check this as the row is filled on the left and retrospectively when placing a right-wall A. The 19 widths all exceed 28.

## Local certificates for failed branches

A square becomes **sealed** when every perimeter unit lies on an outer wall or against an occupied cell. No new partner can then reach it along a segment. For each size separately, the sealed squares must inject into their currently touching opposite-size neighbors. Maintaining two injections is only a necessary test on a partial layout. It avoids committing to a final pairing.

Maintain each injection by augmenting paths whenever a demand becomes sealed. If an attempted augmentation fails, take the set D of demands visited in the failed search. Every neighbor is occupied by a distinct demand of D other than the newly added one. Thus fewer than |D| possible partners exist. This is a direct counting contradiction.

The audit independently recounts the neighbors of D from the grid. It checks that every demand has the same size, all interior perimeter cells are occupied, their recorded owners actually cover them, and the number of distinct opposite-size owners is strictly below |D|. This check uses neither the contact lists nor the matching nor the counters used to detect sealing. It aborts on disagreement. Diagonal contacts are invisible to this test, which is precisely why the result requires segments.

Induction on placements now preserves at least one branch for every hypothetical infinite tiling, up to the initial reflection. Exhaustion of a finite tree contradicts such a branch. The search aborts if it approaches the storage ceiling. An abort is never a proof.

## Reproduction and limits

Run `python3 scripts/skyline_checks.py` on Linux with GCC and Python 3.9+. The script checks the candidate list, runs a 20 × 41 positive control for sizes 4 and 5, rechecks widths 1 through 100, and compares each larger run against [the saved counts](skyline.tsv). For one width use, for example,

    ulimit -v 1048576
    ulimit -t 90
    gcc -O3 -Wall -Wextra -DAUDIT scripts/skyline.c -o /tmp/skyline-check
    timeout 89 /tmp/skyline-check 130 0 7

Height zero selects the open search. Per width the limits are 150 million calls, attempted top below 1,100, 89 wall seconds, 90 CPU seconds and 1 GiB address space. The last two table columns give the largest observed minimum column height after the floor checks and the highest attempted top. These are search diagnostics, not bounds on arbitrary partial patches.

The 19 runs visited 233,361,123 nodes and checked 40,496,739 failed augmentations. Width 128 reached 688 complete rows before the search ran out of extensions. Widths 168, 175 and 180 dominated the work. Earlier runs without reflection also exhausted widths 168 and 175. Changing the order to minimize x + 2y with `-DSLOPE=1` exhausted width 180 in 60,605,992 calls. A trial at width 182 hit the node limit and contributes no exclusion.

The audit shares the placement geometry with the search. It is an independent check of the local deficits, not a second implementation of the whole proof. The new program agrees with earlier sweeps where their exclusions overlap. No external peer review or formal verification has been performed.
