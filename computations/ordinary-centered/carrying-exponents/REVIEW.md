# Internal review

This research draft received internal AI-assisted review. There has been no external mathematical review or formal verification. All statements using previous project drafts are conditional on the validity of those arguments.

## Inputs

* [Corner response](../corner-response/Proof.md) supplies the asymptotic reduction on hypothetical failures. We use only its conclusion on the number of lower rows a fixed fraction below $a$. Its analytic and combinatorial dependencies remain part of the asymptotic claim.
* [Cover](../all-height-excess/Cover.md) supplies the elementary height exclusion and centered realization. [The extra-row argument](../extra-complementary-row/Proof.md), [Cap](../double-power/Cap.md) and [Row](../missing-site/Row.md) give the restriction loss. Only the smaller scalar degree in the low-density case uses the additional binary and exterior tests. The gain uses [marked restriction](../marked-restriction/Proof.md), including the margin for lifting. Earlier proofs were checked at the interfaces used here. This review does not reprove all previous drafts.
* The finite test in [Variation](Variation.md) uses the degree-$K$ loss and the marked gain. Its character bound uses the flag integral in [Flow](../balanced-flags/Flow.md) and the logarithmic Sobolev inequality in [Meckes, Theorem 5.16](https://case.edu/artsci/math/mwmeckes/elizabeth/Haar_book.pdf#page=159). It is independent of the asymptotic exclusion and the chain argument.

## Points checked

1. The choice $d_0=1$ spans the entire leading scalar space in positive residual degrees. The missing-label property is used after summing the generators. The first-row inequality is checked at the lower cap before using the marked increment.
2. In the even extension, the transverse degree at a site saturating the cap has to be exactly $q$. Every additional copy of the common vector from a shift raises the degree above $q$, which column alternation excludes. The conclusion uses evenness only at that last test.
3. An early version of the many-class argument tried to peel labels from the lowest exponent classes only. These can all be empty. The revised argument takes donors from the largest classes anywhere and records their indices and counts. The donor count is $o(T)$. The terminal gain beats that record cost. The few-class argument with small $K/(aE)$ separately uses a larger interval where enough labels are present.
4. The projections for nested groups commute. The auxiliary calculation is made on ordered tensor slots after taking a nonzero component. The test subsets of removed slots may vary between stages. The first and second moments for a fixed set of exceptions suffice for the expected discrepancy, while the probability of the joint scalar constraints is included separately in the empirical list. The decoding list for fixed exceptions is chosen independently of the input multiplicities.
5. A fixed record fixes the output batch spaces. Successive skew diagrams have disjoint first-row strips, and the cumulative degrees can be read off from the successive first rows. At a fixed sequence of degrees distinct label refinements use distinct monomial orbits. The common sign twist restricts to each subgroup.
6. The binary covariants are evaluated on the same binary form in every slot. A polynomial filter on five selected directions makes exactly one assignment survive. The order, parity, separate homogeneity and joint contraction are needed even at order zero. The variance argument is uniform in the Specht type.

## Checks and limits

* [batches.py](batches.py) uses three inputs with no exponent below $T$. It checks the geometric batch capacities, splitting and reconstruction, including occupied exceptional positions and scalar degree. It does not search for a good joint projection.
* [colors_check.py](colors_check.py) checks Casimir inequalities on positive Littlewood--Richardson triples, skew products, invariant dimensions for both signs, one-line branching and Pieri. It also exercises the grid covariances and decoding on a simpler dyadic schedule. [rotation_check.py](rotation_check.py) checks the common-translation bound on finite circles and batch sizes with geometric schedules.
* [center_check.py](center_check.py) tests the five-direction filter, remaining bracket capacity, contraction pivots, and binary variances by branching. These calculations check algebraic ingredients of the spanning proof.
* [variation_check.py](variation_check.py) checks the invariant count using products of weight polynomials, computes character values by Jacobi--Trudi at cycle types, checks the finite test by integer arithmetic, and verifies sizes, parity and the exact first-row margin in the midpoint family. The smaller-cap label in that family is legal precisely for $2E\le a-3$. An initial test incorrectly required it for every $E<a-1$. The test now checks the equivalence on both sides of the cutoff. The paper assumes $E=o(a)$ for the family, so its asymptotic application is unaffected.

These calculations do not settle the unrestricted conjecture.
