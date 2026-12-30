# A uniform area bound and a prefix alternative at all heights

Research draft of 30 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. We use [the fixed-tail transfer argument](../singleton-angles/Proof.md) (F), [the linear bound on the second row](../linear-second-row/Proof.md) (LSR) and [the two-degree construction](Proof.md) (HH). Independent mathematical review and formal verification are pending.

## 1. Statement

Let $b>a$, $\lambda\vdash ab$, $\mu=(\lambda_2,\ldots)$,
$h=\ell(\mu)$, $d=|\mu|$, $M=\mu_1>a$, $D_0=M-a$. Put
$$
 L=\lfloor a/14\rfloor,\qquad c=\lfloor L/4\rfloor,
 \qquad S_s=\mu_1+\cdots+\mu_s,
$$
padding by zeros. Suppose
$$
                        0<D_0\le 2^{-36}a.
$$
**Claim.** Each of the following conditions suffices, with no restriction on $h$ or $b-a$, for the ordinary comparison
$[s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]$.
$$
           d\le a^2/10000,                                             \tag{A}
$$
or
$$
 S_{p+1}<a+1+p(3p+1),\qquad p=\lfloor L/17\rfloor=\lfloor a/238\rfloor . \tag{B}
$$
The second condition can allow a much larger area in a long tail. It uses only the largest $p+1$ entries of $\mu$. Another prefix test for the entire middle range appears in Section 5.

Use $h\le a-1$, since the source is zero otherwise by Pieri. When $h\le a/50000$ use the corollary of LSR. We now assume $h>a/50000$. Since $a\ge 2^{36}$, we have
$$
 14L\le a<14L+14,\qquad L>4\cdot10^9,
 \qquad D_0<10^{-8}L,\qquad h>L/4000.
$$

## 2. The middle range as a local lemma

Use the same staircase as F, with $G=\min(b,M)-a$, $N=n+1$, $\delta=i-N$, $H=M-i$. At every step $|\delta|,H<D_0$ and $14L<i<14.001L$. Here and below F's original constants for the cutoffs are replaced by $L,c$ above.

For $h>a/50000$ we claim that the comparison holds if
$$
  P=\max\{s\ge0:s(c+1)\le S_s\}\le L/12,\qquad
                   d+M\le(L-P-h-2)c .                                  \tag{1}
$$
The parameter $P$ bounds the number of high positions with multiplicity by horizontal Pieri. F's use of $P$ as an area bound can be replaced by this prefix count whenever it bounds high positions on type $\mu$. The hypothesis (1) gives precisely the cohomology bound (4) needed in F Section 2. In its resolution at Section 2.2 the term of largest index is still $h-1$. The number of low positions left after stripping the high and linear factors is at least $L-P-h$ on the terms used there. The proof needs only (1), with no separate $h\le L/4$ condition. Indeed in F equation (5), the site increment expansion follows from $d+M\le ac$ as in HH Section 2. In the second filtration only outputs of positive $\mu$-multiplicity are needed, so the prefix count suffices. Thus the same two disjoint target regions and lifting assertions hold.

The rest of this section checks F Sections 3–6 with the new constants. We use the labelled Koszul test F (7). In the notation there the factor $s_0=1+H/(r-1)$ for a transfer of order $r$ is at most $1.001$ throughout, as checked below.

### 2.1. Small inputs

The transfer of F Section 4 is unchanged. It uses $x=j+\delta\ge h-|\delta|>3$. In the branch $x\le c$, the number of nonlinear positions in each term is at most $j+2\le c+D_0+2<L$. At fixed leading output,
$$
   r=\ell+\delta\ge h-1-D_0>L/5000,
   \qquad r+H<L+D_0<1.001L,
   \qquad x<4.001L.
$$
Here $\ell$ counts nonlinear positions including the donor, and the inequality $r+H=\ell+M-N$ uses the same notation as F. There are fewer than $L$ candidate labels and $s_0<1.001$. Consequently
$$
       1.002(1.001+1)L+2.002\cdot4.001L<10.03L<14L\le M
$$
verifies F (7). Thus the first target region suffices for these inputs.

### 2.2. Large cases A and B

Keep the settings of F Section 5 for A and B, including the $c$ thresholds $u$, the two intervals for $y$, and the choice
$r_0=\max(c+1,r-x)$. In those cases $r\ge L-D_0>7L/8$, $7L/8<R\le i$ and $\Delta\le P$. The high positions obey the same inequalities. When $R\le2L$, the second new degree $X=x+\Delta$ satisfies $c<x$ and $X\le 2L+P<u$. When $R>2L$, $x>L$ and $X<i-5L/8+P\le u$. The inserted $y$ is below $u$. Before the old degrees are shifted the multiset $\widetilde\alpha\sqcup\{y\}$ has at most $P$ entries on type $\mu$ by Pieri. The power $r_0$ lies between $c+1$ and $y\le L$, so $H<r_0$ and $s_0<1.001$. The sufficient bound for F (7) is
$$
             1.002(1.001+1/12)L+2.002L<4L<14L\le M.
