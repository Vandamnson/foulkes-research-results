# Interpolation on permutation orbits and the Foulkes comparison

[14-page draft](output/pdf/Slot-interpolation.pdf) · [Review notes](Review.md) · [Source](main.tex) · [Exact checks](check.py) · [Recorded results](checks.txt)

13 December 2026. This byline-free research draft was developed with OpenAI Codex. The proof awaits independent mathematical review, a priority assessment and formal verification. The ordinary conjecture remains open in this work.

## Result under review

Let $1\le a<b$, $k=b-a$, and let $\lambda$ be a partition of $ab$ with at most $a$ rows. Write $N_b(\lambda)=\sum_i\min(\lambda_i,b)$ for the number of boxes in the first $b$ columns. Work over the complex numbers.

- **Theorem A, pages 1 and 10.** The proposed comparison holds for all sufficiently large $b$ if $kN_b(\lambda)\ge b^2\exp(C\sqrt{\log b})$ for an absolute $C$. The proof gives the lower bound $\exp(kN_b(\lambda)/(4b))\dim\mathbf S_\lambda(\mathbb C^a)$ for the target multiplicity. The ordered source multiplicity is at most the dimension factor. The constants are extremely conservative. The displayed choices give $C=21\,000\,158$, with no practical cutoff asserted.
- **Theorem B, pages 2 and 10.** At a polynomial height cutoff $h=\lceil b^\alpha\rceil\le\min(a,k)$ one can instead require $kE_h\ge C_\alpha b^2(\log b)^2$. Here $E_h$ counts the boxes of the first $b$ columns whose height reaches $h$. This is useful well below full height and with a sublinear gap.
- **Theorem C, pages 12 and 13.** If $a\ge cb$ and $k\ge b^\beta$ for fixed $0<c,\beta<1$, the untested fraction among shapes with positive source multiplicity is at most $\exp(-\Omega(b))$. Both their fraction of all source copies and their fraction of the source dimension at $\dim V=a$ are at most $\exp(-\Omega(b^2))$. This statement counts all shapes left undecided by Theorem A, including any settled by other methods.

The proofs concern the ordinary comparison. They use no conjectural rank assertion about the canonical map. At a fixed ratio greater than one, any sufficiently large counterexample would have all but $b^{1+o(1)}$ boxes in $b^{o(1)}$ rows. For a fixed gap, Theorem A is vacuous.

## How to check the argument

Start at Lemma 2.1. The interpolating matrix is square of size $b!$ and is inverted over a rational function field. A single sparse specialization proves its determinant is nonzero. Each product must have exactly the same degree in every corresponding slot across all rows of the matrix. Sections 3 through 7 enforce this while preserving the zero pattern. Section 8 pays the dimension costs of all selected columns.

The earlier tall-columns draft used one coefficient per graph and an estimate for the span of many products. The present argument has no dependence on those probabilistic flag estimates. It uses a single sparse matrix witness, relabeling, integral flow and complementary minors.

## Reproduction

Use Python 3.10 or newer with assertions enabled. The diagnostic script uses only the standard library. A full TeX Live installation is sufficient to rebuild the manuscript using the supplied vector graphics. Regenerating those graphics with the optional diagram.py requires ReportLab.

~~~sh
shasum -a 256 -c SHA256SUMS
python3 -B check.py > reproduced.txt
diff -u checks.txt reproduced.txt
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
~~~

The 18-slot experiment uses a fixed random seed. It checks the stated properties by enumeration and flow after sampling. The exact six-slot certificate uses a specified integer recurrence and no library randomness.

## What the calculations establish

1. On six slots, all 720 permutations are tested directly on the sparse matrix and on its reverse cofactor matrix. Each test has exactly the identity survivor. The same nine factors produce a rank-16 family of symmetrized polynomials of type $(12,8,6,4)$. The determinant is computed over the integers by fraction-free elimination, then reduced modulo $1\,000\,003$. Independent weight enumeration and Weyl alternation give multiplicities 10 and 23.
2. On 18 slots, seven row supports give 244,536 systems of distinct representatives. A list of 4,500 tests of sizes seven to nine is checked against every nonempty set of size at most seven. The seven supports are exactly the inclusion-minimal hitting sets in this range. A flow adds 5,401 tests and produces final slot counts 4,550 and 4,551. The example tests the mechanism outside the asymptotic size bounds.
3. Across 950 partitions for $(a,b)=(3,5),(4,7),(5,6)$, the script checks the Weyl dimension inequalities and the matrix Cauchy identity. It also checks the positive source examples used in Theorem C at these sizes.

No small enumeration certifies the asymptotic claims.
