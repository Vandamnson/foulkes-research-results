# A transfer through permutations and its balanced projection

[Five-page note](output/pdf/Transfer.pdf) · [Mathematical argument](Transfer.md) · [Internal review](REVIEW.md)

Byline-free research note of 20 December 2026, developed with OpenAI Codex. The unrestricted ordinary Foulkes conjecture remains open. There is no independent certification or formal verification of this proposal.

## One candidate for all degrees

Take $a\le b$. For an input partition $x$ into $a$ blocks of $b$ letters and an output partition $y$ into $b$ blocks of $a$ letters, count the permutations preserving each block of both partitions, with weight $z$ per cycle. This defines a single equivariant matrix $K_z$ before specifying any irreducible representation.

At $z=-1$ this recovers the canonical Foulkes–Howe map up to sign. At positive $z$ it is positive definite on every square, including $(5,5)$. For arbitrary $a\le b$ it factors through an injective map followed by extraction of equal degrees. **The missing assertion is full column rank after extraction when $a<b$.** [Section 6](Transfer.md#6-a-single-weight-criterion-and-the-remaining-question) expresses this as one coefficient matrix. Full rank over the rational function field would suffice. No fixed value of $z$ is required.

The [translation calculation](Transfer.md#3-translation-and-two-forced-polynomial-factors) predicts a root at a negative rational parameter, with a lower bound on its order determined by the last row. The [forest calculation](Transfer.md#5-a-failure-of-all-forests-and-its-repair-by-cycles) shows why averaging even a collection of injective ordered transfers can fail. At $(3,5)$ two cycles suffice to repair the specific loss. The full parameter family at $z=1$ passes an independent rank check there.

## Reproduction

Use Python 3.10 or later with assertions enabled in a shell supporting pipefail. Both calculations use the standard library.

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
python3 -B obstruction.py | diff -u obstruction.txt -
python3 -B kernel.py | diff -u kernel.txt -
~~~

To rebuild the paper run the following with Python, ReportLab, the [sibling TeX template](../sparse-increments/reading_copy.py) and TeX Live with newpx. Other TeX installations may give a different checksum.

~~~sh
python3 -B reading_copy.py
~~~
