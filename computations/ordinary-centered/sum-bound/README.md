# Comparing full ordinary Foulkes multiplicities by power-sum relations

[Sum of the degrees](Sum.md) · [Further range](Larger.md) · [Review](REVIEW.md) · [Exact characters](characters.txt)

18 December 2026. Research drafts developed with OpenAI Codex, awaiting independent mathematical review and Lean verification. No priority claim is made.

Let $a\ge3$, $b\ge a$, $\lambda\vdash ab$, and let $d=ab-\lambda_1$ count the boxes below its first row. The ordinary question asks for

$$
                 [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
$$

in characteristic zero. The two drafts propose sufficient conditions at every height. Both address the total multiplicities. No specific map between the plethysms is assumed to be injective. The unrestricted conjecture remains open in this work.

## Results

1. [Sum](Sum.md) gives $d\le a+b$ for $b\ge2a+1$. In conjunction with the [earlier draft](../triple-degree/Comparison.md), the proposed range for $b\ge a\ge3$ is $d\le\max(3a,a+b)$. Only the portion $b\le2a$ of this combined statement requires the earlier draft.
2. [Larger](Larger.md) gives an additional finite criterion. For example, it gives $d\le1255$ at $a=64$, $b=1024$. Along sequences with $a=o(b)$ and $b=o(a^2)$ as $a$ tends to infinity, it implies eventual comparison for **every** $d\le(1+\eta)b$ for any fixed $0<\eta<1/3$.

Here are two full character computations. The second lies beyond the sum of the degrees.

| $a$ | $b$ | $\lambda$ | $d$ | Source | Target |
|---:|---:|:---|---:|---:|---:|
| 8 | 17 | $(111,16,7,2)$ | 25 | 13,382 | 32,690 |
| 11 | 66 | $(647,67,12)$ | 79 | 804,237,642 | 4,351,898,846 |

## Proof guide

The [previous calculation](../moment-deformation/Jets.md) studied one order of the power-sum filtration. The point here is to use the relations at different orders together. After grouping terms in the character formula, one needs enough independent relations among the power sums of $a$ centered sites. The two-slot argument from the previous calculation is specialized to a pair containing a largest factor. The refinement by degree profiles takes the most unequal splits first. The proof of that lemma is included in [Section 4](Sum.md#4-relations-supplied-by-a-largest-slot).

Through $d=a+b$, removing both degree caps gives an exact difference of two relation characters. [Section 5](Sum.md#5-assigning-distinct-profiles) assigns the required copies to products of power sums, with a separate test at the only possible overlap. Beyond this boundary [the second draft](Larger.md) retains the cap corrections and uses pairs of additional slots to remember the marked letters originally in slots of the largest size.

## Reproduction

Run in this directory with Python 3.10 or later, assertions enabled. Only the standard library is used.

~~~sh
python3 -B characters.py | diff -u characters.txt -
python3 -B profiles.py | diff -u profiles.txt -
python3 -B larger.py | diff -u larger.txt -
shasum -a 256 -c SHA256SUMS
~~~

The [review record](REVIEW.md) describes the checks and their limits. The proofs do not use any numerical grid as a substitute for an inequality over unrestricted parameters.
