# A reserve of copies from two equal top degrees

Local draft for review. This continues [the bound for the detection loss](Detection.md). Use $p\ge12$, $r=p-2$, $M=2r+\delta$ and $\delta\in\{3,0\}$. The two values describe the adjacent step and the first later step respectively. Here all comparisons among characters are coefficientwise.

## 1. Constructing a lower bound

On $p$ centered sites in degree $M$, form the restriction kernel and reduce by $\mathcal D_r$ on the first $r$ positions. For each $d\ge3$ such that $k=M-2d-r\ge0$ we have $k<r$. Reserve two positions of degree $d$. On the other $r$ positions use positive polynomials of degree $r+k$ with all site degrees below $d$. Take the quotient on these independent sites by the full polarization there. Its invariant character is
\[
\begin{split}
  L_{r,k,d}=\sum_{\ell=0}^{k}
   \Big(&h_{r-\ell}\,[h_\ell[h_2+\cdots+h_{d-1}]]_{k+\ell}\\
        &-h_r\,[h_\ell[h_1+\cdots+h_{d-2}]]_{k}\Big).
\end{split}\tag{L}
\]
Here square brackets with a subscript extract degree. Indeed $\ell$ is the number of nonsingletons. The second line comes from multipliers of total degree $k$ using precisely these $\ell$ positions. Their product with the donor is injective by S Section 4.4 on independent sites, where S is [the cap separation manuscript](../cap-separation/Separation.md). Invariance follows by averaging. These statements hold separately for each multiset of degrees, since the ideal is multigraded.

On the two reserved positions polarize a form of degree $2d$ equally between them. Choose representatives from an equivariant complement for (L), then average over all positions and center. The result is positive on every site. In coordinates $z_1,\ldots,z_r,u,-u-\sum z_i$, extract degree $2d$ in $u$. Only the two reserved positions can contribute, with a common nonzero factor of sign $(-1)^d$. The coefficient recovers the original form at $u$ times the low-position class. This proves independence modulo $\mathcal D_r$ at each $d$ and jointly, by testing the largest $d$ first. Thus the available character includes
\[
                       R_{p,\delta}=\sum_d h_{2d} L_{r,k,d}.         \tag{R}
\]
In particular this character is also available in $Z_{p,M-p}$, as the full $p$-position ideal reduces to zero modulo $\mathcal D_r$.

## 2. Bounding the required copies

Write $U_p^*$ for the character (U) of [the detection bound](Detection.md) with the hooks removed, and $\omega=(p-1,p-2)$. Define $W_p=U_p^*+2s_{(p-1,2)}h_{p-3}$. We use the following two sufficient charges in degree $M$.

* For $\delta=3$ give each shape $\theta$ one charge of $[s_\lambda]U_p^*$ for every $\lambda$ obtained by deleting one box from $\theta$. Add one if $\omega\subseteq\theta$.
* For $\delta=0$ and $\theta_2\ge2$, give it a charge of $[s_\lambda]W_p$ for every $\lambda$ containing $\theta$ with two additional boxes. Add one if $\theta\subseteq\omega$. For $\theta_2<2$ give it zero.

Denote the resulting character by $A_{p,\delta}$. Each shape is counted once per source shape regardless of the order of deletions. Every shape requiring a charge has second part at least two, length at most five and at most five boxes after its second row. This follows directly by Pieri in (U). For the product $h_2 h_r s_{(r-2,2)}$ start with the two-row shape and add the $r$ strip before the two strip. The first strip can put at most two boxes in the third row, and the second adds only two boxes in all.

These charges have the following consequences.

1. At the adjacent step,
\[
        h_{p+1} A_{p,3}\ \ge\
                  h_{p+2}U_p^*+h_{p+3}s_\omega .                 \tag{1}
\]
Fix the final shape $\mu$. If it comes from a source $\lambda$ by adding the indicated horizontal strip, take one or two of those boxes first, respectively, keeping a partition at each stage. This gives a charged $\theta$ whose remaining strip to $\mu$ has size $p+1$. Each source requests its own multiplicity once by Pieri. Even if two sources choose the same $\theta$, both charges are present.
2. At the first later step, for $|\mu|=3p-3$ and $\mu_1\ge p+1$,
\[
        h_{p+1} A_{p,0}\ \ge\
                  h_{p-1}W_p+h_p s_\omega                        \tag{2}
\]
on this set of types. Here enlarge the last strip by removing two or one more boxes from its starting shape $\lambda$. In detail one needs $\mu_{i+1}\le\theta_i\le\lambda_i$, with $\theta_2\ge2$ and $|\theta|=2p-4$. We have $\lambda_2\ge2$, and the minimum possible sum of the lower endpoints is
\[
                |\mu|-\mu_1+\max(0,2-\mu_3).
\]
It is at most $2p-4$. Indeed if $\mu_3\le1$ then $\ell(\mu)\le5$ gives $2\mu_1\ge3p-6$, whence $\mu_1\ge p+3$ for $p\ge12$. If $\mu_3\ge2$ use $\mu_1\ge p+1$. The intervals guarantee weak decrease since $\mu_{i+1}\ge\lambda_{i+1}$. Increase the entries from the lower bounds to the required total. The resulting $\theta$ has exactly the charge used in (2).

## 3. Extending a finite comparison