$$
The remaining polarization, quadratic insertion, and common transfers of F are unchanged.

### 2.3. The changed case C

This case has $\ell<L$, $j<4L$, $\max\alpha=i$. Change only the number $p_C$ of inserted quadratics and the interval for $y$ in F by taking
$$
                   p_C=5L,\qquad 33L/8<y\le9L/2 .
$$
Polarize one old $V_i$ out of $W_\alpha$. Its degree after insertion is $i-2p_C\ge4L$, larger than the number $q-k$ of old low nonlinear positions. The Veronese insertion of F applies. Use
$$
 \ell'=\ell+p_C,\quad t=N-\ell',\quad r=\ell'+\delta,
 \quad R=j+\delta+i-p_C,\quad x=R-y,\quad X=x+\Delta .
$$
Then
$$
 5L<\ell'<6L,\qquad 4.99L<r<6.01L,\qquad
                 i-9.51L<x<i-5.11L.
$$
Both $X$ and $y$ are in $(c,u]$. The same labelled stage and final stage of F apply, since
$$
 r_0=2i-2p_C-t-x=y-k,\qquad
                L/8<r_0\le4.5L<r<2p_C.
$$
At fixed $(\beta,t,u,X,\mathrm{case})$ this gives a common $r_0$ as in F. The allowance $H<r_0$ and $s_0<1.001$ verify F (7) by
$$
          1.002(4.501+1/12)L+2.002\cdot4.5L<14L\le M.
$$
The last common injection has donor degree $i-r_0\ge\max(t,x)$, by $r_0\le r\le 2p_C$ and the formula for $r_0$. Its high shift is the same as in F. This proves the same grouped injectivity as in F Section 5.

### 2.4. Counting

All three intervals have length $3L/8$. Cases B and C are mutually exclusive at fixed target count, since the former has $\ell'\le2L$ and the latter $\ell'>5L$. Thus the group count in F Section 6 is unchanged. We have $D=c\ge3P$. For $P\ge5$ the inequality
$$
                  (D-P)(3L/8-2-P)>2PD
$$
follows since $3L/8-2-P\ge 7P/2-2>3P$. Here $P\ge5$ by the first-row term alone. This proves the middle lemma (1).

## 3. Uniform area

Assume (A). For $h\le3L/4$, $d<0.0197L^2$ since $a<14(L+1)$. Therefore $P\le d/(c+1)<0.0788L<L/12$ and
$$
  d+M<0.020L^2<(L/6-2)(L/4-1)\le (L-P-h-2)c .
$$
Use the middle lemma.

For $h>3L/4$ set $A=h-G+1$ as in HH. Put
$p'=\lceil\sqrt{(d-a-1)/3}\rceil$. It is positive because $h$ is large. Then
$$
  9p'\le\sqrt{27/10000}\,a+9<3L/4-D_0<A,
   \qquad 6p'\le (2/3)\sqrt{27/10000}\,a+6<A-D_0+1.
$$
Here $L\ge a/14-1$, $D_0\le2^{-36}a$, $a\ge2^{36}$ and $\sqrt{27/10000}<0.052<3/56$. HH Section 5, pure area version, applies.

## 4. Uniform prefix

Assume (B) and first take $h\le0.53L$. Since $p=\lfloor L/17\rfloor$, one has
$$
   a+1+p(3p+1)<(p+1)(c+1)
$$
by $L>4\cdot10^9$. Therefore $P\le p$ by monotonicity of the prefix average. Also $\mu_{p+1}\le3p$ by averaging the $p$ terms after $M$. This gives
$$
 d\le a+3p\max(h,p+1)-2p,\qquad
 d+M<0.094L^2<0.102L^2<(L-P-h-2)c.
$$
Thus the middle lemma applies. This argument permits zero padding if $h<p+1$.

For $h>0.53L$, the inequalities of HH Section 5, (3), hold with this same $p$, since
$$
 A=h-G+1>0.53L-D_0>9p+6,
 \qquad A-D_0+1>0.53L-2D_0>6p+3.
$$
This proves (B). The uniform prefix condition may be used even when $h$ or $d$ is unknown, since $a$ and the first $p+1$ entries of the tail suffice.

## 5. A prefix criterion directly through $3L/4$

For a variable prefix index $1\le s\le L/12$ a sufficient condition for (1) is
$$
   S_s<s(c+1),\qquad
       S_s+(h-s)_+\mu_s+M\le(L-s-h-1)c .                               \tag{2}
$$
Indeed $P\le s-1$ and $d\le S_s+(h-s)_+\mu_s$. In particular $s=\lfloor L/12\rfloor$ and $S_s\le s\lfloor L/20\rfloor$ suffice throughout $h\le3L/4$. Indeed the same bound on $\mu_s$ gives $d\le\max(s,h)L/20\le 0.0375L^2$, whereas the right side of (2) is above $0.041L^2$. This also shows why the upper restriction $h\le L/4$ in the original statement of F is unnecessarily strong for this application.
