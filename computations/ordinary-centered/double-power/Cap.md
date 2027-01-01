# Using the full degree cap in the dual

Work over $\mathbb C$ with the notation of [Powers](../simultaneous-powers/Powers.md). The following variant removes the scalar isolation step. Put
$$
       B=a+k,\quad K=k-1,\quad q=\nu_1,\quad l=\ell(\nu),
       \quad n=b=a+1,\quad p=B-q,\quad n-q=p-K\ge1 .
$$
Let $V=V_n$ be the sum-zero representation on $n$ sites. We use the centered restriction of [Height](../staircase-contractions/Height.md). Let $Y$ be the dual cokernel of the degree-$a$ capped restriction to the unrestricted centered space of highest type $\rho=(B,\nu)$ on $a$ sites. A member of $Y$ pulls back to a functional on $U_n(\rho)$ vanishing on the capped space. This pullback is injective by unrestricted surjectivity.

## 1. A filtered expansion

In the uncentered polynomial ring on the $n$ sites take the list of coefficients of all monomials having degree at least $n=a+1$ in some site. On the subspace $U_n(\rho)$ of symmetric translation-invariant highest polynomials, the kernel of this list is exactly the capped space. Hence every pulled-back functional is a linear combination of these coefficient extractions on $U_n(\rho)$. Choose such an expression linearly in the functional, by splitting a surjection of finite-dimensional vector spaces in the fixed total degree. Mark one site of degree at least $n$ for each term. Averaging the expression and its marks over site permutations preserves the functional.

Now apply the averaged expression to products of initial minors before averaging the products themselves. The result is the same functional $G$ on the exterior columns as in [Height](../staircase-contractions/Height.md). Group the terms by their marked label $z$, writing $G=\sum_z G_z$. This family is equivariant under the permutations of the sites. Each individual $G_z$ satisfies all the exchanges of the initial minors, since the exchanges are identities of polynomials before averaging.

Put the $p$ singleton inputs on the short diagonal $y\in V$. In a single minor of any height each site can occur to degree at most one, by alternation. Thus at most $q$ of the marked occurrences can come from nonsingleton columns. Each of the remaining marked occurrences contributes the scalar coordinate $\ell_z(y)$. It follows that
$$
           G_z=\sum_{j=0}^K \ell_z(y)^{p-j}
                      R_{z,j}(\pi_z y),                            \tag{1}
$$
where $\pi_z$ projects onto $H_z=\ker\ell_z$ along $v_z$, and the coefficient is scalar homogeneous of degree $j$. The factors from the $q$ nonsingleton arguments are implicit.

The expansion of each chosen $G_z$ along this projection is unique. The family of summands need not be intrinsically determined by $G$. This causes no problem: the linear choice above embeds $Y$ into the space of these families, since summing the family recovers $G$, and averaged products of minors span $U_n(\rho)$. Filter this embedding by $j\le t$ in (1), for $0\le t\le K$.

On the associated quotient at $t$, abbreviate $R_{z,t}=R_z$. In each nonsingleton column one has $\ell_z\wedge R_z=0$. Indeed take $t$ short inputs in $H_z$. The surviving short tensor is a multiple of $\ell_z^{p-t}$ times the evaluation of $R_z$ on these inputs. There is at least one free short slot since $p-t\ge n-q\ge1$. Exchange that slot against the column, exactly as in [Height](../staircase-contractions/Height.md). Thus the top coefficient factors through contraction by $\ell_z$ in every nonsingleton column. Its remaining transverse arguments factor through the Cartan component $S_\nu H_z$, by the initial-minor calculation of [Defect, Section 1](../simultaneous-powers/Defect.md). Consequently each associated quotient embeds by any one marked label in
$$
             \left(\operatorname{Sym}^t H_z^*
                         \otimes S_\nu H_z^*\right)^{
                                    \mathfrak S_{\Omega\setminus\{z\}}}.
$$
The covering test for the entire $G$ is unchanged. This recovers all the filtration and exchange properties needed in [Powers](../simultaneous-powers/Powers.md) without any lower bound on the free short slots after isolating a summand by extra star edges.
