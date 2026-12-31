# Returning from independent profiles to mixed polynomials

Research draft of 31 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending. This appendix to the [comparison](Proof.md) uses the [sparse support lemma](Sparse.md).

## 1. The comparison of spaces

Let $a$ be large, $g=1$ or $2$, $b=a+g$, $a$ even, $c=a+2$, $d=2-g$. For $\lambda\vdash ab$ padded to $a$ parts write
$$
 \begin{aligned}
 q&=\lambda_2=a+s>c,\qquad f=q-c,\qquad N=\lambda_1-c,\\
 \kappa&=(c-\lambda_a,\ldots,c-\lambda_2)_+,\qquad
 \tau=(\lambda_2-c,\ldots,\lambda_a-c)_+,\\
 B&=|\tau|,\qquad \delta=(N,\tau),\qquad
 p=\ell(\kappa),\qquad r=\ell(\tau).
 \end{aligned}
$$
In particular $|\kappa|=ad+N+B$ and $\tau_1=f$. Let $K=\lfloor 2\cdot10^{-5}a\rfloor$ and assume $p,r+1\le K$. Put $S=[s_\lambda]h_a[h_b]$.

Use $a$ sites of degree difference $d$ in the mixed ring of [Sparse](Sparse.md), with $p$ positive and $1+r$ negative letters. In a monomial call a site occupied if it uses any negative variable. For $D>0$ assume $D+2B+1\le K$.

Consider the direct sum in Sparse, with the following restrictions on the site degrees. Use $k$ for the number of occupied sites, $m$ for the largest total negative degree at any single site.
$$
                 k\le D+2B+1,\qquad m+k\le 2D+4B+2.                \tag{1}
$$
On the sites of negative degree zero or one take the joint kernels as in that lemma. Write $S_{\rm sp}$ for the multiplicity at $\kappa,\delta$ in this direct sum after taking site invariants.

Let $M_\alpha$ be the independent profile multiplicities of the [moving-column argument](../past-column-two/Proof.md), §3. The profile consists of $a-1$ degrees $s-g+j_i$, $j_i\ge0$. Call it large if its largest degree is at least $D$ or at least $D$ of the $j_i$ are positive.

**Proposition.** Under these assumptions,
$$
                    S\le S_{\rm sp}+\sum_{\alpha\ {\rm large}}M_\alpha .
                                                                    \tag{2}
$$
The negative letters in $S_{\rm sp}$ still form a single alphabet with required highest type $\delta$. This is important for the transfer in the main proof.

## 2. Restriction to a slice

Use a $p$ by $a$ matrix $A=(A_i)$ for the positive variables and a row $z$ followed by an $r$ by $a$ matrix $V=(V_i)$ for the negative variables. Write
$$
       R'=\mathbb C[A,V]/(AV^{\mathsf t}),\qquad R=R'[z]/(Az^{\mathsf t}).
$$
Both are domains by [Sparse, §4](Sparse.md). Give positive and negative letters site weights $+1,-1$ respectively. By [mixed Cauchy](../mixed-center/Mixed.md), or the [quotient description](../reserve/Reserve.md), $S$ counts highest vectors $P$ of row types $\kappa,\delta$ in $R$, of weight $d$ at all sites and invariant under site permutations. Indeed the site representation is the dual of the polynomial representation of type $\lambda$ twisted by $\det^c$, with $c$ even. The positive and negative ranks sum to at most $a$. Adding any multiple of $z$ to each row of $V$ fixes $P$.

In $P$ put
$$
            z_i=1\ \ (1\le i\le a),\qquad V_a=0,\qquad
                       A_a=-\sum_{i<a} A_i .
$$
This gives a class $P_0$ in the analogous quotient on $a-1$ sites with variables $A_i,V_i$, modulo $\sum_{i<a} A_i V_i^{\mathsf t}$. This restriction is injective. In fact, in the localization at all $z_i$, site scaling followed by the row additions gives
$$
      P=\left(\prod_{i=1}^a z_i^{-d}\right)
          P_0\left((z_i A_i)_{i<a},
                   (V_i/z_i-V_a/z_a)_{i<a}\right).               \tag{3}
$$
The substituted matrices satisfy the smaller incidence equation because the original matrices satisfy both larger equations. The right side is well-defined on classes. The localization is injective.

