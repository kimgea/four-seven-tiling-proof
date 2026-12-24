# Boundary lemmas for the segment-only search

Consider any finite solution and stack translated copies vertically. This preserves the matching, so it is enough to rule out extensions of the resulting half-strip. We use the finite rectangle for the local arguments below, extending it by translation if more depth is required. Widths below 28 can first be repeated horizontally to a width between 28 and 54. The [search](skyline.md) checks every width in this interval.

## Coordinates

A generic segment from the interior of a square to the outer boundary misses every vertex and crosses edges transversely. Successive squares share segments and hence have the same orientation modulo a quarter turn. The last one aligns with the boundary. A horizontal slice from the left wall to the left edge of any square, taken away from vertices, has length a sum of 4s and 7s. The analogous vertical slice establishes integral heights. Thus integer coordinates lose no finite solutions.

## Wall runs

Write A for side 4 and B for side 7. Consider a maximal run of k bottom A's. Its ends meet walls or B's reaching height 7, so at height 4 the gap must refill with whole squares. If there are b new B's and a new A's then

    4k = 4a + 7b,     k ≤ b + 2 ≤ 4k/7 + 2.

The inequality counts possible partners above and on the two flanks. Thus k ≤ 4 and b is a multiple of four, forcing b = 0 and k ≤ 2. Every bottom A needs a flanking B. A corner A would need a B next to it on both incident walls, by applying the same argument after rotation. These B's would overlap. Hence corners are B.

Along vertical lines just outside a bottom run, the first square is B. No subsequent square can end at a multiple of four below 28, since a sum of 4s and 7s divisible by four and containing a 7 requires at least four 7s. Thus every four units the gap of width 4 or 8 refills with A's through height 28. Each bottom A forces seven vertically aligned A's. Rotation gives the corresponding horizontal rows on the side walls.

Two adjacent A columns are impossible. The first five A's of the outer column can only reach B's on one side, at most three by height 20. With one B column between two A columns the first ten A's can reach at most nine B's on three lines. A gap of three B's refills at height 7 only with B's, stranding the middle bottom B. An end run of two or three B's before the first A similarly strands the corner B.

## Excluding four intervening B's

Suppose four consecutive bottom B's lie between A columns. In the 28-wide gap every row starting below height 28 is either seven A's or four B's. The two flanks are filled by A's through height 28.

1. At height 7 the row is A, or the middle bottom B's lack partners.
2. At 11 it is B. Otherwise fourteen A's would have at most eight partners above and below.
3. At 18 it is B. Otherwise fourteen A's at heights 7 and 18 would have at most twelve partners at heights 0, 11 and 22.

The seven A's at 7 consume seven of the eight B's at 0 and 11. The first six A's of each flanking column reach height 24. On each exterior flank at most four B's can reach this interval, so at least four partners are required inside. Only one B remains from the first two B rows, and at most two ends of the row at 18 can help. This contradiction completes the proof.

Consequently a wall containing A has end runs of one or at least four B's. Every internal B run has length two or at least five. The search imposes these run restrictions on the bottom and the forced A rows on the sides.
