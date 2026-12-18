# A linear bound for odd common row lengths

Local research drafts prepared with OpenAI Codex, 15 December 2026. The arguments await independent review. They make no claim of priority or formal verification. The unrestricted ordinary conjecture remains unresolved in this investigation.

## Result for review

Let $2\le a<b$, $q=b-a$, and pad a partition $\lambda$ of $ab$ with zeros to $a$ rows. The [new argument](Theorem.md) gives
\[
        [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
        \quad\text{eventually if}\quad
         qc+\sum_{i=3}^a|\lambda_i-c|=o(a)
\]
for any varying positive odd integer $c$. The split of the area between the two largest rows is arbitrary subject to the partition conditions. Equivalently, an absolute constant times the sum on the left of the little-oh condition suffices as a lower bound for $a$. The constant is unevaluated.

For example let $c=3$, $q=\lfloor\sqrt a\rfloor$ and place $\lfloor a/\sqrt{\log a}\rfloor$ rows of length four after the first two. Give all remaining rows length three. The estimate applies for every legal choice of the first two rows eventually. This example lies beyond the [earlier power bound](../growing-odd/Comparison.md). The condition still rules out an arbitrary partition, even at gap one.

## Proof map

* [Theorem](Theorem.md) sets up the binary character and the three ranges. $D$ is the degree in large binary factors at the leading term. $J$ counts steps from its maximum weight. The proof uses the [mixed determinant calculation](../mixed-center/Mixed.md).
* [Groups](Groups.md) contains the main change. Sites with several letters can have large total contribution. We retain them, then group the three signed prefactors with the two singleton labels. An identity counting standard tableaux controls the total cost of every way of deleting boxes from one pair of labels. Each unmarked product has its own Fourier parameter. Check Sections 1–2 before reading the other estimates.
* [Truncation](Truncation.md) uses a factorial for each type of site. Together with Groups and the [binary Schur estimates](../growing-odd/Fourier.md), it treats $J/D^2\to\infty$, including tied first rows.
* [Partition](Partition.md) treats $J\le D^2/(\log D)^2$ by reciprocal hook products. It includes a local probability estimate for a list that can omit one small part size.
* [Band](Band.md) covers the remaining interval $D^2/(\log D)^2\le J\le C_1D^2$. A key point is the exact logarithm of the quotient in (8). In this range the difference of two leading terms can be substantially smaller than its estimate from counting tableaux alone. Check that the exponential factors in (9)–(16) are all controlled at the tilt of the unmarked target.

The [single extra box product](../growing-odd/Single.md) is a separate finite result with an adjacent-degree factorization. The [even block](../critical-count/Comparison.md), [degree-cap limit](../logarithmic-traces/Saddle.md) and [relative comparison](../logarithmic-traces/Relative-window.md) are also included in the cumulative archive.

## Reproduction

Preserve sibling directories on extraction. With assertions enabled, run in this directory.

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first checks the SHA-256 manifest and repeats the two scripts below. They use the Python standard library. The second also repeats the preceding checks, including scripts using NumPy, SciPy and mpmath. The archive builder is [package.py](package.py).

* [allocation.py](allocation.py) reconstructs the signed character after allocating all prefactors to singleton labels by Littlewood–Richardson products and grouping the remaining sites by an exterior recurrence. It compares with the original exterior recurrence on all nonzero colors. It checks 11,074 weight entries in 288 groups by loss, including configurations with no source partner. It also checks 822 tableau sums. See [record](allocation.txt).
* [band.py](band.py) checks 1,920 complex or real evaluations of the quotient and 480 real bounds. It compares exact leading and total gaps with the intermediate prediction on 14 examples using the single extra box product. It also checks the discrete local estimate on five growing lists of part sizes. See [record](band.txt).

The finite computations and floating-point diagnostics are checks on the formulas. They cannot certify a uniform asymptotic result.
