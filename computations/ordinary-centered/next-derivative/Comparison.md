# Ordinary Foulkes comparison through $3a-1$ boxes below the first row

This manuscript extends [Separating high degrees](../cap-separation/Separation.md), cited below as S. The supporting arguments treat [the next derivative](Next.md), [separation with four free positions](Four.md), [the missing class](Obstruction.md) and [the exact detection loss](Detection.md). All statements concern characteristic zero.

## 1. Proposed bound

For integers $b\ge a\ge1$ and a partition $\lambda$ of $ab$, put $L=ab-\lambda_1$. The proposed result is
\[
               L\le3a-1\quad\Longrightarrow\quad
               [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a] .
\]
It concerns ordinary multiplicities. No assertion about the canonical map or about the unrestricted conjecture follows.

S covers $L\le3a-2$. For the new degree $L=3a-1$ write $\mu=(\lambda_2,\ldots)$. We can take $\ell(\mu)<a$ by Pieri. We first assume $a\ge9$. Write
\[
          n=a+1+j,\quad p=n-1,\quad D=L-n,\quad T=L-2n,\quad
          s=a-3,\qquad e_q=L-p-q .
\]
Set $M_{i,c}=[s_{(ic-L,\mu)}]h_i[h_c]$, $K_n=M_{n,a}-M_{p,a}$ and $C_n=M_{a,n}-M_{a,p}$. The first rows are legal since $2L\le a^2$. We prove $K_n\ge C_n$ for each $n>a$. It suffices to use $\mu_1\ge n$ since otherwise $C_n=0$ by Pieri and $K_n\ge0$ by multiplication by the first-letter generator.

For example let $a=9$, $b=10$ and $\lambda=(64,11,8,7)$. The two multiplicities are $11{,}373$ and $17{,}463$. The tail $(11,8,7)$ occurs in both products used in the replacement in Section 3. The outer and inner increments are $6{,}357$ and $267$. See the [example calculations](allocation.txt).

## 2. The reduction to high degrees

Use the centered invariant character $I_m$, its restriction kernel $\Delta_m$, the free power-sum algebra $P$ and the quotient $Z_{m,e}=\Delta_m(m+e)-h_mP_e$ of S Section 2. Put
\[
 X=\Delta_n(L)-h_n I_p(D)
                  +\sum_{q=n}^{D}s_{(q,n)}P_{D-q}
                  -h_2[h_n]P_T .
\]
Only multiplicities of length at most $n-2$ are needed. At $j=0$ we have $D=2n-4$ and $T=n-4$. The [next derivative](Next.md) supplies S (17) and (18) at these degrees. For $j>0$ S applies directly. As in S Section 7, $X$ is the character left after removing a subspace detected by the first derivative and another from two symmetric polarized factors. Both removed spaces lie in the full polarization ideal $\mathcal D_n$. Consequently any family in the restriction kernel independent modulo $\mathcal D_n$ gives a lower bound for $X$.

The cap corrections of S (14) still hold. The outer term uses $2(a+1)+n-2>L$ and the inner term uses $L<3n$ and $T\le a-3\le a-2$. Thus S (15) gives at $j=0$
\[
                  K_n-C_n=[s_\mu]\left(
                       X-\sum_{q\ge p+2}h_q Z_{p,e_q}\right).       \tag{1}
\]
At $1\le j\le a-2$ the expression inside the coefficient becomes, by S (16),
\[
 X-\sum_{q\ge a+1}h_q Z_{p,e_q}
       +h_n\sum_{m=a}^p Z_{m,D-m}
       -\sum_{q=a+1}^p s_{(p,q)}P_{e_q}.                            \tag{2}
\]
Indeed all the excesses in the last pairing of S (15) are at most $a-2-j\le a-3$ in this range. For $j>a-2$ the outer losses in (15) have negative excess, so that formula gives $X+h_n\sum_{m=a}^p\Delta_m(D)$, already nonnegative.

## 3. The adjacent step

For (1) put $N=p+1$, one degree below the first charge. Then $E=L-p-N=p-2=N-3$ and
\[
                 2(N+E-p+6)=2(N+4)\le3N-2
\]
since $N\ge10$. Thus [the four-site separation lemma](Four.md) applies simultaneously to the following choices on the $p$ coefficient sites.

