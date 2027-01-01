# Reducing the excess with a determinant

We use the notation of [Caps](Caps.md). Let $T_r$ act on $m\ge2$ labelled donors of degree $b$, taking $k=b+d$ letters with $r_i\ge d\ge1$. Then $b\ge(m-1)d$. Write $c=(m-1)(d-1)$.

**Proposition.** If
$$
         \lambda_1\ge b+d,\qquad \lambda_m\ge c
$$
then dividing highest vectors by the $c$th determinant power embeds the kernel of $T_r$ at $\lambda$ in the kernel at
$$
        b'=b-c,\qquad r'_i=r_i-d+1,\qquad
                         \lambda'=\lambda-(c^m).
$$
The new total is $b'+1$. This has two consequences.

* At $b>(m-1)d$ the transfer is injective on the whole indicated type.
* At $b=(m-1)d$ the orders are all $d$. If $c$ is even the transfer is injective on symmetric inputs of the indicated type. If $c$ is odd the same statement holds for alternating inputs.

In these claims, the hypothesis on $\lambda_m$ is separate from the width test. The [three-donor argument](Three.md) removes that last-part hypothesis for three donors.

## Proof

Use $m$ letters to test the highest vectors, padding the alphabet if necessary. Their length is at most $m$ by Pieri. By matrix Cauchy the last-part assumption makes every highest vector divisible by the stated minor power, with quotient of type $\lambda'$ and individual degree $b'$. Dehomogenization makes the determinant a volume form $\Delta$ on the $m-1$ difference directions in $H$. Thus $G=\Delta^c G'$ in the notation of [the cap test](Caps.md#2-a-test-for-transfers-in-all-degrees).

The width assumption excludes the full set from the sum in (3) of Caps. Write the vector $G$ in the kernel as a sum of highest vectors of the same type $\mu=(\lambda_2,\ldots,\lambda_m)$ in the separate ideals for proper $S$. This is possible by complete reducibility for the letter group. Each is divisible by $\Delta^c$ since $\mu_{m-1}\ge c$.

For $|S|=s\ge2$, $\Delta$ has degree exactly $s-1$ in $H_S$ relative to any complementary directions. Thus dividing a summand in $I_S^{\beta(S)+1}$ by $\Delta^c$ leaves order at least
$$
           \beta(S)+1-c(s-1)
              =\beta'(S)+1+(m-1-s)(d-1)
              \ge\beta'(S)+1 ,
$$
where $\beta_i=b-r_i$, $\beta'_i=b'-r'_i$. The equality follows from $\beta_i-\beta'_i=(m-2)(d-1)$. The set $S$ is proper, so $s\le m-1$. By the converse in the cap test this puts the quotient in the new kernel.

If $b>(m-1)d$ then $b'\ge m$, and the [positive-profile theorem](Proof.md) leaves only the rectangle. This cannot occur since $\lambda'_1\ge b'+d>b'$. At equality $b'=m-1$ and the permutation character changes by $\mathrm{sgn}^c$ under division. The [linear-factor classification](../three-donors/Proof.md) on symmetric inputs again leaves at most a rectangle, excluded by the same argument.
