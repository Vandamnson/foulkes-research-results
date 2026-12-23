# A repeated binary root and the ordinary Foulkes comparison

Research draft of 23 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending.

The [proof](Veronese.md) concerns characteristic zero and $b>a$. Write $\lambda=(A,B,\nu)\vdash ab$, $L=\ell(\lambda)$, $q=\lambda_3$, $p=|\nu|$. Let $z$ count parts of $\nu$ equal to $q$ and let $f$ count parts equal to one. For $4\le L\le a$ and $q\ge2$, the proposed finite criterion is
$$
 \begin{gathered}
       2B\le L(L-2q),\\
       2B\le z(z+1)\qquad\text{or}\qquad p+q-1-z<2(L-1)+f .
 \end{gathered}
$$
Under the first line and either alternative on the second line, the conclusion is
$$
              [s_\lambda] h_a[h_b]\le [s_\lambda] h_b[h_a].
$$
The criterion has no bound on $b-L$. For every fixed $0<\delta<1$ and $\epsilon>0$, [Corollary 2](Veronese.md#1-statement) also gives the comparison for all sufficiently large $a$ if $q\le(1-\delta)a$ and $z\ge(1+\epsilon)\sqrt{2B}$. This application uses earlier asymptotic drafts and gives no numerical onset.

The [graded action](Veronese.md#5-the-graded-action-on-higher-shear-cohomology) reduces the possible errors to binary forms $x^n W$. A [filtration of the divisor incidence](Veronese.md#6-divisors-of-a-form-with-a-repeated-root) retains the multiplicities of repeated roots. Two [growing families](Veronese.md#8-examples-and-limits-of-the-argument) have positive source and fall outside the finite test of [the preceding draft](../binary-diagonal/Diagonal.md#1-the-comparison). A separate calculation at $(8,11)$ shows why termwise positivity breaks down at an excluded endpoint. The [internal review](REVIEW.md) describes the dependencies and remaining gap. The full ordinary conjecture remains open.

## Reproduction

Keep the neighboring directories of the repository in place. Use Python 3.10 or later with assertions enabled. The five scripts use only the standard library and project code. In this directory run

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in examples splitting estimates shuffles family
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Check | Evidence |
| --- | --- |
| [Ordinary multiplicities](examples.py) · [output](examples.txt) | Match both multiplicities at 339 inputs by direct transposed extraction and by binary terms using reference width two or three. Check the common-root expansions and positivity in the required interval. All 279 positive sources lie outside the preceding finite criterion. |
| [Divisor incidence](splitting.py) · [output](splitting.txt) | Match 7,170 equivariant Euler characters from the divisor Koszul complex and the word filtration. Among the word terms, 11,684 are killed by the residual divisor twist and 3,030 nonzero terms use negative line degrees. |
| [Weight estimates](estimates.py) · [output](estimates.txt) | Test the two diagonal estimates, 282,585 endpoints of the word inequalities including negative degrees, and 86,138 exterior costs. |
| [Shuffles](shuffles.py) · [output](shuffles.txt) | Check 2,081 higher cohomology indices, including zero-site cases. Compute 287 pairs of full highest multiplicities in consecutive degrees and the negative intermediate contribution at $(8,11)$. |
| [Growing families](family.py) · [output](family.txt) | Check both sets of parameters for every $128\le N\le1024$. At four smaller sizes evaluate the second determinant construction by two formulas, test row shears, permutations, site degrees and the full torus weight. |

The scripts reuse [binary character arithmetic](../common-roots/cluster.py), [divisor characters](../binary-diagonal/diagonal.py), [mixed extraction](../binary-diagonal/layers.py) and [ordinary extraction](../binary-diagonal/endpoints.py). The checks have finite scope. The proofs of the graded action, exact filtration and general inequalities are in the draft.
