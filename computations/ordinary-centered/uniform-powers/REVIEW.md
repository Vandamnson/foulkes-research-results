# Internal review of the coordinate transfer

Two other AI readers examined the low-degree projection, the transfer, interpolation and the inverse on each support span. The revised matching and the numerical bounds in Sections 1–5 received a further internal reading. Section 6 is a direct numerical consequence checked separately. Independent review and formal verification remain pending.

## Points checked

* In the lifted module there are two different sets of coordinates. The action on the old centered space is computed with the extra coordinate fixed. The lift of each old centered coordinate back to the larger space costs at most the extra label. The count in (6) includes this label.
* Projection at one fixed label detects the invariant inputs by equivariance and the sum of rank-one projectors. The inverse of the transfer is used after recovering the degree pair. Taking the adjoint inside a two-line representation preserves each individual support span that contains both lines.
* The grid determines the polynomial in $z,t,s$ after fixing the cubes. Inverting it needs only the generic matrix on the chosen labels. For a full grid of labels the support subspace in the output is already zero. For a proper subset with small height the polynomial quotient on the remaining labels commutes with extension to the rational function field on the chosen labels.
* The matching separates the many copies at one fixed degree from the two copies at every degree. The ratio at the initial value $b=10$ exceeds one in the comparison of $(177/23)^b$ to $4(51(b+1))^3$. The degree reserved for the largest fresh entry is at least $6s$ even at $s=512$.
* The scalar comparison at the smaller cutoff is used within each support. The bounds on the number of outside labels and the string lengths require no upper bound on $q$ here. Positive-site propagation uses a fresh adjacent estimate with the same $E$ at each step.

## Reproduction and limits

The checks include 707,136 endpoints in (1), 6,932 of which use all labels, 120,000 further endpoints for (9), 4,608 steps, 7,170 square-interval endpoints for the matching and 252 recovered edges. Thirteen substitution tests give full rank on a total of 1,229 columns.

For the transfer alone we tested eleven Schur modules, using all old anchors and the same map on every input basis element. We used $u=v=0$, cancelling the common power of $t$. In the two examples with nonzero output cutoff the kernels have dimensions 7 and 8. In both examples every kernel vector maps to zero modulo the original support filtration. This last inclusion was tested by column order in the concatenated matrix. The proof uses an orthogonal section and only needs injectivity there.

These finite checks test separate ingredients. They do not establish the uniform theorem, a general injection of plethysms or the unrestricted conjecture.
