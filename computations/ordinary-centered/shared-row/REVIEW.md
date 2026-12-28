# Internal review of the occupied relation calculation

The [draft](Proof.md) awaits independent mathematical review. The following checks concern the argument with a nonzero shear cohomology row.

## Small degrees

The positive shear row is controlled by the centered type $(2^v)$, with every site degree at most two. Its homogenization is valid already at $c=2$. This is used when reconstructing the binary module, even though the final comparison uses $c\ge L$. In the evaluation sequence the kernel is zero for $J>c$ and the line twists are nonnegative in all remaining terms. At zero and one the possible endpoint $s=v+3$ was checked using the determinant from the three pairs or from the three singles. Neither permits a positive cochain factor to restore the required transverse diagram.

## Two spectral sequences

The repeated-root calculation (7) takes Koszul homology over a line first. The two rows in (7) land at different internal degrees, with the first cohomology contribution in homological degree one less. In the site calculation (8) the page with the differential from the repeated-root row is $k=t-J+1$. An incoming map to that row from height at least $s$ cannot reach the columns that contribute to (8). The case $k=1$ is an extension in the bottom row and uses the long exact sequence separately.

The generator character left over in (8) is genuine by an injection or a quotient. No splitting of graded modules is needed in (4). The bound $b_k\ge0$ permits the conversion of the entire Tor tail to (5). It is used only after retaining the two strands separately. The neighboring values in Section 2.4 are proved genuine before imposing this bound.

## Character signs

The leading bracket after cancellation in (11) is $\rho(f+\rho-1)+i-2v$. At $f=2v-1$, $\rho=i=1$ it is zero. For the adjacent products the factor $G(i,\rho-i)$ from the earlier argument is absent. The separate [calculation](hooks.txt) handles the small Gaussian exceptions. At $i=1$ the replacement is $U_v$, including at the possible top endpoint of the three-term blocks.

The conclusion for the full ordinary comparison uses the exact signed correction. The positive expansions of the two orientations of that correction by themselves do not imply its sign. The remaining comparison at opposite parity and larger $a$ is left explicit.
