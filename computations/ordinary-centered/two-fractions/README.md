# Ordinary Foulkes comparison with two rows of positive area

Local research drafts prepared with OpenAI Codex, 15 December 2026. These proofs await independent mathematical review. No claim of priority or formal verification. The unrestricted ordinary conjecture is still open in this investigation.

## Two results for review

**Two large rows.** Fix $q\ge1$, $k\ge0$ and $\xi>0$, take $b=a+q$ and pad $\lambda\vdash ab$ to $a$ rows. The [first argument](Theorem.md) gives
\[
                      [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
\]
for all sufficiently large $a$ if $\lambda_2\ge \xi a^2$ and all but at most $k$ rows have a common length. No parity condition is imposed. There is no effective starting value for $a$ here.

**An exact formula.** The [finite calculation](Finite.md) compares both multiplicities with explicit coefficients of a signed lattice sum times reciprocal partition products. It allows arbitrary $q$ and covers an initial interval of the second row for certain integer parameters. For example when $(a,b)=(27,28)$ and $\lambda=(568,148,16,1^{24})$ the multiplicities are $15$ and $24$. The underlying binary expansion uses three different counts of sites, including sites carrying two positive letters.

## What is new in the first argument

The [previous odd-length estimate](../retained-sites/Theorem.md) treats an arbitrary number of lower changes with sublinear total size, including a growing gap. Here the gap and number of exceptional rows are fixed. A lower exceptional row can have size comparable with $a$, or larger. The two statements cover different families.

For an odd common length $c=o(a)$ and $\lambda_2/a^2\to x>0$, consider the limits $t_i$ of the positive differences below the second row divided by $a$. An infinite limit is treated by [the previous product estimate](../small-base-rate/Comparison.md). The new boundary calculation concerns the case of finite limits with at least one positive entry.

1. [Theorem](Theorem.md) obtains a minimum $E(t)$ by a quadratic optimization. Above it, two distributions of occupied intervals provide an interior solution of the earlier asymptotic equations.
2. [Support](Support.md) proves vanishing below the minimum. At equality, domination of each monomial weight by its Schur label forces separation between the uncolored count and the positive singleton count. Check (3), especially the treatment of positive letters at sites carrying deficits.
3. [Boundary](Boundary.md) groups all signed prefactors at a bounded number of small-label choices. The index change in (3) distinguishes $c=1$ from $c\ge3$. No simultaneous choice of an integration parameter across different unmarked products is needed.
4. [Estimate](Estimate.md) compares products including any number of binary Schur factors at a common tilt within each assignment. The number of occurrences of any one hook size is sublinear. A long consecutive block of sizes gives the required decay.

For the full statement the [even-length result](../critical-count/Comparison.md) and the [positive linear base result](../unequal-rows/README.md) are also used. The former invokes [Peng, Theorem 1.1](https://hexagonmath.org/pdf/2612.01518v1#page=1) at common length zero. All earlier local dependencies are included, including the [degree-cap limit](../logarithmic-traces/Saddle.md) and [relative estimate](../logarithmic-traces/Relative-window.md).

One remaining regime at fixed gap and fixed exception count has odd $c=o(a)$, $\lambda_2=o(a^2)$ and product of the secondary scales of order $a$. In that case the limiting uncolored fraction can vanish. The separation on scale $a$ proved in Support cannot simply be assumed.

## Checks

Keep the sibling directories together after extraction. In this directory with Python assertions enabled run

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first verifies the file manifest and repeats the two local programs using the standard library. The second includes all earlier checks, some requiring NumPy, SciPy and mpmath. See [package.py](package.py) for archive creation.

* [finite.py](finite.py) tests the lattice formula against the full exterior recurrence on 45 weights in 18 groups, including 30 weights with tied lower rows. The [record](finite.txt) separately counts 1,520 comparisons using only the lattice formula.
* [boundary.py](boundary.py) tests the quadratic identity, checks the full ordinary comparison on 1,032 legal weights and calculates the cost of the assigned terms at selected unmarked products with one or two positive letters. The [record](boundary.txt) shows how the absolute bound can fail at small sizes. At $a=24,c=5$ it costs about $1.23$ times the selected unmarked target multiplicity. This diagnostic discards beneficial signs and does not imply failure of the ordinary comparison.

The computations check finite identities and examples. They do not verify a uniform limit.
