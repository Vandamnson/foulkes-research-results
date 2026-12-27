# Internal review

27 December 2026. This review accompanies the [draft](Proof.md). Independent review and formal verification are pending.

## Scope and representation

The equivalence concerns the [initial equation](../fixed-order/Proof.md#2-the-polynomial-to-be-tested), which is necessary for a lost vector. Establishing an injective projection from the original domain of the ordinary conjecture for all shapes would require further work. In particular this note does not address a general gap $b-a$.

* Reducing the common argument to $e_1$ is valid on highest vectors because of the row operations and homogeneity. The freedom to add its multiples to $z$ is a property of the leading coefficient. At a later coefficient the reduction would require another argument.
* The $a$ longest columns of the transverse diagram include empty columns as needed. Completing each initial minor by the last coordinate columns uses only the designated columns in $B$. The remaining short minors use $U,Z$. This keeps the count at most $a$ in the projection, even if the total degree of the dual letters exceeds $a$.
* The rank-one change in a minor has no terms of order higher than one in its denominator. This is why the homogeneous expression in (5) is polynomial. The derivative calculation is [the content formula](../receiver-support/Proof.md#4-the-substitution-and-its-spectrum) for a direct sum of standard letters. The output strip occupies every column or has multiplier zero. The scalar is nonzero on $(a,\gamma)$ when that type fits.
* The deletion sign uses $\Delta$ formed by deleting site zero. The sign from changing all donor parameters to their negatives is separate. The power at the omitted site is $2+|A|$ and its factorial compensates exactly for the ordinary derivative. The common vector $Z$ has to be substituted before differentiating in $w$.

## Frame and quotient

The rank completion uses $l+h\le m$ and only the rows of $U$ must annihilate $x,B$. The first row remains free. The full frame need not be centered. In the scaling check, all summands of (1) have common weight $a-1$ at every site after rescaling the direction coordinates inversely. The homogeneous representatives of (3) have instead weight one per site. This permits the passage from $x=\mathbf1$ to the quotient by (2). The ideal is radical by the displayed leading terms, so a change of representatives giving zero on the chart indeed vanishes in the quotient.

The individual injectivity proof varies the common shift first. It then uses the full frame to free the direction variable. The first transfer must act on $z$ before the other transfers in the norm argument. The product is unchanged because the operators commute. The critical transposition value uses $d-1=a-2$ off-diagonal positions per receiver and the factor $\operatorname{sgn}^{a+1}$. It tests the average only after embedding and imposing the relations.

## Checks and their limits

1. The [substitution test](substitution.txt) compares complementary determinants directly with homogeneous rank-one substitutions. It checks the receiver identities on individual balanced terms, before averaging in the old sites. Each receiver is tested at $r+1$ distinct values of its own direction parameter for polynomials of degree at most $r$, and each list of values is nonconstant. The tests include positive and negative rows together, with a shared $Z$ factor. These terms are not claimed to be realized by alternating inputs separately.
2. The [spectrum test](spectrum.txt) uses the row replacement action on minors, independently of coefficient extraction. It checks both the predicted multiplier and the vanishing of the top product for nonempty shapes, avoiding evaluations at zeros of the test vectors.
3. The [exchange calculation](exchange.txt) uses actual leading polynomials from the [elementary symmetric construction](../maximal-moments/Proof.md#7-counting-many-orders-at-a-single-weight). It works directly in the frame variables. Averaging over site permutations gives the diagonal and ordered cross terms with different denominators. In particular the cross matrix in the record is scaled by $d(d-1)$ relative to the transposition pairing. The total matrix is positive definite in the example. The sign of an individual cross term depends on the inner product. No uniform gap follows.
