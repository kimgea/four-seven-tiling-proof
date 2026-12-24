# A rectangle dissected into 840 touching pairs of squares of sides 4 and 7

Research manuscript · 24 December 2026

**Abstract.** We construct a 150 × 364 rectangle from pairs of closed squares, one of side 4 and one of side 7. Each pair has connected union. Exactly 34 of the 840 pairs meet only at a vertex. A short encoding specifies every partner, and integer weights prove that the number 34 cannot be improved while keeping these square positions. The construction permits different offsets and incidental contacts. It leaves open both the minimum area and the existence question when every assigned contact must have positive length.

## 1. Problem and conventions

Friedman asked which coprime side lengths admit such a rectangle in [Math Magic, May 2020](https://erich-friedman.github.io/mathmagic/0520.html), and described the two squares as touching with disjoint interiors in [Mathematics Stack Exchange, 22 August 2025, edited 24 August](https://math.stackexchange.com/questions/5091694/for-what-m-n-is-it-possible-to-tile-a-rectangle-with-a-union-of-2-squares-of). At review on 24 December 2026, the former page listed 4 and 7 as the first open case. The sources report constructions for consecutive sides and sides differing by two. Neither is used below. We make no claim of priority or of author confirmation of the contact convention.

A square with coordinates (x,y,s) means [x,x+s] × [y,y+s]. All squares have pairwise disjoint interiors. A partner assignment is a bijection from small squares to large squares, each assigned pair having nonempty intersection. A contact at a single point suffices for connectedness of the closed union. Its interior need not be connected. No congruence between unions is imposed.

**Theorem 1.** Such a tiling exists for sides 4 and 7.

## 2. Dissection

Read digits as side lengths. In a vertical column of height 28, digit 4 gives seven small squares, digit 7 gives four large squares. In a horizontal row of width 28 use the same rule with axes interchanged. Start all columns at the base of their slab and all rows at the left edge of their panel.

* Partition [0,150] horizontally at x = 47, 75, 103 to form four vertical panels.
* In the leftmost panel use thirteen slabs of height 28 numbered from 1 at the bottom. The columns from left to right read **74774774** on odd slabs and **74747747** on even slabs. Reflect the leftmost panel in x = 75 to obtain the rightmost.
* In each middle panel use nineteen blocks numbered from 1 at the bottom. The successive rows from bottom to top within a block read **747**, except for blocks **6 and 17** in the left middle panel and **3 and 14** in the right middle panel. These four blocks read **74747**.

Both column words sum to 47. Both middle heights equal 17·18 + 2·29 = 364 = 13·28. Since both sides divide 28, the rules partition the panels exactly. Each outer panel has 13·21 = 273 small and 13·20 = 260 large squares. Each inner panel has 17·7 + 2·14 = 147 small and 17·8 + 2·12 = 160 large squares. The opposite surpluses of 13 cancel. Thus each size occurs 840 times and 840·65 = 54,600 = 150·364.

The freedom to change column order at multiples of 28 matters. For instance x = 25 is a cut in the first slab but crosses a large square in the second. The two middle panels have staggered tall blocks. Four pairs cross x = 75. These details explain where the layout differs from a tiling by independent straight columns.

[Vector figure](plate.svg) · [Interactive figure](tiling.html). The vector figure uses the coordinates of this note. Each line joins a small square's center to its partner's center via the midpoint of their intersection. A diamond denotes a point contact. The interactive version rotates the rectangle clockwise.

## 3. Matching certificate and proof of Theorem 1

Sort the small squares by increasing y, breaking ties by increasing x. For each one, list **all** touching large squares in the same order, retaining even those selected before. Start indexing each list at **zero**. The following twenty lines of 42 digits select partners in order. For example, the first small square starts at (7,0) and selects the large square at (0,0).

<!-- ranks -->
```
000100111211111111212101000001001122110022
001122110022112111112121010220011211010111
110003002102101001210011001111230322130331
021301123013312112201111300102111210220121
210101111120222111113001222112120201020112
101031101110322031010012001100232322122101
303131111113312212332210231111102200221111
112121010111001123222213222121320211331111
121210103201110111032203001100232222011111
212101001311212312221210210101101211111112
121010022101011012222101111012232121111121
210102011011111111030003001100230011111212
101000221310212111021100010101101111112121
010010020101001010220100211112020101001210
031112010101111111021303103030300100001111
302303221312312110333010100110103011011111
211010220301011012101011021030222002001112
110302000201110111120213131111120322030011
002323221223310111112121010022003332002301
001032002301101001111121210101321022011111
```

Here is a complete finite check using only integers. Write A and B for the two ordered lists of lower-left coordinates from Section 2. For A[i] = (x,y) and B[j] = (u,v), set

    h = min(x+4,u+7) − max(x,u)
    k = min(y+4,v+7) − max(y,v).

The contact test is min(h,k) = 0. Indeed the two closed intervals in each projection must intersect and at least one intersection must have length zero. The contact length is max(h,k). Apply the following pseudocode to the printed digits, omitting line breaks.

    used = empty set
    histogram = [0,0,0,0,0]
    for i = 0,...,839:
        C = [(j,max(h,k)) for j = 0,...,839 with min(h,k) = 0]
        (j,length) = C[digit[i]]
        require j is absent from used
        add j to used
        histogram[length] += 1

The 840 lists contain 2,768 entries in total. Every index exists. The set has size 840, and the histogram in order of lengths 0 through 4 is **(34, 79, 124, 172, 431)**. Hence each large square occurs once, and every assigned pair touches. Together with the exact dissection this proves Theorem 1 by a finite certificate. Translation by multiples of 150 and 364 also tiles a quadrant.

The [executable transcription](../scripts/read_note.py) checks the printed certificate directly. The [expanded coordinates](pairs.txt) use the order of small squares, with one-based IDs followed by x y u v. A [second check](../scripts/verify.py) needs only those coordinates. It marks unit cells and tests center distances, independently of the dissection rules. Neither proof check needs the discovery search.

## 4. Why changing partners alone cannot remove the point contacts

**Proposition 2.** With exactly the square positions of Section 2, the minimum number of point contacts over perfect matchings is 34.

For a quick obstruction to zero, the bottom-left 18 × 28 block contains eight large and seven small squares. Its right neighbor is a column of large squares. Across its top the same widths 7,4,7 repeat. Consequently none of those eight large squares can use a small square outside the block by a positive-length contact.

For the sharp bound label each small square by p and each large square by q. For a possible contact let c = 1 at a point and 0 on a segment. The [integer certificate](weights.txt) gives ID, p for the small square of that ID and q for the large square paired with it in Section 3. The large square's ID here comes from the printed matching, not its position in the sorted list B.

Check p + q ≤ c on **every** touching small-large combination. The [audit](../scripts/audit.py) checks all 2,768 inequalities, including 252 point contacts. The small labels sum to −1,136 and the large labels to 1,170. Summing the inequalities along *any* perfect matching counts each label exactly once. Thus every matching has at least −1,136 + 1,170 = 34 point contacts. Section 3 attains this bound. This proof uses only the inequalities and the sums. It does not require optimality of any algorithm, or imply a lower bound of 34 on other dissections.

To regenerate the labels without the data files, use the printed matching to index both sets of squares. Write c(i,j) for the cost on a contact. Start all p at zero. In each round compute

    q[j] = c(j,j) − p[j]
    new_p[i] = min over contacts (i,j) of c(i,j) − q[j].

Replace p simultaneously by new_p. After 38 updates the next round leaves p unchanged. At that point the minimum formula gives every required inequality. The diagonal formula gives equality on all assigned pairs. The [audit](../scripts/audit.py) regenerates the labels with `--weights`.

## 5. Scope

The minimum area under point contact remains undetermined here. The [supplement](skyline.md) proves a lower bound of 588 pairs if every assigned contact must have positive length. That computation is independent of Theorem 1 and Proposition 2.
