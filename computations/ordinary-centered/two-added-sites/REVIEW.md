# Internal review record

The [proposed comparison](Proof.md) was developed and reviewed with AI assistance. Independent human review and formal verification are pending. It relies in particular on the earlier centered coefficient comparison and on its treatment of the adjacent boundary.

There were separate readings of the one-site and two-site tests and of the combined proof. Neither identified a gap in the final range. The combined reading included the extension to threshold zero, the restriction on derivative order, and the enumeration of the exceptional cases. We clarified the reference to the degree-$(d+1)$ identity after taking the second derivative in Section 4.

* Empty old sites are allowed when $q\le b$. At such a site the insertion uses $s$ tags, so the quotient test still separates the low sites. Two empty sites in an alternating old factor already vanish.
* A positive-surplus term has $n\ge s$. To refine its maximum site size, only $\gamma_1=n$ needs attention. Equality forces all first $H$ column bounds to be attained. The resulting length bound is needed to vary the lower columns at a generic dependence. Site profiles are preserved when a Schur label is transposed by odd evaluation.
* The one-site functional tests support at size $l$. The strict upper bound on the sizes of all previously supplied vectors includes their derivative corrections. At $L\le s$ there are no positive-surplus vectors to separate, so a direct test on the two-site space suffices. Interchanging the distinguished columns reinforces their contribution.
* The shifted lower minors in the two-site test each have at most a single denominator factor. The proof therefore works also at $\rho_1=l$. The two misplaced distinguished columns give vanishing order at least $a-s$ on the diagonal, even after allowing poles in both shifted columns.

## Finite comparison

The [first computation](finite.txt) uses Newton recursion and alternants. The [second computation](independent.txt) generates the list again and evaluates both multiplicities by averaging over cycle classes. In the source at threshold zero, it takes the ordinary Jacobi–Trudi determinant on the standard representation. On a permutation with cycles of sizes $d$ the generating function for the complete characters on this representation is $(1-t)\prod_d(1-t^d)^{-1}$ with repetitions.

For $J_1$ the same character calculation uses a variable for each site, retaining degrees at least $s$ and inserting the alternating vertical strips of Section 6. A cycle contributes the alphabet of the $d$th roots of unity with a common scale, since these are the eigenvalues of the weighted cycle matrix after removing the geometric mean of the site variables. Branching to that alphabet gives the skew Jacobi–Trudi determinant with complete entries one in nonnegative degrees divisible by $d$, and zero otherwise. The degree on each site of the cycle is the skew size divided by $d$. The final virtual alphabet of negative one accounts for the vertical strips. All thirteen pairs agree. Direct ordinary targets were also evaluated through $a=6$. No ordinary target computation at $a=8$ is required.

The [other diagnostics](README.md) test individual maps. The unrestricted ordinary conjecture remains open here.
