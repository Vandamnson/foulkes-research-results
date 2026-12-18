# Ordinary Foulkes with a growing tail

Research drafts for review, 13 December 2026. No independent mathematical review or formal proof checking has been performed for these drafts. The unrestricted conjecture remains open here.

## Main results

[Bridge.md](Bridge.md) gives the broadest comparison here for third part at most two. Fix $c>0$ and $C<\infty$. For all sufficiently large $a$ it covers every such partition with $a\le b\le Ca$ and $b-m\ge ca$, where $m$ is the **number of rows below the first two**. In particular this handles the entire family with $(1+c)a\le b\le Ca$. The proof uses [Proportional.md](Proportional.md) and earlier results in this archive. The comparison for every height and every ratio is still open in these drafts.

## Other ranges

Write $\lambda=(A,B,\nu)$ and $m=|\nu|$. [Partition-shift.md](Partition-shift.md), combined with [Connected.md](Connected.md), proposes the following comparison in characteristic zero. There are absolute constants $\epsilon>0$ and $a_0$ such that for all $a_0\le a\le b$,
\[
         m\le\epsilon a/\log a
         \quad\Longrightarrow\quad
          [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
\]
There is no separate restriction on the number of rows. For $B>3a/2$ the analytic argument alone permits $m\le\epsilon\min(a,\sqrt B)$, with strictness for noncolumn tails, $a<b\le a^2$. For $B\le(a/(200\log a))^2$ the partition estimate permits $m\le a/4$. No numerical onset is asserted.

[Tail-profile.md](Tail-profile.md) gives two further sufficient conditions. In particular if $0<\delta<2$ is fixed, $m\le(2-\delta)a$, $B=o(a^2/\log^2 a)$ and $\nu_1(B+m)=o(a^2)$, the ordinary comparison holds eventually. [Examples.md](Examples.md) includes a strict family with gap one, positive source, $m=3a/2$, and height and third part both growing. It also gives a limitation on strictness for general tails.

[Hooks.md](Hooks.md) gives a separate result for $\nu=(2,1^{k-1})$ with $1\le k\le a-2$. For sufficiently large $a$ and $b\ge a+2$ the difference is positive precisely when $B\ge a+\binom k2$ and vanishes otherwise. For $b=a+1$ the non-strict comparison holds for all $a$.

[Height.md](Height.md) and [Two-columns.md](Two-columns.md) treat $\nu=(2^n,1^{m-n})$. For all sufficiently large $a$, $n\le\epsilon\sqrt a$ suffices, uniformly in the number of ones. More precisely, for $m\le a-2$ it suffices to have
\[
      n\sqrt{\min(a,b-m-1+n)}\le\epsilon a.
\]
For $m>a-2$ the source vanishes. Here $m$ counts rows of $\nu$, replacing the size convention of the earlier results.

[Dense.md](Dense.md) treats the same two-column family with $b-a$ and $a-m-2$ fixed. For all sufficiently large $a$ depending only on those two integers, it allows every $1\le n\le m$.

[Proportional.md](Proportional.md) covers two-column tails with $n\ge ca$, $b-m\ge ca$, $b\le Ca$ for any fixed $c>0$ and $C<\infty$ and all sufficiently large $a$. For example it permits $b=a+2$, $m=\lfloor 3a/4\rfloor$, $n=\lfloor a/2\rfloor$ and any valid first two rows. This proof uses a two-dimensional maximum and a local estimate on a mixture of Gaussian polynomials. It starts directly from Shifted.

## Reading order

1. [Growing-tails.md](Growing-tails.md), Sections 1–3 give the exact cancellations, binary extraction and sign character estimate. Section 4 defines the cycle expansion. In the first, simpler argument it gives a fourth-root bound. Sections 5 and 7 give the Gaussian estimates and the two coefficient integrals used by both proofs.
2. [Connected.md](Connected.md) replaces the first-order character expansion by an estimate for the logarithm of a ratio. Its Sections 2–3 explain why interactions with overlapping supports can be controlled in the group algebra. Sections 4–7 move the coefficient integral to the saddle of the full target.
3. [Partition-shift.md](Partition-shift.md) gives a signed expansion, proves a coefficient estimate and combines the two methods. The argument for smaller $B$ needs only the binary extraction and column cancellation from Growing-tails. [Tail-profile.md](Tail-profile.md) refines the estimate by bounding the number of singleton generators.
4. [Hooks.md](Hooks.md) uses the hook formula in Examples and the Gaussian estimates in Growing-tails. It is independent of the logarithmic argument.
5. [Two-columns.md](Two-columns.md) sums one of the indices in the exact two-column formula of [Shifted.md](../super-characters/Shifted.md), then uses the estimates from Hooks. The archive includes the three mathematical prerequisites from the super-characters directory. Their separate historical scripts are outside this archive.
6. [Height.md](Height.md) uses the weighted mean of the shifts to remove the height dependence from the square-root bound.
7. [Dense.md](Dense.md) regroups the collapsed sum using the distribution of the number of chosen positions in a block. This addresses the regime where the shifts are large.
8. [Proportional.md](Proportional.md) is independent of steps 2–7. It uses Shifted and Section 5 of Growing-tails.
9. [Bridge.md](Bridge.md) joins the different scales for two-column tails. It uses Proportional for the endpoint calculation, angular estimates, limiting distribution and coefficient extraction.
10. [Checks.md](Checks.md) explains what the exact calculations test. Run them in an extracted archive from this directory with Python 3.10 or later and assertions enabled.

~~~sh
python3 -B reproduce.py
~~~

The script checks hashes and compares the eleven output files byte for byte. The package uses only the standard library. The two neighboring helper modules are included in the archive.

## Related work and scope

The large-gap step uses [OpenAI's quadratic stabilization theorem](https://github.com/openai/math/tree/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026). No claim of novelty is made. [Xuyang Peng's fixed-dimension result](https://github.com/Galuisss/foulkes-fixed-dimension-lean) states the asymptotic comparison for all shapes in any fixed dimension. Its [theorem statement](https://github.com/Galuisss/foulkes-fixed-dimension-lean/blob/main/Foulkes/FixedTheorem.lean) permits the onset to depend on dimension. These drafts impose a bound on the number of boxes below the first two rows while allowing the height to grow. This comparison of stated scopes does not assess the full extent of the methods in Peng's work. The external formalization was not run here.

## Review priorities

* In Bridge check the relative endpoint estimate when $kd/a$ tends to zero, the change of scale for the second index and the discrete variance bound near full height.

* Check the transition at tied endpoints in Proportional Section 2. The variance in Section 5 includes the fluctuations of the two indices, and its scaling matters when the two top rows coincide.

* Check Dense (1)–(4), the conditioning on the total number of positions selected, the typical rectangle sizes for decay on the circle and the estimate for the separate first index near equal top rows.

* For Height check which orientation of the full sum is used in each integral. Its weighted mean is zero only on the full sum, not separately in each group.

* In Two-columns check both applications of the centered Vandermonde rule and the resulting shifts. Verify the common integration radius in Section 2.3, and the use of symmetry after averaging the fixed-denominator terms in Section 3.2.

* In Hooks check the uniform control of the integral for very different parameter sizes, and the first-order correction at the center of the fixed-parameter calculation.

* Verify both directions of the truncation in Tail-profile Section 1, including the restoration of terms with negative outer subscript. Check the use of the bound on singleton levels after removal of the cross factors.
* Check the negative exponent in Partition-shift (1b), the level assignments for higher generators and singletons and the relative comparison at missing coefficients.

* Verify the exact label counting, including the $n!$ in (3) of Connected and the sign in (4). The marked choices are averaged.
* Check that expansion of the factors on subsets of the marks recovers the ratio of Gaussian polynomials, and that the finite-difference bounds are uniform in $d$.
* Check the ordering of the inverse ratios in Section 3.2. Only operators along a nested chain are asserted to commute there.
* Check the subtraction on the sign representation after taking logarithms, and the transposition support used to bound the remainder.
* Check the minor-arc estimate in both regimes. For large $at$ the factor $r^a$ has to survive subtraction. For small $at$ the ratio of source Gaussian dimensions is needed.
* At equal top rows, an absolute approximation of the weight coefficients is insufficient. The sine product in (17) of Growing-tails retains the small scale $(x+1/2)/\sigma^2$ before integration.

