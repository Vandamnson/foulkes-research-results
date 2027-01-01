# Internal review of the transition argument

These are research drafts. The review used separate model passes and exact calculations. It is neither an external referee report nor a formal proof.

## The fixed partition

* Re-derived the two series from different counts. The constant sites cancel in the target difference, while unrestricted marked sites retain both scalar and transverse means until centering. Shifting by one per positive site produces a mixed exponent $-1$. Removing the linear generators there leaves the first surplus in transverse degree two.
* Checked the product endpoints, including the second bound on the positive sites, and the Laurent coefficients at zero. The two real-radius losses have exponents $\rho$ and $2\rho$. The smaller difference needs the error in the products and the mixed cap separately.
* Checked the Gaussian estimate on the full circle. On the outer arc the uniform polynomial times $\exp(O(1+\rho))$ bound is used, since the bound involving $|u|$ alone need not suffice there. The discrete step in the finite products gives strict increase. An error of the order in (10) by itself would not give this step.
* Recomputed the constant independently, including the shift of the finite endpoints and the mixed cap contribution $-dCz^a(1-z)^{1-d}$. The normalized integral subtracts the constant function before expanding the measure. This cancels the order $1/h$ correction to the Gaussian normalization. Two further checks recovered the same $\Delta_\nu$.
* Compared the short series with the full three-variable count and independently with Schur-basis Newton recursion. Several lower partitions test the terms involving $h_2^2$ and $h_3$. The example with $\nu=(2,2)$ in Section 7 illustrates a rounding error if the asymptotic remainder is discarded.

## Growing partitions and support one

* Checked that the slice operations are performed in the stated order. The scalar translation and the transverse shear have a nonzero commutator before taking the first kernel. In the finite scalar count the midpoint depends on the number of mixed factors. The inequality on this midpoint holds uniformly in that number under the displayed size hypothesis.
* Checked the profile comparisons by recovering the moved nonlinear factor, retaining the two removed entries for the all-linear case, and bounding the two losses separately. The supplementary enumeration tests the stable and finite characters and intermediate coefficient bounds through transverse size seven.
* For the support-one example, checked the independence of the coordinate powers, the stabilizer count, the power-quotient string range and the injection by padding and adding a column. The contradiction by iteration proves infinitely many failures of one support comparison. It does not preclude combining supports.

## Scope

The sign change concerns the difference between the target increment and an upper bound on the source increment. A negative value does not refute ordinary Foulkes. The growth assertions give no explicit numerical onset. The checks in the [reproduction instructions](README.md) concern finite data and do not certify the limiting statements. Independent review is pending.