* For $q\ge p+3$ use all of $Z_{p,e_q}$, detected modulo $\mathcal D_{p-2}$ by S Section 3 since $e_q\le p-4$.
* For $q=p+2$ the excess is $p-3$. Use a complement to the single copy of $s_{(p-1,p-2)}$ in [the kernel of detection](Detection.md).
* For $q=p+1$ use the subspace of [Section 6 of the detection argument](Detection.md#6-replacing-the-missing-copy). Its two equal high positions give a detected copy of $s_{(p,p-2)}$.

Tensoring the last choice with $h_{p+1}$ supplies every constituent of $h_{p+2}s_{(p-1,p-2)}$ by Pieri. The separated family therefore covers the whole subtraction in (1). This argument does not assume that the original missing class survives when mapped into the larger quotient.

## 4. All later steps

For (2) put $c=\lceil j/2\rceil$ and $N=a+1-c$. Now
\[
        N\ge6,\quad E=L-p-N=a-2-j+c,\quad
        0\le E\le N-2.
\]
For $j\ge2$ we have $E\le p-5$ and $2(N+E-p+6)\le2(N+1)\le3N-2$. For $j=1$ we have $N=a\ge9$, $E=p-3$ and $2(N+3)\le3N-2$. Thus separation applies throughout. For $j\ge2$ the entire range $q\ge N$ is detected by S Section 3.

When $j=1$, use every detected copy except for the one missing at $q=N=p-1$. Its cost would have character $h_{p-1}s_{(p-1,p-2)}$, supported on second parts at most $p-1$ by interlacing. The two-row demand in (2) at this step is $s_{(p,p)}P_{p-4}$, supported on second parts at least $p$. Thus on types requiring this demand we have the entire lower bound for $q\ge N$. On the other types the charged range $q\ge a+1$ alone is detected and suffices.

It remains to check the allocation inequality of S (10) on first parts at least $p+1$,
\[
          \sum_{u=N}^a h_u Z_{p,L-p-u}
                   \ \ge\ \sum_{q=a+1}^p s_{(p,q)}P_{e_q} .         \tag{3}
\]
The one-double inclusion S (8) applies through excess $p-3$. In its triple test the coefficient degree is then at most $p-4$, within S (3) on $p-3$ sites.

For $j\ge2$ follow S Sections 6.1–6.2 with $s=a-3$. Recall that after splitting off a largest profile part $g$, the additional factor at $u=a-v$ has degree $B=g+t+v-1$, where $q=a+t$. Except for the reserved pair $(j,t)=(2,1)$, we have $B>g$ and $q\ge u+2$. The bound $B\le E-1\le u-3$ suffices. In the four choices $(y,h)=(1,0),(2,0),(0,0),(1,1)$ of S Section 6.1 the largest intermediate second part is $B+2\le u-1<q$ and the smallest is $B>g$. The choice with $h=1$ is used only for $z>0$. The first-row interlacings, the reserved pair and the two ways of reaching a repeated request are unchanged. The rectangle repair uses the same gaps because its formulas depend on $j,t,v$ and the remaining profile. Its intermediate second part $j+v$ is at most $p-1$ since $a-v=u\ge6$. Its residual profile has size $s+2-2j$, as in S.

At $j=1$ the residual degree in S Section 6.3 is $e=p-4$. For unequal rows the lower skew component lies strictly to the left of the top component since $\tau_1\le e-x-y<p-1$. For equal rows $x=y>0$, $x\le p-2$ and $\tau_1\le e-2x<p-i$ for $1\le i\le x$. The separated skew diagrams and the two tests in S Section 6.4 therefore prove (3) in this case as well.

Combining (3) with separation covers both subtractions in (2), with the middle sum nonnegative. Summing $K_n-C_n$ over $a<n\le b$ proves the claim for $a\ge9$.

## 5. Smaller degrees

The case $a=1$ is immediate. When $2\le a\le8$ we enumerate just the new degree and use S for smaller degrees. For a tail of length at most $a-1$ with first part $m$, we have $L\le(a-1)m$. Therefore the initial comparison is legal at $b=m$ when $m>a$. From that value onward the source is constant by the width argument, and the target is nondecreasing. When $m\le a$ start at $b=a$ with equality. In this case $a^2-L\ge m$ follows from $L\le(a-1)m\le(a-1)a$. Only $a<b\le m$ with $ab-L\ge m$ need evaluation.

Here is the [integer enumeration](finite.py). For every partition $\mu$ of $3a-1$ of length at most $a-1$ with $\mu_1=m>a$, run through the legal values above. For $(i,c)=(a,b),(b,a)$ put $\lambda=(ic-L,\mu)$ and $l=\ell(\lambda)$. For each permutation $\sigma$ of $1,\ldots,l$ use the weight $v_j=\lambda_j+\sigma(j)-j$. Discard negative components. Write $w=(v_2,\ldots,v_l)$ and let $H_{i,c}(w)$ count unordered lists of $i$ nonnegative vectors of sum $w$, each of total size at most $c$. Each vector is completed to degree $c$ by the first letter. The signed sum of the counts over $\sigma$ gives the multiplicity by the Weyl formula.

The base is $H_{0,c}(w)={\bf1}_{w=0}$. Use
\[
      i H_{i,c}(w)=\sum_{t=1}^{i}\space
         \sum_{\substack{\alpha\ge0,\ |\alpha|\le c\\ t\alpha\le w}}
                        H_{i-t,c}(w-t\alpha).
\]
This follows by logarithmic differentiation with respect to the counting variable in the product of geometric series, one for each allowed vector. Equal remaining weights are grouped up to permutation to save work. Here are the [counts](finite.txt).

| $a$ | Tails with $m>a$ | Legal comparisons | Equal | Strict |
|---:|---:|---:|---:|---:|
| 2 | 1 | 1 | 1 | 0 |
| 3 | 5 | 10 | 8 | 2 |
| 4 | 15 | 47 | 23 | 24 |
| 5 | 39 | 134 | 31 | 103 |
| 6 | 89 | 321 | 45 | 276 |
| 7 | 188 | 708 | 71 | 637 |
| 8 | 371 | 1,457 | 121 | 1,336 |

This completes the proposed extension. At $L=3a$ and $n=a+1$ the derivative would need $D=2n-3$, the double polarization would need $T=n-3$, and the first charged degree in (1) would have excess $p-2$. None of these extensions is taken for granted.
