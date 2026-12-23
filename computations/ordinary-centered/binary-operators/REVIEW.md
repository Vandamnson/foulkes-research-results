# Internal review of the natural operators

The [draft](Operators.md) and earlier inputs await independent review. These are mathematical and computational checks by the authoring system.

## Classification

1. The first possible target site count is $M+\delta$. At higher counts every alternating output with at least one argument is detected by last-argument contraction. At $\delta<0$ this applies already at $s=M$. At $\delta=0$ the permitted map is inclusion at equal offset, and contraction fixes it at higher counts.
2. At the first target, each alternating Vandermonde bracket lowers the sum of degrees by two. After division the total degree is $(M+\delta)c-P-2k\delta-\delta(\delta-1)$, so the torus tests exactly the excess $r$. The coefficient action uses all symmetric multilinear polynomials at this site count. One can multiply by an arbitrary residual polynomial in deriving the ideal because the first-coordinate transitions are injective and the degrees increase without bound. No assumption of freeness at a fixed twist enters this argument.
3. The unipotent infinitesimal action uses the degrees *after* division. In the quotient the multiplier becomes $(A-MC)x$, since $\sum y_i=-Mx$. The derivative term is $-x^2\partial_x$ on the one generator. This gives the sign of $r-1$ in (8). The determinant-one matrix in Section 3 is regular separately on both standard charts. The polynomial intersection argument handles twists with negative target degree.
4. At higher site counts only the first $\delta$ arguments are used in (5). The remaining brackets with one spectator give (9) because the reduced elementary series is $(1-tx)^{-M}$ at the reciprocal spectator variable. Translation to arbitrary $Z$ is valid also when other spectator columns are held as polynomial parameters. The power in (9) is attained for one spectator since $M>k$. The necessity of this hypothesis for that sharpness argument is visible at $M=k$.
5. In factoring out one restriction the new parameters are $M+1,k+1,\delta-1,P+2k$. The new minimum cost is the old minimum less $k$, and (8) is unchanged. The quotient after putting $y_1=x$ agrees with the first quotient through degree $\delta-1$. A restriction can therefore be removed when $r<\delta$.

## First exceptional operator

The restriction of $D_1$ to the order-$k+1$ subobject has image exactly $T_{k+2}$ under (11). This yields the quotient map (13) and the kernel quotient by $S_{k+2}$. The first projection has scalar $M-k$. For the second projection an input must lie in the first kernel at all binary columns. Taking the residual $y+u-2x$ gives the required extra factor after $y=x$ and yields scalar $-(k+2)$ in (14). Testing only at $x=0$ before ensuring kernel membership could give an invalid scalar. The extra orders in (12) come from (11) applied to the two projected targets separately. The table lists the line degrees at all uses of (11).

## Composition

If both the first and total excess are positive, the two unipotent equalities would force their difference to be $(M-k)f$. For $f>0$ the allowed intermediate order makes this impossible. At zero total excess the shifted monomials in (16) have common degree $r_2$ and nonnegative exponents. For (17) the averaging denominator counts ordered injections into $f$ slots. Only the numerator uses the larger number $M+d+f$, since this is the value supplied by the shifted power sums. This proves noncancellation for a single intermediate family. It allows cancellation between different intermediate families.

## Tests and limitations

* The [first-output systems](equations.txt) use monomials averaged over permutations. Elementary multiplication is expanded before averaging. They test $0\le\delta\le6$ and $0\le r\le\delta+2$. The calculations include neighboring values of $P$ as well as equality in (3). The extra row tests the requirement of one order more than (9).
* The [rank check](ranks.txt) differentiates directly in $x$ minus $M$ times in $y$ on the diagonal. It strips $k-1$ copies of each remaining bracket, keeping one in the polynomial matrix to avoid division at a coincidence. In the determinant expansion a spectator term with $l$ factors of $-z$ contributes derivative coefficient $kl$ in addition to the derivative of the first two slots. The check uses exact elimination for each weight and enumerates characters separately. It includes $j=0$ and the first zero source order with a potentially nonzero target.
* The [composition check](composition.txt) uses the direct product of the spectator brackets and truncates at the first extraction degree. It computes the two quotients by summing over distinct indices using ordinary power sums. It does not use the sign formula (17). Cases with negative total excess are omitted. For other cases it checks on the homogeneous input with residual $x^r$ at large twist. The vanishing of this one coefficient in excluded examples is a test of the formula. The general vanishing follows from Theorem 1.
* There is no claim of a classification at $M\le k$, no general kernel calculation for $r\ge2$ and no claim that a filtration splits. These results do not prove the unrestricted ordinary Foulkes conjecture.
