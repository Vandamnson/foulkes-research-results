# Internal mathematical review

This record gives checks of the [argument](Signature.md) and points to audit independently. The manuscript is a research draft.

## The restricted domains

* Individual inverse transfers act on labeled slots. In a kernel vector the summand that moves a particular low slot is a sum of terms leaving that slot alone. This argument is required before asserting that all its low slots stay in $K$. It uses the full equation in the original space. A projection to the domain would lose this implication.
* With injective multiplication the gradient comparison is an equality of vector-valued tensors, since both sides have their low slot in $K$. Swapping a high and a low slot after lowering the degree preserves their common degree. The extra letter then connects every individual tensor position by transpositions, which rules out full alternation.
* In (5) orthogonality is in degree $a$. Its use after differentiation follows by adjunction with multiplication by $x$. Equation (7) uses the compression of $I+x\partial_x$ to $K$. No invariance under this operator is required. Equality at the top eigenvalue would force every slot into one line on a fully alternating vector.
* In the monomial recursion the last pure power is retained even at odd degree. Until the last letter it contributes zero exponent for the current letter. The density comes from the first positive exponent in a weak composition. For fixed prefix length the tail probability beyond exponent $M$ is bounded by the prefix length divided by $M$.

## The compressed form

* Equation (9) is used at pair total at most $d$. This guarantees both the factor $x(u)$ in the inverse image and the divisibility at nonzero steps. The step goes from $(p,q)$ to $(p-1,q+1)$. In the Fischer normalization, the $x$ variables contribute the squared factor $1/((a-p)(d-q))$ after division by $a-p$ in the operator. Projection can be inserted between steps since the second degree can only increase.
* For the unrestricted first slot the initial pair bound is instead $2t+1$. It follows only after using (3). At $a=3,t=1$ this exceeds $d$, so the general triangular proof cannot be used there. The exceptional component is forced to be a symmetric polarization of a cubic. At least two low slots have transverse degree one, contradicting alternation.
* In the negative sign argument first split off $n=2t$ **before** decomposing by the two-slot group. That group does not preserve the separate bounds. In the remaining totals the odd indices satisfy $1\le r\le n<d$. The two possible second rows after multiplication are disjoint between different odd indices. Orthogonality uses the unitary slot action for the Fischer product.
* In (13) the two squared norms are split by bidegree separately. The difference contains $p-q$, which vanishes only after using the swap. The sign is strict at $a=3t$, including at top total where the triangular inverse contributes just the swap. The two signs give the inertia by dimensions, without identifying invariant eigenspaces.
* Specializing the common factor requires a nonzero diagonal evaluation. A full rank minor at zero first proves full rank at some nonzero parameter. Equivariance identifies all the nonzero parameters. For the forward map the specialization is made on the original input before differentiation.
* The change of sign in Section 5 holds for every odd $a\ge5$ in the relevant dimension. It uses only $r<d$ and absence of $x$, so (12) is applicable even beyond the triangular range. This shows failure of one sign argument, without producing a kernel.

## Scope and computation

Equation (15) uses the normalized projection on the $a$ low slots. A tensor already alternating in the last $a-1$ slots is projected by a signed sum of $a$ coset representatives divided by $a$. The factor in $A_1+aP$ is therefore $a$. The scalar equation (16) follows by the projection identity and has no converse asserted.

[Signature checks](signature.py) use products of monomial factorials, omitting the common wedge factor $a!$. The alternating and complementary bases within a set of distinct monomials have the same diagonal metric on its different order choices. Repeated monomials across the first and low slots contribute only to the complement. The code uses fraction-free leading principal minors separately on each restriction. The comparison of two inverse formulas is limited to pair total at most $d$.

[Full-target tests](unrestricted.py) use a nonzero integer scaling of the inverse, tested by forward composition in [reverse.py](../exterior-transfer/reverse.py). Full column rank modulo the checked prime 10009 proves full column rank over the rationals. The sign reversal check differentiates the inverse of every alternating input pair in three transverse letters. The small kernel witness is the marked wedge from [the earlier note](../exterior-transfer/Exterior.md#6-rank-and-scope).

[Projection tests](projection.py) build $A_1$ by differentiation and $aP$ by exterior multiplication and expansion. They check the matrix identity in (15) on every column and use modular lower bounds with verified rational null vectors for both nullities. The tested matrices have at most 592 rows or columns. The scaled inverse at these values has entries bounded by $60\sum_{r=0}^{3}\binom4r\le900$ by the exchange formula, sufficient for the signed 64-bit matrix products.

Injectivity on an individual domain is weaker than injectivity on its linear span with others. This is why the application to a whole multiplicity space in Section 6 checks every monomial of its highest weight. No assertion about the full ordinary conjecture follows from total rank alone.
