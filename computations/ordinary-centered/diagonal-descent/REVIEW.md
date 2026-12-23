# Internal review of descent at coincidence

Independent mathematical review and formal verification are pending.

## Maps and signs

* In (2) the derivative determinant uses all $n+1$ variables in exactly $n+1$ letters. Its commutator with a transfer contains a repeated derivative column. Moving one variable to the front changes the determinant sign and reduces the sign exponent of the distinguished-position sum by one. At $t=1$ there is a factor $n+1$ in (3) because the smaller transfer uses the average.
* The full-length statement uses a square matrix of arguments. The derivative determinant on a full-length component is an isomorphism onto the shifted component after including the determinant character. This follows from multiplication by the determinant, matrix Cauchy and adjunction. The shift changes the character of the other positions from alternating to symmetric. One cannot use this isomorphism on shorter types.
* In (4) the derivative at coincidence acts before identifying the two variables. The term omitting $x$ contributes $1/a$ of the original transfer there. The other terms pick up the signs from moving the coincident argument and differentiating in the opposite member of the pair. The two equations on a lost input are needed separately.
* The full-length part has shifted shape $\rho$ of size $(a-2)(a-1)$. Removing the first column of $\lambda$ and applying the derivative determinant each cost one box in (6). The estimate also uses interlacing with the symmetric factor of degree $2a-1$. The [earlier result](../four-slot-transfer/Four.md#1-statements) applies to the specific averaged map and uses both parities. No induction assumption on the conjecture is needed.

## Examples and limitations

* Section 5 has $n+2$ signed minors, counted with multiplicity. Their common permutation sign cancels the forced alternating sign for odd $n$. This example is in the larger marked space. The derivative of an alternating input must also vanish at $w=x$. No lift of the example is asserted.
* Section 6 uses a different list of cofactors, with one extra argument and one extra coordinate compared with Section 5. Both displayed vectors have the stated weight. The derivative of the power sum at coincidence is detected by Fischer pairing. For the product, each minor containing $x$ is fixed under adding $x$ to the other variables. The sole remaining minor is accounted for by the linear dependence among the signed cofactors. This proves injectivity on a two-dimensional subspace only.
* The determinant check expands the alternating input and compares (3) after dividing by $(n+1)!$ in normalized symmetric coordinates. The diagonal check multiplies (4) by $a$ and compares all monomial coefficients on the sampled wedges. The scripts use fixed seeds when sampling.
* The family check expands the squarefree coefficient in a product of cofactors on integer frames through $a=13$. For $a=5,7$ it evaluates the full derivative determinant of the power sum at $x=e_1$ and $Z=(e_2,\ldots,e_{a-1})$. The cycle expansion uses the determinant of an identity matrix with one perturbation per column. A nonempty subset of perturbations contributes only when it is a union of cycles. The check on shorter types expands the determinant power before summing and verifies each signed term as well as the total.
