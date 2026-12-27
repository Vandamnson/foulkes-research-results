# Internal review

This records a self-check of the [proof](Proof.md). The argument depends on the [earlier leading equations](../leading-collision/Proof.md#2-the-equations-before-taking-determinants). No independent certification is claimed.

## Reduction to the leading polynomial

The source is already alternating after removing a determinant. The leading coefficient has a spectator of degree $2a-r$, hence the interlacing in (3) bounds the **sum** of deficits in the first $m$ residual rows by the sum in the original first $a-1$ rows. A lower bound on just the penultimate row would not give the same fixed number of missing boxes. The last part $t$ uses a separate Pieri rule with the $z$ argument. In applying the test to the residual space we enlarge the domain and allow all expressions of the required symmetry and degrees.

The sign in (7) uses the convention $\det(Z,z)$, with $z$ last. The full determinant before perturbation is $(-1)^i\Delta h_i$, as is seen by moving the omitted column back from the end. The top determinant is $(-1)^i\Delta$. In the signed coefficient for $K_i$ their signs multiply to $(-1)^{i(1+a)}$. The even case was excluded by alternation with two unused indices only for sufficiently large $a$. The finite certificates are for odd $a$.

A point in (6) need not itself be a full frame. The extension argument takes the quotient of the index space of dimension $m+1$ by the constant vector. In dimension $m$ the image of the auxiliary columns can be enlarged inside the kernel to dimension $q$ because $k+q\le m$. The identities used on degenerate probes have had the common determinant factor removed on full frames.

## Normalization and limit

Each $M_i$ costs one nominal power of $T$, and the moments cost $l+p$. Together with $a-r-p$ the total is $a$. The first moment must be simplified before discarding zero sites. For instance $X_j=0$ still allows a term linear in $u_j$ from a singleton. After simplification the first moment is independent of the perturbations except for the overall $T$.

For a term with $j$ prescribed labels and $e$ lost factors, the remaining coefficient is $(-1)^{m-j}(a-e)!/(2+j-e)!$ when $e\le 2+j$. Thus the extra sites with zero data contribute at order one in total when $e=1$, while each specified site only contributes at $e=0$ in the limit. The first term in (8) comes from differentiating the full determinant, which depends on the common shift. The centered coordinates alone would miss that term.

For $t=0$, appending two opposite vectors with zero auxiliary and scalar values keeps both constraints and all earlier terms fixed. First using the coefficient of the common shift removes second derivatives in the first moment. Then only a single transferred vector can enter the quadratic term. Rescaling a chosen site with inverse scaling of its auxiliary and scalar letters preserves all individual balanced monomials. A new centering site contributes no derivative of a higher moment. The skew Jacobian argument uses degree at least two. The last step uses positive scalar degree after removing one first moment, which is why the argument does not include order one.

Injectivity of the limit is used on a fixed formal space by taking a finite minor. Pointwise convergence for a chosen sequence of normalized vectors alone would require additional justification. Neither this argument nor the cubic computation excludes a kernel whose order grows with $a$.

## Integer checks and examples

The [direct calculation](direct.py) uses actual maximal and replacement minors, including the derivative of the last column. The [limit calculation](limit.py) uses the total vector degree as a bound on interpolation in each variable. The [certificate](ranks.py) clears the factor two from the second Taylor coefficient using $2\alpha$. The specified sites have multiplicity one and the remaining site type has multiplicity $a-1-n$. The test interpolates using the full determinant degree bound and also checks two arguments beyond that range. The verification of common roots uses positivity of **all** coefficients after shifting each gcd. Pseudorandom choices only select rows. A singular choice would require different rows and would never give a positive certificate by itself.

In (12) the condition $a>3r$ implies $K>r$, so the exponents are positive. If the first index is outside the colliding pair, the brackets also vanish. This gives order at least $K$ even if the second index belongs to the pair. The two surviving orders have equal signs since the total powers of the distinguished vectors are both $K$. The [family calculation](family.py) varies the two columns affinely and uses the bound $2a$ on total degree to verify the lower coefficients and the leading term. It uses products of power sums indexed by partitions of $r$.
