# Tiling a rectangle with touching squares of sides 4 and 7

**A 150 × 364 rectangle can be tiled by 840 pairs if a shared vertex counts as touching.** Each pair contains a 4 × 4 square and a 7 × 7 square. Exactly 806 pairs share a segment and 34 meet at a point.

[Read the paper (PDF)](paper.pdf) · [Read the text version](docs/construction.md) · [Original technical figure](docs/plate.svg)

![Landscape view of 840 colored pairs with diagonal marks at the 34 corner contacts](docs/mosaic.svg)

[Enlarge the color figure](docs/mosaic.svg). As in [Friedman’s examples](https://erich-friedman.github.io/mathmagic/0520.html), each pair shares a color and its internal dividing line is hidden. A short diagonal mark identifies the two squares paired at a corner. The rectangle is rotated clockwise.

| Question | Result | Evidence |
|---|---|---|
| Does a rectangle exist if a single point suffices? | Yes | [840 pairs of coordinates](docs/pairs.txt) |
| Could a different pairing of these same squares use fewer point contacts? | No. The minimum is 34. | [Integer weights](docs/weights.txt) |
| What if every pair must share a segment? | Any solution needs at least 588 pairs. Existence remains unresolved here. | [Computer-assisted proof](docs/skyline.md) |

Square interiors are disjoint. Relative offsets can vary between pairs. Contacts between different pairs are allowed. The construction gives an upper bound on size under the first convention. It does not establish the smallest possible rectangle.

## Check the construction

From the extracted directory, run the standalone verifier with Python 3.9 or newer. It uses only the standard library.

    python3 scripts/verify.py docs/pairs.txt

Expected output

    150 x 364 verified. All 54600 cells covered once. 806 edge + 34 corner pairs.

Each line of [pairs.txt](docs/pairs.txt) gives `id x y u v`. The lower-left corners of the small and large squares are (x,y) and (u,v), respectively. Each line of [weights.txt](docs/weights.txt) gives `id p q`, assigning a weight to each square in the corresponding pair. IDs start at 1.

Open [tiling.html](docs/tiling.html) locally to explore individual pairs and highlight point contacts. The viewer rotates the rectangle for a landscape display. The [plate](docs/plate.svg) keeps the original coordinates.

## Reproduce the proofs

* `bash scripts/reproduce.sh` decodes the printed certificate, rebuilds the matching, checks all 2,768 possible contacts, regenerates the weights and vector plate, and tests damaged certificates. It needs Python, Bash and standard Linux utilities. The optional `--search` flag also reruns the construction search with GCC and GNU timeout.
* `python3 scripts/skyline_checks.py` independently runs the segment-only investigation on Linux with GCC. Allow several minutes. Each width has its own 89-second wall limit and 1 GiB address-space limit. A timeout is inconclusive. See the [boundary lemmas](docs/boundary.md) and [reference counts](docs/skyline.tsv).
* `python3 scripts/typeset.py` rebuilds the paper with Cairo, cairocffi, Liberation Serif, Liberation Sans and DejaVu Sans Mono. These are optional for verification.
* `sha256sum -c SHA256SUMS` checks the distributed files before any local regeneration.

The proofs use finite certificates and computer-assisted exhaustion. They have not been externally peer reviewed. The [original problem](https://erich-friedman.github.io/mathmagic/0520.html) and [discussion of touching](https://math.stackexchange.com/questions/5091694/) motivate the two conventions. No priority claim is made.

## Attribution and reuse

Published by [kimgea](https://github.com/kimgea). OpenAI Codex assisted with the mathematical investigation, search programs, verification, figures and manuscript. Independent checks and corrections are welcome.

The code in `scripts/` and the viewer code in `docs/tiling.html` are available under the [MIT License](LICENSE). The manuscript, documentation, figures and accompanying data are available under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). Please credit kimgea and link to [this repository](https://github.com/kimgea/four-seven-tiling-proof).
