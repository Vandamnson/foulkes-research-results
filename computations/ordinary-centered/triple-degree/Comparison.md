# The ordinary comparison through $3a$ boxes below the first row

18 December 2026. Research draft in characteristic zero developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending. This draft uses [Separating high degrees](../cap-separation/Separation.md), abbreviated S, and [the comparison through $3a-1$](../next-derivative/Comparison.md), abbreviated B. In particular the latter includes [the four-position lemma](../next-derivative/Four.md), abbreviated F, and [the exact detection loss at excess $p-3$](../next-derivative/Detection.md), abbreviated E.

## 1. Proposed bound

For $b\ge a\ge1$ and $\lambda\vdash ab$ put $L=ab-\lambda_1$. The proposed result is
\[
     L\le3a\qquad\Longrightarrow\qquad
                [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
\]
The new degree requires two changes. We must account for relations between terms with a high power at one site. We must also replace classes that become invisible when two sites are left free. The first issue affects the derivative in Section 3. For the second we construct extra classes using two equal largest degrees, and show that their multiplicities cover a bound on the loss.

This is a partial result on ordinary multiplicities. The unrestricted conjecture remains open here. No injectivity claim is made about the canonical map.

B treats $L\le3a-1$. For $L=3a$ write $\mu=(\lambda_2,\ldots)$ and assume $\ell(\mu)\le a-1$ since the source is zero above this height by Pieri. First take $a\ge7$. For $j\ge0$ use
\[
    p=a+j,\quad n=p+1,\quad D=L-n,\quad T=L-2n,\quad
                e_q=L-p-q,\quad s=L-2a-2=a-2 .
\]
Let $M_{i,c}=[s_{(ic-L,\mu)}]h_i[h_c]$, $K_n=M_{n,a}-M_{p,a}$ and $C_n=M_{a,n}-M_{a,p}$. The rows are legal since $a^2\ge2L$. As in S Section 1 we compare the increments separately and need only $\mu_1\ge n$, since $K_n\ge0$ by multiplication by a pure generator and $C_n=0$ otherwise.

For example, take $a=9$ and $\mu=(11,8,8)$. At $b=9$ both multiplicities are $7{,}519$. The first increase is $208$ on the inner side and $4{,}850$ on the outer side. Thus at $\lambda=(63,11,8,8)$ the difference is $12{,}369-7{,}727=4{,}642$. See the [integer check](audit.py).

## 2. The symmetric pair of donors

The injection S (18) extends to $T=n-3$ for $n\ge9$. In the maximal-length profile argument of S Section 9, reserve a generator of degree $d\ge3$ if possible. The final block has at least $3+d\ge6$ positions. In processing a different generator of degree $d_i$ using a block of size $k_i=2$ or $3$, the donor degree left after either transfer is at least
\[
                     3+d+d_i-k_i\ \ge\ d_i+k_i.
\]
This suffices for both transfers. The final block works by S Section 9.2 because at least three independent scales remain in three letters, and the last two one-letter transfers have the required weights. If all generators have degree two, reserve one of them. The small blocks now have $k_i=2$ and the same inequality holds. The final block has five positions and one quadratic power sum.

For that block the map is from $\operatorname{Sym}^2(V_5)\otimes V_2$, of length at most three. Any nonzero kernel has a nonzero vector on three letters of weight $(4,4,4)$. Indeed each partition of 12 into at most three parts dominates $(4,4,4)$. Equivalently one can move one letter at a time from a largest to a smallest position by the injective half of a two-position string until the weights agree.

On five centered ternary positions $z_i$ use the coefficients $e_\alpha$ of $\prod_i(z_i\cdot x)$ and the power sums $p_\gamma=\sum_i z_i^\gamma$. These coefficients use a nonzero diagonal rescaling of normalized polarizations. The columns at this weight are $e_\alpha e_\beta p_\gamma$ with $|\alpha|=|\beta|=5$, $\alpha\le\beta$ in lexicographic order, $|\gamma|=2$ and $\alpha+\beta+\gamma=(4,4,4)$. There are 42. The [determinant certificate](last_block.py) evaluates them on 42 integer tuples, taking the last site to be minus the sum of the first four modulo $1{,}000{,}003$. The two [determinants](last_block.txt) are $291{,}847$ and $651{,}037$ modulo that prime. Either nonzero determinant suffices over the rationals. This finishes the last block and the injection.

## 3. The two subtractions

Use the centered characters $I_m$, their restriction kernels $\Delta_m$, free characters $P_e$ and quotients $Z_{m,e}$ of S. As usual use zero for negative excess. Put
\[
        X=\Delta_n(L)-h_n I_p(D)+\sum_{q=n}^D s_{(q,n)}P_{D-q}
                                      -h_2[h_n]P_T .
\]
For $j=0$, $n\ge9$, the [new derivative calculation](Derivative.md) gives S (17) at $D=2n-3$, with Section 2 giving S (18) at $T=n-3$. For every $j\ge1$ we have $T\le n-6$ and S itself applies. As in S Section 7 this shows that $X$ is nonnegative on the required lengths and dominates any family in the restriction kernel independent modulo the full polarization ideal. The case $a=7,j=0$ is assigned to the finite calculation.

S (14) still holds, because $2(a+1)+n-2>L$, $3n>L$, and $T\le a-2$. Explicitly,
\[
\begin{aligned}
 K_n&=[s_\mu]\left(\Delta_n(L)-\sum_{q\ge a+1} h_q\Delta_p(L-q)\right),\\
 C_n&=[s_\mu]\left(h_n I_{a-1}(D)-e_2[h_n]P_T
                     -\sum_{q>n} h_n h_q P_{D-q}\right).
\end{aligned}                                                       \tag{1}
\]
All excesses in the subsequent quotient pairing are at most $a-1-j$. Combining the two squares and shifting the two-row terms as in S Section 7 gives the following expressions for $K_n-C_n$ after taking the coefficient of $s_\mu$.

* At $j=0$ the expression is
\[
                      X-\sum_{q\ge p+2}h_q Z_{p,e_q}.             \tag{2}
\]
* At $1\le j\le a-1$ it is
\[
 X-\sum_{q\ge a+1}h_q Z_{p,e_q}
     +h_n\sum_{m=a}^{p} Z_{m,D-m}
     -\sum_{q=a+1}^{p}s_{(p,q)}P_{e_q}.                            \tag{3}
\]
* For $j>a-1$ it is $X+h_n\sum_{m=a}^{p}\Delta_m(D)$, already nonnegative.

## 4. Adjacent degrees

Assume $p=a\ge13$. In F Section 2 take $N=p+1$, $E=p-1=N-2$. Its two-position condition is $2(N+5)\le3N-2$ since $N\ge14$. Apply separation to the following coefficient spaces on $p$ positions.

* For $q\ge p+4$, use the full $Z_{p,e_q}$ by S Section 3.
* For $q=p+3$, use all except the one copy $s_\omega$ of E, with $\omega=(p-1,p-2)$.
* For $q=p+2$, use a complement to the partial kernel bounded by $U_p^*$ in [the detection argument](Detection.md).
* For $q=p+1$, use the additional detected family of character $R_{p,3}$ in [the reserve argument](Reserve.md).

These choices are simultaneous. By (1) and (3) of the reserve argument,
\[
               h_{p+1}R_{p,3}\ \ge\
                       h_{p+2}U_p^*+h_{p+3}s_\omega .
\]
This covers all charges in (2) even if the detection bound has overestimated the actual loss.

## 5. First later increment

Now take $j=1$, $p=a+1\ge12$. The positive quotient sum in (3) is
\[
             h_{p+1}\big(Z_{p,p-4}+ Z_{p-1,p-3}\big).              \tag{4}
\]
The last subtraction is $s_{(p,p)}P_{p-3}$. At $12\le p\le17$ take the cutoff $N=p$, $E=p-3$. F applies, and every charged quotient is detected except for one $s_\omega$ at $q=p$. The direct comparisons in Section 4 of the reserve argument show that (4) covers both the last subtraction and $h_p s_\omega$, as their supports are disjoint.

Suppose $p\ge18$. Use $N=p-1$, $E=p-2=N-1$. Here $2(N+4)\le3N-2$. The [extended separation lemma](Separation.md) applies without a final discard because $N>p-3$. Again the charged range $q\ge p$ loses only $h_p s_\omega$. The additional $q=p-1$ term supplies at least
\[
           h_{p-1}\left(s_{(p-1,2)}(P_{p-3}-2h_{p-3})-U_p^*\right)
\]
by Sections 1 and 5 of the detection argument. This is a lower bound of virtual characters after the indicated subtraction.

By S Sections 6.3–6.4 we have $h_{p-1}s_{(p-1,2)}P_{p-3}\ge s_{(p,p)}P_{p-3}$ on the required first parts. To check the change in degree, write a requested shape as $(p+x,p+y,\tau)$ with $x\ge y\ge0$, $x\ge1$. For unequal rows $\tau_1\le p-3-x-y<p-1$ keeps the skew components separate. For equal rows $x\le p-2$ and $\tau_1\le p-3-2x<p-i$ for $1\le i\le x$. These are exactly the restrictions needed in the two-alphabet proof there.

It remains to cover at most $h_{p-1}W_p+h_p s_\omega$, with $W_p=U_p^*+2s_{(p-1,2)}h_{p-3}$. By (2) in the reserve argument, it suffices that the parenthesis of (4) dominate $A_{p,0}$. For $p=18,\ldots,23$ this is checked there by centered characters. For $p\ge24$ use $Z_{p,p-4}\ge R_{p,0}\ge A_{p,0}$ from that argument. This proves (3) is nonnegative at the first later increment.

## 6. Further increments

For $a\ge11$ and $2\le j\le a-3$, Section 3 of [the separation argument](Separation.md) supplies the full charged range in (3) together with the S (10) allocation for the two-row demand. The positive middle sum is unused.

More generally for $a\ge7$ and $2\le j\le a-1$ take $N=a+1$ and $E=a-1-j$. Then $0\le E\le\min(p-5,N-2)$ and $2(N+E-p+6)\le 2(N+1)\le3N-2$. By F and S Section 3 the charged range is covered. Thus the only cases needing the additional allocation or computation have $\mu_2\ge a+1$ and some $e_q\ge2$ in the last sum. Indeed negative degrees and degree one give zero, and the degree-zero term would have first part $p$. This proves the cases $j\ge a-2$ since $e_{a+1}\le1$ there.

## 7. Finite end cases

The [small-degree calculation](small.py) uses integer arithmetic. Its [transcript](small.txt) covers the following ranges.

* The case $a=1$ is automatic. For $2\le a\le6$ enumerate all tails of size $3a$ and length at most $a-1$ with first part $m>a$. For each $a<b\le m$ with $ab-3a\ge m$, compare the two ordinary multiplicities by the Weyl alternation and grouped Newton recurrence from B Section 5. For $m\le a$ start at $b=a$. For $m>a$ the endpoint $b=m$ is legal because $3a\le(a-1)m$. Beyond either endpoint the source is constant and the target is nondecreasing.
* At $7\le a\le12$ compute both increments (1) for $j=0$ and every tail of width at least $n$ and length at most $a-1$. Do the same at $j=1$ for $7\le a\le10$.
* At $7\le a\le10$ and $2\le j\le a-1$, compute (1) for every such tail with second part at least $a+1$. The maximum first part is then $2a-1$, so the specified loop includes all of them. Section 6 covers the other types.

The centered multiplicities in (1) are evaluated by the cycle trace on the permutation hyperplane. For a cycle type with lengths $l_i$, generate the complete symmetric functions by $(1-t)\prod_i(1-t^{l_i})^{-1}$ and take the Jacobi–Trudi determinant. Average with the conjugacy-class sizes. Products by $h_q$ use Pieri, and products by a two-row shape use its two-term Jacobi–Trudi formula. Free coefficients are counted as in S.

Summing the resulting increment inequalities from $n=a+1$ to $b$ gives the proposed comparison. The argument is specific to this degree. At $L=3a+1$ already the inequality $2(a+1)+n-2>L$ at $n=a+1$ becomes equality. The outer cap then needs a new term from two high positions. Also $T=a-1$ exceeds the number of remaining positions in the inner correction.
