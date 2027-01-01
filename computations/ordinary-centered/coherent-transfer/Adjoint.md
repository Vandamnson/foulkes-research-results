# Checks on the quotient-bundle and contraction step

This note checks [the contraction](Contraction.md) in formulas. It uses $b=0,1$, $1\le k\le m\le q-b$, $Q=q-k$, and the same degree and support inequalities. Fix the standard Hermitian inner product on $g=\mathbb C^q$ and make the ordered basis wedges orthonormal. All inner products are used only for the adjoint computation, and all algebraic maps are complex linear.

## Projection on sections

For $b=1$, write $C_j(\omega\otimes x)=\iota_x\omega$ on $\bigwedge^j g^*\otimes g$. Its adjoint is
$$
             I_j\theta=\sum_a e_a^*\wedge\theta\otimes e_a,\qquad
                         C_j I_j=(q-j+1)\operatorname{id} .
$$
For $j=0$ omit this operation. The traceless subspace $T_{j,1}$ is the orthogonal complement to $\operatorname{im}I_j$. Its projection is
$$
                    P_j=1-\frac{I_j C_j}{q-j+1}.
$$
On a $k$-plane $U$ the image of $I_j$ evaluated on $j$ vectors of $U$ is a linear combination of those vectors, so it projects to zero in $g/U$. The map of constant tensors onto sections is therefore evaluation after $P_j$. For $j\le k$, the weight for $\bigwedge^j\mathcal U^*\otimes\mathcal Q$ is $(1^j,0^{q-j-1},-1)$ in the dual convention. It is dominant. By the [Grassmannian theorem](https://users.ictp.it/~ssinha1/A_Borel_Weil_Bott_theorem_of_Quot_schemes_on_P%5E1.pdf#page=10) the global sections are precisely the corresponding irreducible. In the constant space this is $T_{j,1}$ by the two Pieri factors. Evaluation is nonzero there, by testing $e_1^*\wedge\cdots\wedge e_j^*\otimes e_q$ on the first $k$ coordinates. This proves the identification. For $b=0$ it is just exterior evaluation and $P_j=1$.

## Resolving the ideal

For each color $a$, let $L_a$ be the direct sum of the allowed exterior powers $\bigwedge^t g$, with their natural parity. The invariant algebra in that color is the graded symmetric algebra of $L_a$. Locally split off the generator subspace $\bigoplus_t\bigwedge^t U$ at a plane $U$. Tensor the Koszul complexes of each generator as in [the local calculation](Contraction.md#2-lifting-the-sections-in-the-incidence-ideal), take the fixed multidegree and omit the degree-zero free term to resolve the image ideal. The count of generators in positive colors is at most the number of positive scalar marks, hence at most $s$. At the free color zero the exterior powers start in degree two. In any basis monomial of a term with $j$ generators, at most one free generator can use only the first two basis directions of $U$, because it must then be the quadratic on these two directions and the Koszul power on this generator is alternating. Consequently the highest weight $\lambda$ of any constituent of the generator part satisfies $j\le1+s+\sum_{i\ge3}\lambda_i$.

After tensoring by $\det\mathcal U^*\otimes\bigwedge^b\mathcal Q$, the shifted first entries of Borel–Weil–Bott are, in reverse order, $Q+i-\lambda_i$. With $b=1$ the later entries are $Q-1,\ldots,1,-1$, so the only possible crossing other than crossing all $Q$ later entries is to land at zero, costing $Q-1$. With $b=0$ only full crossings are possible. Since $j\le H<3(Q-1)$, nonzero cohomology at degree $j-1>0$ would require $j\ge Q$ and at most two crossing first entries. For $i\ge3$ we then have $\lambda_i\le3$ from $i=3$ and monotonicity. Hence $j\le1+s+3k<Q$. This is impossible, giving the vanishings needed for surjectivity on global sections.

## The adjoint factors through one whole label

For an alternating $m$-form $\omega$ define $\Delta_{k,m-k}$ by
$$
      (\Delta_{k,m-k}\omega)(x_1,\ldots,x_k\,;\,z_1,\ldots,z_{m-k})
                =\omega(x_1,\ldots,x_k,z_1,\ldots,z_{m-k}).
$$
Thus $\Delta$ is the adjoint of exterior multiplication. Applied to $T_{m,b}$ it already lands in $T_{k,b}\otimes\bigwedge^{m-k}g^*$, after reordering factors. For $b=1$ this follows from
$$
       (C_k\otimes1)\Delta_{k,m-k}
                        =\Delta_{k-1,m-k}C_m,
$$
which simply evaluates the first argument. Therefore the section in (2) of [the contraction](Contraction.md) is represented by $\Delta F$ with no correction from the trace projection.

Represent the graded symmetric power on each color as the invariant subspace of its tensor power, using the graded permutation signs. The multiplication $M_{t,a}$ by one generator of degree $t$ in color $a$ is the inclusion in the first label of that color followed by orthogonal averaging. Its adjoint extracts precisely the degree-$t$ part of that label, treating it as a separate $\bigwedge^t g$ factor. This choice normalizes multiplication compatibly with the free graded-commutative algebra. At a fixed plane $U$ the map on sections induced by multiplication of the tautological generator is represented, up to orientation convention, by
$$
   B_{t,a}(\theta\otimes x\otimes R)
       = \sum_{|I|=t}
             P_k(e_I^*\wedge\theta\otimes x)
                          \otimes M_{t,a}(e_I\otimes R),
$$
where $x\in\bigwedge^b g$, $\theta\in\bigwedge^{k-t}g^*$ and the remaining $m-k$ negative positions are suppressed. Indeed on a basis $u_1,\ldots,u_k$ of $U$, expansion of $(e_I^*\wedge\theta)(u_1,\ldots,u_k)$ and summation over $I$ produces the alternating sum of $t$-fold subwedges of the $u_i$ weighted by $\theta$ on the complementary arguments. This is precisely the natural identification $\bigwedge^{k-t}\mathcal U^*=\det\mathcal U^*\otimes\bigwedge^t\mathcal U$. The $x$ factor projects to the quotient when present.

Now $P_k$ is self-adjoint and fixes $\Delta F$. The adjoint of $(e_I^*\wedge-)$ is contraction by $e_I$, taking the indices in their given order. Evaluating on arguments gives
$$
           (\iota_{e_I}\otimes1)\Delta_{k,m-k}
                  =\Delta_{k-t,m-k}\iota_{e_I}.
$$
Consequently, with $\mathcal D_{t,a}$ denoting contraction of the entire extracted label from $M_{t,a}^*$ into the original $m$-form, we have
$$
          B_{t,a}^*(\Delta F)
              =(P_{k-t}\otimes1)\Delta_{k-t,m-k}\mathcal D_{t,a} F .
$$
In particular $\mathcal D_{t,a}F=0$ for all $t,a$ implies $\Delta F$ is orthogonal to the entire sum of images. Since it belongs to that sum by the global section calculation, it is zero, hence $F=0$. This gives the claimed detection. No choice of a left inverse on the ideal bundle, compatibility of inner products with nonunitary group elements or assumption of injectivity of a single contraction is required.
