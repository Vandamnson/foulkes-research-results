# Testing a determinant lift on two equal arguments

[Proof and application](Proof.md) · [Three directions](Proof.md#3-three-directions) · [Two binary slots](Proof.md#7-two-binary-slots) · [Near-square obstruction](Proof.md#9-how-many-derivatives-can-a-repeated-argument-miss) · [Detection away from the diagonal](Proof.md#10-detecting-the-near-square-vectors-off-the-diagonal) · [Internal review](REVIEW.md)

Research draft of 24 December 2026, developed with OpenAI Codex. Independent review and formal verification are pending. The unrestricted characteristic-zero Foulkes conjecture remains open in this project.

Let $a\ge6$ be even, $b=a+1$, $\lambda\vdash ab$ with $a$ rows and $\lambda_a=1$. Delete the complete column and count the remaining boxes below row two, giving $p=\sum_{i\ge3}(\lambda_i-1)$. The proposed finite result is
$$
             p\le 3a/2-5\quad\Longrightarrow\quad
                        [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$

Theorem 1 gives the stronger assertion that, after dividing out the determinant, taking the simultaneous derivative and setting the new argument equal to one old argument is injective in this range. The [earlier proof](../empty-directions/Directions.md#1-a-common-bound-for-both-parities) allowed $2p<a$ at either parity for the lift. The new proof uses three binary directions and replacements of one or two letters. There is no claim about the canonical map.

[Proposition 5](Proof.md#9-how-many-derivatives-can-a-repeated-argument-miss) gives a separate reason why tests of bounded order at a repeated argument cannot decide all the remaining cases. For an infinite family with positive source, every target polynomial of the indicated type vanishes there to order at least $a-\lceil\sqrt{2a}\rceil-2$. In two exact examples the lifted vector first becomes visible in order two or four.

[Theorem 6](Proof.md#10-detecting-the-near-square-vectors-off-the-diagonal) recovers these vectors for every even $a\ge8$ by evaluating away from the diagonal. The proof reduces the remaining scalar to a signed moment on a triangle. It gives injectivity on the specified products of a matching polynomial and an alternating tensor of quadratics. This establishes target occurrence for the family. Comparison of all copies at those weights remains a separate problem.

## Reproduction

Run in this directory with Python 3.10 or later and assertions enabled. Only the standard library is needed. The square calculation takes the longest.

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in collision directions profiles twoslots lift square triangle
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Check | Recorded result |
|---|---|
| [Collision ranks](collision.py) | [1,115 independent columns](collision.txt) on selected ternary weights, including endpoint examples at $a=6,8,10$. |
| [Three directions](directions.py) | [Joint kernels](directions.txt) at even and odd degree and the sharp polynomial degree for a moving exterior factor. |
| [Block sizes](profiles.py) | [472,133 profiles](profiles.txt) through $a=30$ and five endpoint examples. |
| [Two binary slots](twoslots.py) | [Separate matrix tests](twoslots.txt) of the three-position projection and the last transfer. Several spaces have a kernel before imposing the symmetry test. |
| [Evaluation on the diagonal](lift.py) | [60 tests](lift.txt) of permutation symmetry, the two surviving terms and vanishing at a triple argument. |
| [Near-square vectors](square.py) | [Exact coefficients](square.txt) of two lifted vectors modulo a prime. |
| [Signed moment](triangle.py) | [Direct contraction](triangle.txt) through degree ten, moment signs through order forty and two evaluations of the lifted vectors. |

The tests are finite checks. The universal argument in the proof does not depend on computed ranks.