On $a-1$ sites decompose $P_0$ by site weights $d+j_i$. They have $j_i\ge0$ by direct substitution on a representative of weight $d$ per site. The dropped $A_a$ can only add positive variables to the other sites. The equations preserve the weights. The total weights give $\sum j_i=N+d$. The class is highest of types $\kappa,\tau$ in the two sets of rows, and invariant under the remaining site permutations.

At a multiset of these weights the dimension available is exactly $M_\alpha$. To see this, take the mixed site representation of highest weight $(\kappa,0,\ldots,0,-\tau_r,\ldots,-\tau_1)$ in rank $a-1$. Twisting by $\det^f$ gives
$$
                        \sigma=(q-\lambda_a,\ldots,q-\lambda_2)
$$
and weights $f+d+j_i=s-g+j_i$. The permutation character becomes $\operatorname{sgn}^f=\operatorname{sgn}^q$. Keeping one ordering and taking its stabilizer character is equivalent to taking the character on the orbit of orderings. This is precisely the independent profile from the moving-column argument. It follows that projection to all large profiles costs at most their sum in (2).

We must still show that the kernel of this projection lies in the sparse part of $R$. Small support for a polynomial on the slice alone would not imply this without controlling the denominators in (3).

## 3. Clearing one denominator at a time

Suppose that all large projections vanish. Choose representatives of the remaining components of $P_0$ in their own site weights and their row degrees. They have total $V$ degree $B$. Formula (3) represents $z_a^{d+B}P$ by a polynomial $Q\in R'[z]$. Indeed if $t_i$ factors of $V_i$ choose the second summand in (3), the exponents of $z$ are
$$
                      j_i+t_i\quad(i<a),\qquad B-\sum_{i<a}t_i
                          \quad(i=a).
$$
For the variables $z_i$ with $i<a$ only, let $k_0$ count the positive exponents and $m_0$ denote their maximum, with zero for an empty list. Thus
$$
                       k_0\le D+B,\qquad m_0+k_0\le 2D+2B.          \tag{4}
$$

Suppose $Q$ represents $z_a^e P$ with $e>0$ and satisfies (4) termwise. Write $Q=Q_0+z_a Q_1$ with $Q_0$ independent of $z_a$. Modulo $z_a$, this gives
$$
                 Q_0=0\qquad\text{in}\quad
 R'[z_1,\ldots,z_{a-1}]/\left(\sum_{i<a} A_i z_i\right).
$$
Apply the relation statement of [Sparse, §4](Sparse.md) to the variables indexed by $[a-1]$ over $R'$. There is an identity in the polynomial ring
$$
                 Q_0=\sum_v\left(\sum_{i<a} A_{vi}z_i\right)G_v
$$
with all $G_v$ satisfying (4). In $R$, the parenthesis is $-A_{va}z_a$. Hence $Q_1-\sum_v A_{va}G_v$ represents $z_a^{e-1}P$, since $z_a$ is a nonzerodivisor. This preserves (4). All replacements may be taken homogeneous in the site weights and row degrees, by projecting to the desired components. They never increase the total $V$ degree.

After $d+B$ iterations there is a polynomial representative of $P$ satisfying (4). The exponent of $z_a$ was at most $B$ initially, and its positive exponents decreased by one on each division. Terms introduced from $Q_0$ have exponent zero there. Thus the final representative uses no $z_a$. Lifting the coefficients of $R'$ to polynomials of their own degrees and counting the $B$ occurrences of $V$ increases the support and maximum by at most $B$ each. This gives (1).

## 4. Keeping the singleton kernels

In the representative just obtained, take a term of maximum support. Fix its sites of negative degrees at least two, including their degrees, and group all terms of this support with those data. On the remaining sites project the part with degrees zero and one orthogonally to the common contraction kernel of Sparse. Use the factorial metric separately for these data, keeping the other factors unchanged.

The discarded part is a sum of images of the adjoint contractions on the remaining sites. In the polynomial ring an adjoint multiplies by a sum of products of a positive and a negative letter, retaining just the terms inserting at an unoccupied site. Restoring the full sum over all sites gives zero in $R$. Thus the discarded part can be replaced by the negatives of the terms inserting at an already occupied site, including those of degree at least two. Such terms have support smaller by one and largest degree increased by at most one. In particular both bounds in (1) are preserved.

Continue in descending order of support. The resulting representatives belong to the stated direct sum. That sum is stable under both letter groups and permutations. Its image contains $P$, and we may take the required invariants and highest components by complete reducibility. This bounds the dimension of the kernel by $S_{\rm sp}$. Together with §2 it proves (2). $\square$
