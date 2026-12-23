# Three leading rows and a repeated row of either parity

[Draft](Edge.md) · [Finite comparison](Edge.md#3-the-cost-of-the-exceptional-letters) · [Example families](Edge.md#10-equality-and-strict-inequality-at-the-same-limit) · [Internal review](REVIEW.md)

Research draft of 23 December 2026 developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending. No claim of priority is made.

For $b>a$ and $\lambda\vdash ab$, pad with zeros up to row $b$. We can restrict to $\ell(\lambda)\le a$ by Pieri. For any positive integer $r$, write
$$
      D=\sum_{j=4}^{b}|\lambda_j-r|.
$$
The proposed theorem gives the ordinary characteristic-zero inequality
$$
     [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
        \qquad \text{if}\qquad D\le\epsilon a/(\log a)^5
$$
for some absolute $\epsilon>0$ and all sufficiently large $a$. The first three rows are unrestricted. The statement includes growing $r$ and growing gaps, with $r(b-a)$ of the allowance spent on the missing final rows. [Theorem 1](Edge.md#1-comparison-and-plan) also gives a stronger version in terms of $\lambda_3/a$. The constants and onset are unspecified.

## Relation to previous drafts

The [even result](../ternary-deviations/Deviation.md) already gives a larger allowance for even $r$. The [odd result](../ternary-exterior/Exterior.md) requires any sequence of failures with $D=o(a)$ to have $\lambda_2\lambda_3/a^3\to2/9$. Its finite criterion covers a band around the minimum possible cost of a set of distinct lattice points. It does not settle the general comparison at this limit.

The present draft treats the limiting product under the stated smaller allowance. The cost of exceptional letters helps keep a real minimum away from the upper endpoint. The coefficient integral uses variables adapted to the sloping side of a triangle. At $r=1$ the two leading expressions may nearly cancel. The proof takes their difference using a series with nonnegative coefficients. [Section 10](Edge.md#10-equality-and-strict-inequality-at-the-same-limit) gives two families approaching the same product, with equality and strict inequality respectively. The case of arbitrary $D=o(a)$ and the unrestricted conjecture remain open in this work.

## Reproduction

Use Python 3.10 or later with assertions enabled. All computations use the standard library. Keep the sibling [exterior check](../ternary-exterior/check.py), [mixed character utilities](../ternary-deviations/exact.py), [ordinary trace calculation](../common-roots/full.py) and [partition utilities](../common-roots/cluster.py).

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in finite family hooks phases marked
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Check | Scope |
|---|---|
| [Finite test](finite.py) | [18,931 diagrams](finite.txt) tested against ordinary cycle traces. In 18 cases with positive source the refined criterion applies while the preceding criterion fails for every slope. |
| [Two families](family.py) | [Eight small pairs](family.txt) with unshifted and shifted rows, using subset and multiset counts. Sixteen individual multiplicities were also computed by ordinary cycle traces. Larger parameters check sizes only. |
| [Hook products](hooks.py) | [Exact rational checks](hooks.txt) of corner removal, the positive difference, modulus and variance. |
| [Shifted periods](phases.py) | [Six numerical samples](phases.txt) of the central strip with 63 phases each, including the Hessian and Jacobian. |
| [Marked factors](marked.py) | [144 rational evaluations](marked.txt) of the normalized marked factor with sign changes of all three variables. Also checks the leading subtraction when the negative partition is a column. |

These finite and numerical checks do not verify any uniform asymptotic estimate.
