# Binary support at the quadratic minimum

Assume the reduced odd case of [Theorem](Theorem.md), with $q,r,l$ fixed, $c=o(a)$, $t^+\ne\varnothing$ and $x\le E(t)$. Put $p=|\rho|=O(a)$, $K=(\alpha_1-\alpha_2)/2$ and $L=\alpha_2$. For source and target use
\[
        (n,f,\eta)=(a,b-c,\beta),\qquad (b,a-c,(c^q,\beta)),
                   \qquad u=|\eta|=o(a).
\]
Take the [mixed binary formula](../retained-sites/Theorem.md), with positive alphabet $P$ of length $r$, deficit alphabet $Y$ of length $l$ or $l+q$, and binary letters $X=(z,z^{-1})$. The formula uses the three prefactors
\[
     \prod_{x\in X,i}(1-P_i/x)
     \prod_{x\in X,j}(1-xY_j)
     \prod_{i,j}(1-P_iY_j)
\]
of chosen degrees $i_P,i_Y,i_0$, and the exterior power of $n$ sites. Their degrees are bounded by constants because the alphabets have fixed length.

## 1. Products to be bounded

For $i,j\ge0$, a site of type $(i,j)$ contributes
\[
               U_{f-i+j}\otimes W_{ij},\qquad
        W_{ij}=\operatorname{Sym}^i P\otimes\operatorname{Sym}^jY .
\]
Omit negative degrees. At count $b_{ij}$ use exterior Cauchy with a partition $\kappa_{ij}$ of $b_{ij}$ to get
\[
              \mathbf S_{\kappa_{ij}} U_{f-i+j}\otimes
                                  \mathbf S_{\kappa_{ij}'} W_{ij}.
\]
The uncolored group $(0,0)$ has count $R$ and binary label $(1^R)$. We use this actual exterior power, without passing to the complement. Write $\delta_-$ and $\epsilon_-$ for the small singleton labels $\kappa_{10}'$ and $\kappa_{01}'$. All products below have nonzero small coefficient at $s_\rho(P)s_\eta(Y)$, after including the indicated prefactor representation and removing its sign.

Call a product **relevant** if its highest binary weight $M$ is at least $2K$. Products failing this condition contribute zero to the requested multiplicity. For a partition $\tau$ let $n(\tau)=\sum (i-1)\tau_i$. By principal specialization,
\[
     M\le nf-p+u+2i_P-2\sum_{i,j} n(\kappa_{ij}),\qquad
              nf-p+u=\alpha_1+\alpha_2 .
\]
Indeed the positive and deficit degrees left on sites are $p-i_P-i_0$ and $u-i_Y-i_0$. The prefactor has highest binary weight at most $i_P+i_Y$. In particular
\[
                         \sum n(\kappa_{ij})\le L+i_P.              \tag{1}
\]

## 2. The individual monomial counts

Choose a term of small torus weight $(\rho,\eta)$ in the product. Such a term exists because the requested Schur coefficient is positive after removing the sign. In each $W_{ij}$ the monomial letters are indexed by pairs $(I,J)$ of lists of nonnegative integers, with $|I|=i, |J|=j$. Choose the weight on these individual letters in $\mathbf S_{\kappa_{ij}'}W_{ij}$ and call its counts $b_{I,J}$, distinguishing list indices from scalar indices. Within a type the counts sum to $b_{ij}$. Write $v_{ij}$ for these counts sorted decreasingly. The label $\kappa_{ij}'$ dominates $v_{ij}$ by the semistandard tableau description of Schur weights.

For partitions $d\unrhd v$ of the same size,
\[
     \sum_s\binom{d_s}{2}-\sum_s\binom{v_s}{2}
                  \ge \tfrac12\sum_s(d_s-v_s)^2 ,
\]
since $\sum_s v_s(d_s-v_s)\ge0$ by summation by parts. Apply this to every type using $n(\kappa)=\sum_s\binom{\kappa'_s}2$. Put $y_I=b_{I,0}/a$ for counts with no deficit, so $\sum y_I=1+o(1)$ since at most $u=o(a)$ sites can carry deficits. The missing positive degree vector
\[
                        d_{\rm miss}=\rho/a-\sum_I I y_I
\]
is entrywise nonnegative. From (1) we obtain
\[
   \tfrac12\sum_I y_I^2
        +\frac1{2a^2}\sum_{i,j}\|\kappa_{ij}'-v_{ij}\|_2^2
                                      \le x+o(1).                  \tag{2}
\]
Here the terms linear in the counts have total size $O(a)$ before division by $a^2$. The omitted squares for $J\ne0$ are nonnegative.

Substitute (2) of [Theorem](Theorem.md) for the first term on the left. This gives
\[
 \begin{split}
   E(t)+w\cdot d_{\rm miss}+\tfrac12\sum_I(y_I-z_I)^2
      &+\sum_I(w\cdot I-A)_+ y_I\\
      &+\frac1{2a^2}\sum_{i,j}\|\kappa_{ij}'-v_{ij}\|_2^2
                                       \le x+o(1).                 \tag{3}
 \end{split}
\]
All extra terms are nonnegative. Thus if $x<E(t)$ there are no relevant products eventually.

## 3. Consequences at equality

Now $x=E(t)$ and every extra term tends to zero. All the following estimates are uniform over relevant products, by (3) or by taking a hypothetical violating sequence of products.

* The uncolored count satisfies $R/a\to A\in(0,1)$. At every nonzero index $I$, $b_{I,0}/a\le A-\min_i w_i+o(1)$. At deficit indices the counts are at most $u=o(a)$. By the last term of (3), every nonempty nonzero type has
\[
         \ell(\kappa_{ij})=(\kappa_{ij}')_1\le (A-\zeta)a
\]
for some fixed $\zeta>0$, which we take smaller than $A/2$. In particular $(\delta_-)_1\le (A-\zeta)a$. This argument allows all ties in the limiting means.
* Every occupied type has $i+j=o(a)$ uniformly. Indeed $j\le u$. A type with $i\ge\varepsilon a$ containing any site without deficit would cost a positive constant in the fourth term of (3). A site of that size with a deficit would force a positive cost in $w\cdot d_{\rm miss}$.
* Consequently every numerator length $f-i+j+1+\mathrm{column}-\mathrm{row}$ in the principal specializations lies in $[\zeta_1 a,C a]$ for some $\zeta_1>0$. This uses $A<1$ also for the uncolored exterior factor. Each nonzero type has binary degree $a+o(a)$.
* For an unmarked relevant product (all prefactors constant), $H=M/2-K=L-\sum n(\kappa_{ij})$ is $o(a^2)$ by (2)–(3) and the lower bound on the sum used in (2). Also $H\ge0$ by relevance.
* The number of types present is $O(a^{2/3})$. At total degree up to $\lceil a^{1/3}\rceil$ count the integral pairs. At larger degrees use the total budget $p+u=O(a)$. In a partition of size $m$ at most $\sqrt{2m}$ boxes have any one fixed hook length. Hook sizes decrease strictly in each row and column, and $v$ boxes in distinct rows and columns require at least $v(v+1)/2$ boxes in the diagram. By Cauchy–Schwarz, the number of occurrences of any given hook length across all the binary labels is $O(a^{5/6})$.

The separation between $R$ and the positive singleton label is crucial. Removing a bounded number of positive letters into a prefactor increases the uncolored staircase more than it can decrease the singleton staircase. The exact use of this fact is in [Boundary](Boundary.md).
