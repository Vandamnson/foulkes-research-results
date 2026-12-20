# Successive corrections at the Foulkes square

[Nine-page paper](output/pdf/Successive.pdf) · [Proof](Successive.md) · [Internal review](REVIEW.md) · [Earlier test](../square-correction/Correction.md)

Research draft of 20 December 2026 developed with OpenAI Codex. The byline is blank for review. Independent review and Lean verification are pending. The unrestricted ordinary Foulkes conjecture remains open in this work.

## Why recompute after a partial success

Fix the smaller degree $a$. A correction that matches one irreducible copy in the square kernel compares the products of that copy at every larger degree. We can remove the matched products on both sides and ask for a new correction in the resulting quotient. That new correction may have no lift to the original spaces.

* [Theorem 1](Successive.md#2-comparing-one-summand-at-a-time) gives the successive comparison using only degrees $a$ and $a+1$. The selections need not agree on the two sides.
* [Theorem 2](Successive.md#3-a-common-flag-for-every-correction) shows what a failure at any gap would require. On a nonzero remaining submodule the allowed matrices must all be strictly upper triangular in the same basis on each multiplicity space. At gap one all the matrices must be zero. A cycle of corrections gives a finite recursion, even if each correction is nilpotent.
* [Theorem 3](Successive.md#4-what-must-occur-on-distinct-labels) gives the exact dual system. Every extraction must stay in the selected remainder. For some pair of isomorphic remainders, restrictions of the dual solutions must produce every equivariant map between them.
* [Theorem 4](Successive.md#5-the-same-later-partition-must-supply-the-obstruction) retains the failing partition throughout this last requirement. [Proposition 5](Successive.md#6-a-projection-from-two-vectors) produces the earlier orthogonal projector from a pair of vectors with only one shared nonzero coordinate in a prescribed decomposition.
* [Proposition 6](Successive.md#7-a-model-requiring-many-successive-corrections) gives a separate family where the number of necessary rounds is arbitrarily large. In one example all equivariant module maps to the original target together reach 35 of 140 generators. Recomputing after each quotient reaches all 140 in four rounds.

A proof that the Foulkes modules always admit a successful sequence, or an exclusion of the necessary obstruction, would settle the ordinary comparison. The family in Proposition 6 demonstrates the distinction between the tests in an abstract setting.

## Reproduction

Keep the adjacent folders in this repository. The programs use Python 3.10 or later with assertions enabled and the standard library. The shared [partition routines](../square-correction/incidence.py) and [exact elimination](../square-correction/eliminate.py) come from the preceding paper. Run here in Bash or Zsh.

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in quotients chain flags
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Program | Record | Scope |
| --- | --- | --- |
| [Quotients](quotients.py) | [Output](quotients.txt) | Actual square and marked kernels at orders two and three, then all nonzero remainders for a modified image |
| [Successive corrections](chain.py) | [Output](chain.txt) | Sign symmetry, linear relations, products through vanishing and all degree-one exchange equations in the model |
| [Flags](flags.py) | [Output](flags.txt) | Sharpness in linear algebra, common flags, two-vector projections and a nilpotent pencil with a nonnilpotent product |

The [PDF builder](reading_copy.py) uses the [shared header](../sparse-increments/reading_copy.py). Run it with Python, ReportLab and TeX Live to rebuild the paper. The PDF hash can depend on the installation.
