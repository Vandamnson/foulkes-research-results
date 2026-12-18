# A growing block of wide rows in ordinary Foulkes multiplicities

Local research draft for independent review, 16 December 2026, developed with OpenAI Codex. Blank byline. No priority claim, independent review or formal verification. The unrestricted ordinary conjecture remains open in this investigation.

Read [the twelve-page paper](output/pdf/Fixed-block.pdf) or [the editable proof](Block.md). The argument for $k\ge3$ is self-contained apart from standard representation theory. The bundle also includes [the companion three-site paper for two wide rows](../three-sites/output/pdf/Three-sites.pdf), its tests and its earlier dependencies.

## Result and scope

For integers $k\ge3$ put $L=(10^7 k^4)^k$. For $b\ge a\ge(2L)^{100k}$ the draft gives the ordinary comparison provided that
\[
 \lambda_2\le(1+2k/(L+1))a,\qquad
 \lambda_{k+1}-\lambda_{k+2}\ge(1-9/(1000k))a .
\]
There is no additional height condition. This includes fixed $k$ with the $k$ rows below the first of lengths $a+o(a)$ and the next row of length $o(a)$. Section 9 also allows $k^2\log(k+1)=o(\log a)$ under the row conditions there. Its strict examples have nonzero source and a gap larger than every fixed power eventually, even at height $a$. The sufficient threshold already has 8,108 digits when $k=3$. Two of the finite calculations below use a different sufficient test in Section 3 that has no large threshold. The proof does not cover arbitrary intermediate widths below the block.

## Suggested audit

1. Check the direction of the branching bounds in (2) and (3). The last-site test is on translation-invariant extensions. The coefficient extraction in (3) retains the scalar variables at all $k-1$ sites used in the shear.
2. In Section 3 the projective orbit condition furnishes a symmetric factor of the required weight. Tensor adjunction, the single determinant denominator of each corrected minor, and the leading term on centered sites are separate steps. The finite example uses the weaker exact positivity test and adds different free scalar shapes.
3. In (7) balance each exterior power separately. Their frames need not be nested. The Cartan product in an auxiliary polynomial ring joins the separate highest vectors without assuming compatible flags. In (9) the count of boxes of each type is known before changing scalar labels.
4. The constants depend on fixed $k$, then fixed $L$. Increasing $L$ increases the number of low counts but leaves a polynomial loss in $a$. A single high assignment works for every count list. The distinct odd degrees used at the end are above $R$, and hence separate from high even degrees and from all low degrees.
5. The upper bound in (13) is on a highest weight. The Cartan component keeps the selected multiplicities. Check that taking the whole scalar-stable space of high sites preserves the claimed lower bound in the $Y$ representation.
6. For growing $k$, use the bounds on the accumulated dimension losses in Section 8. The pivot minor alone receives the extra power $F$. Thus the expense of clearing denominators is at most $u+1$, independent of the number of other minors.

## Exact reproduction

Extract the complete archive and work in ordinary-centered/fixed-block using Python 3.10 or newer with assertions enabled.

~~~sh
python3 -B reproduce.py --previous
~~~

The local replay without the option checks all hashes and compares the five records byte for byte. The option runs the companion and earlier suites as well. Allow several minutes, especially for the full-height ordinary example. The checks use only the standard library. Rebuilding the reading copy with reading_copy.py also requires ReportLab and TeX Live. package.py refreshes the manifest and archive.

| Record | Content |
|---|---|
| [Uniform cutoffs](uniform.txt) | Explicit choices for 48 ranks, 18 tests of large parameters starting at the exact threshold, and 72 tests of the row gap including rounding and parity. |
| [Balancing](balance.txt) | The exact finite check for (6), 50,317 partial homogeneous pieces in ranks 3 to 12, exact Fourier orthogonality, and 41 rectangular Schur character calculations using Jacobi–Trudi and the Weyl denominator. The last test uses the traceless Casimir bound for a balanced wedge. On the wedge, cross terms in the expectation subtract squared matrix entries after the trace term vanishes. |
| [Block recovery](recovery_block.txt) | 64 nonzero recoveries in ranks 3 to 6, including 32 with an extra pivot power,, with two free sites and $Y$ shape $(2,2)$. The code groups identical pivot orders by symmetry. It checks 28,474 permuted exterior lines, 409,110 evaluations of the quadratic degree separator and centered character positivity for 91 shapes. |
| [Dimensions](coefficients.txt) | Five small ordinary comparisons with nonempty tail, including $(7,8)$ at full height with five wide rows, and six tests of the additive lower bound. At $(19,20)$ the finite certificate falls short. At $(21,22)$ it gives a positive lower bound. |
| [Adjacent pairs](adjacent.txt) | Full monomial multiset counts with Weyl alternation for $(27,28)$ in three letters and $(21,22)$ in four. Fields packed in an integer use enough bits for the full dimension before alternation. This independently checks the actual ordinary gaps. |

These checks test specific ingredients. No finite list of these examples verifies the general theorem.
