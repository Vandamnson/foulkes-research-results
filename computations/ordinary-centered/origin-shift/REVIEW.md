# Internal review of the change of origin

This is an internal check of the [research draft](Proof.md). Independent review and formal verification are pending.

## Polynomial spaces

* The determinant enters only once. The alternating factor has degree $b-1$ per argument, and the repeated factor has degree $g$ in each of the last $a-1$ slots of (1). Thus at the first coordinate a term is killed when a transverse degree reaches $a$, independent of $g$.
* The affine polynomial still determines the input by simultaneous translation and separate homogeneity. Its transverse weight has length at most $a-1$. The upper bound on the sum of the largest $k$ site degrees follows by starting the Pieri product with those $k$ factors.
* The polynomial on the chart is alternating in the remaining sites and has the additional symmetry exchanging a site with the origin. Alternation in the remaining sites alone would not justify (6).
* Repetition in the target leaves exactly $g+1$ summands with the same sign, since the determinant sign and alternating sign cancel. This proves the implication for a single lift. It makes no statement in the opposite direction.

## Interval and matrix

In a term of the right side of (6), all transfers go into $y$. To obtain the fixed other degrees from an original site reaching $T$ outside the $k-1$ designated sites, at least $T-B$ letters must move to $y$. The positive original degree of $y$ gives the strict contradiction even at $L-h=T-B$. In the floor variant its original degree is at least $m_0$.

After freezing those degrees the selected term still has pair degrees $(D,m)$. It can only occur on strings with $j\le m$. The inequalities force the entire band of tested rows to exist on those strings. Short columns are handled by taking a square minor of the first rows. The determinant factor from the two-slot decomposition is invariant under the shear. Scaling the weight bases would only scale the rows and columns by nonzero constants.

The [integer test](strings.txt) covers 54,390 numerical profiles and 7,990 lists of minor parameters for the basic inequality. The [chart calculation](degrees.txt) instead starts from actual alternating polynomials in the kernel of the common translation derivatives. It retains all transverse coordinates and need not impose raising between them. In the case $a=5$, $g=2$, weight $(8,8)$, the 37 independent lost vectors together use ten sorted lists. The check forms the union of supports over a basis, so (7) applies with the minimum in each position over the whole collection.

## Bounds and scope

The factor three comes from bounding the interval width by $c-T$ and translating past that many possible input degrees. The explicit asymptotic index is chosen only when $\log_3(a/g)$ is sufficiently large. The finite calculation uses $c=b-1$ and unit lower floor. For each fixed index the integer lower bounds can only decrease as $U$ increases. Thus the exclusion by total degree is an initial interval. In the small examples the calculation verifies this by enumeration as well.

The positive examples are checked on the full highest space by (2), even though one particular monomial wedge also survives by direct evaluation. The ordinary inequality over the asymptotic area in Corollary 2 was already obtained in the project with a second operator. Neither the new estimate nor the finite calculations prove the unrestricted conjecture.