We claim
\[
    R_{p,3}\ge A_{p,3}\quad (p\ge13),\qquad
    R_{p,0}\ge A_{p,0}\quad (p\ge24).                              \tag{3}
\]
We give the stability argument, followed by the exact finite checks. Let $p\ge24$ and let $\theta^+=(A^+,B^+,\tau)$ be charged at $p+2$ with the same $\delta$. Define $\theta=(A,B,\tau)$ at $p$ by
\[
        (A,B)=
        \begin{cases}
          (A^+-2,B^+-2)&B^+\ge12,\\
          (A^+-4,B^+)&B^+\le11 .
        \end{cases}                                                \tag{4}
\]
These are partitions since $|\tau|\le5$, $r\ge22$, and in the second case $A\ge2r-16$.

**Charges are unchanged.** In each term of $U_p^*$ and $W_p$, expand the formal difference in (U). Each product begins with a shape $(r+c,b)$ with $-2\le c\le1$, $0\le b\le2$. To it add a strip of length between $r-3$ and $r+2$, and then a strip of length at most two. Use zero for an absent strip. Write $\gamma$ for the intermediate shape and $\lambda$ for the resulting source.

In the first case of (4), $B\ge10$. Shift the first two parts by two throughout $\theta,\lambda,\gamma$ when passing to $p+2$. The first two parts of all diagrams remain ordered, with the same differences. The inequalities involving the lower rows of $\lambda,\gamma$ are automatic at the interface with row two whenever that row is compared with a lower row. Indeed $\lambda_2\ge B-1$, $\gamma_2\ge B-3\ge7$ and $\lambda_3\le|\tau|+2\le7$. Also $\gamma_2\ge b$. The inequalities $\gamma_1\ge r+c\ge\gamma_2$ are unchanged. The same estimates apply to the inverse shift by starting with the prescribed one- or two-box change from $\theta^+$, then removing the last strip.

In the second case, $B\le11$. Shift only the first parts by four in $\theta,\lambda,\gamma$. Here $\gamma_1\ge A-3\ge2r-19\ge r+1$ and $\gamma_2\le B+2\le13\le r-2$. Thus the comparison with $r+c$ holds automatically on both sides, and the first row remains separated from all lower rows. The box counts in both strip steps are correct because the initial first part and the first strip length each grow by two. The hook exclusion is unchanged in either case. Incidence with $\omega$ is also unchanged, being impossible in the second case and preserved by the common shift in the first. This gives a bijection of the counted choices for each signed term, proving equality of the charges.

**The supply cannot decrease.** In (R) send $d$ to $d+1$, keeping $k$ fixed. For each intermediate $\nu$ with $\theta/\nu$ a horizontal $2d$ strip take $\nu^+=(\nu_1+2,\nu_2,\ldots)$. Both shifts in (4) ensure that $\theta^+/\nu^+$ is a horizontal $2d+2$ strip. Retain any fixed profile of nonsingletons in (L), adding two singleton positions. In its positive term $h_{r-\ell}$ becomes $h_{r+2-\ell}$, which preserves or increases the multiplicity at the shifted shape by Pieri. In the subtraction $h_r$ becomes $h_{r+2}$. This cannot increase the subtracted multiplicity. Any contributing multiplier has size $k<r$, and interlacing $\nu^+$ requires $\nu_1+2\ge r+2$. Its first part therefore already fits below $\nu_1$, and all other conditions are unchanged. Additional profiles allowed at $d+1$ have nonnegative quotient characters. Thus the coefficient of $R_{p+2,\delta}$ at $\theta^+$ is at least that of $R_{p,\delta}$ at $\theta$.

The [finite reserve computation](reserve.py) with [charge generator](demand.py) checks $\delta=3$ for $13\le p\le25$ and $\delta=0$ for $p=24,25$. For each requested coefficient it adds the nonnegative terms of (R) until the demand is reached. Formula (L) uses exact Newton weight recursion with minimum and maximum site degrees, followed by Weyl alternation. The [transcript](reserve.txt) also tests the shift bijection on the charge counts through $p=100$. The first set of finite checks and (4) prove (3).

## 4. A finite supplement at the first later step

At $p=18,\ldots,23$ we use both positive quotient terms in [the comparison](Comparison.md). The [finite test](first.py) computes
\[
                Z_{p,\,p-4}+Z_{p-1,\,p-3}\ \ge\ A_{p,0}
\]
directly by centered characters. Each degree-$e$ free character used in $Z$ is the centered character on $e$ sites. The [smallest tested surplus](first.txt) is one, at $p=18$. Here and below the centered characters use the cycle average of the Schur trace on the permutation hyperplane, with Jacobi–Trudi determinants.

At $p=12,\ldots,17$ we do not use (2). On $\mu_2\ge p$ enumerate $(p+x,p+y,\tau)$ with $x\ge1$, $0\le y\le x$ and $x+y+|\tau|=p-3$. The same test checks that
\[
            h_{p+1}(Z_{p,\,p-4}+Z_{p-1,\,p-3})
                       \ \ge\ s_{(p,p)}P_{p-3}
\]
on those shapes. The term $h_p s_\omega$ has second part at most $p-1$. For $\mu_2<p$ the displayed demand is zero, and the program checks that both shapes obtained by deleting one box from $\omega$ occur in the sum of the two quotients. Any interlacing $\mu$ of width at least $p+1$ obtained from $\omega$ by a strip of size $p$ is therefore covered as in Section 2.
