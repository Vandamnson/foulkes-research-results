# Removing the product of the gap and tail area

Research draft of 31 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. This uses the finite lemmas of the [fixed-tail comparison](../fixed-tail-increase/Proof.md) (M), [direct increments](../fixed-tail-increase/Small.md) (I) and [the all-height argument](../fixed-tail-increase/Angles.md) (A). Other references are to [linear sites](../singleton-angles/Proof.md) (F), [the linear second-row argument](../linear-second-row/Proof.md) (LS) and [Veronese transfers](../veronese-transfer/Comparison.md) (V). The claims here await independent mathematical review and formal verification.

## 1. The result

Write $\lambda=(ab-d,\mu)$, $d=|\mu|$, $h=\ell(\mu)$ and $M_1=\mu_1=a+s$, taking $\mu_1=0$ if needed. Let $b=a+g>a$. Use the two fixed-tail increments $\Delta S$ and $\Delta T$ of M §1.

**Proposition.** Suppose
$$
          a\ge 2^{40},\qquad s\le 2^{-26}a,\qquad
                            d\le 2^{-36}a^2 .                       \tag{1}
$$
Then $\Delta T\ge\Delta S$ at **every** positive gap and every height. In particular the ordinary Foulkes inequality follows by telescoping from the diagonal, since $d+M_1\le a^2$.

This removes $gd\le a^2/10000$ from the example in A §6. At small gap the existing relabelling can be retained by counting only the sites near the upper cap. At larger gap we use the extra target sites to replace every old degree above $a$, together with the distinguished donor, by many distinct levels. The new levels have at least order $a$ choices each. A small spread bound on the diagram makes them cheap to identify at the output.

## 2. Two counts of large positions

By M §2 we may take $h<a$ and $1\le g\le s$. For $d\le 2a+1$ use [pairs and triples](../sparse-increments/Blocks.md), (2). Let $r=b-1$, and let $W_r$ be the sum of the $r$ largest $\min(\mu'_j,r-\mu'_j)$ with zero padding. In the large spread range $W_r\ge1000r\log b$, the proof of M §3 applies unchanged. In fact $G=a-d/r\ge a/2$ and $s\le G$, so
$$
 (G+1)^2\ge 16(1+M_1/r)(s+G)\log b
$$
by $M_1/r\le2$ and $a/2\ge96\log(2a)$. This is the only size test needed there besides the large spread condition. Here and below the logarithm is natural.

Assume henceforth $W_r<1000r\log b$. For any product of symmetric powers on sites, grouped or ordered, contributing to type $\mu$, the following counts hold:
$$
 \#\{\text{degrees at least } a/2\}\le U=\sqrt a/256,\qquad
 \#\{\text{degrees at least } a/512\}\le V_0=\sqrt a .             \tag{2}
$$
The same applies to specified factors with other polynomial spectators by Pieri and containment. For $a\le2^{54}$ these follow from $2d/a\le2^{-35}a$ and $512d/a\le2^{-27}a$. For $a\ge2^{54}$ take $t=2$ or $512$ and $k$ such sites of degree at least $a/t$. When $j>a/(2t)$ we have $\mu'_j\le d/j\le2td/a<r/2$. Thus
$$
 k a/t\le\sum_{l\le k}\mu_l
          \le k a/(2t)+\sum_{j>a/(2t)}\mu'_j
          \le k a/(2t)+(M_1/r)W_r
          < k a/(2t)+2000a\log(2a).
$$
Here $M_1\ge b>r$ and we used the average of the largest $r$ column contributions. This gives $k<4000t\log(2a)$. The two bounds follow at $2^{54}$ from $55\log 2<39$ and persist by monotonicity of $\sqrt a/\log(2a)$.

## 3. The two target regions

Use the notation of I §§2,6 and A §§2,6. Put $i=N=b$, $n=a$, $H=s-g$, and
$$
  L=\lfloor a/32\rfloor,\quad D=\lfloor L/4\rfloor,\quad
  c=\lceil640d/a\rceil,\quad P=\lfloor d/(c+1)\rfloor,\quad
  B=s+\max(s,c) .
$$
Here $c\le 640\cdot 2^{-36}a+1\le2^{-26}a$, $a\ge2^{24}B$, $P\le L/20$, $L\ge2^{19}B$, $D\ge.249L$, $g\le B/2$, and $d+M_1\le2d<2(P+1)(c+1)\le(L-P-2)c$. Therefore the increment descriptions and low-site filtration of A §2 apply, including the use of the actual translation kernel on positive sites. No bound on $gd$ enters these steps.

Write $V_t=\operatorname{Sym}^t V$, $W_\alpha$ for the symmetric grouping at each degree in a multiset $\alpha$, and $L_q$ for the joint translation kernel at $q$ positive sites with degrees at most $c$, discarding derivatives out of degree one. The kernel $L^{(2)}_q$ uses minimum two instead. Use the sharper upper filtration in I §6, starting with LS §2.1 before separating by occupancy. Retain the comparison there for the entire region of at most $L$ nonlinear target positions. It uses $a\ge2^{24}B$, the lifting estimates for the small counts in A §6 and the cap bound $g\le s$. In the reservation of I §6 for $j<4L$ and $\max\alpha\le a$, take the least nonlinear count on the reserved subspace and the largest nonlinear count on its quotient. This ensures that the grades in that quotient already have at least $L$ nonlinear positions. The $gd$ restriction was used for the *other* region only. The symbol $U$ in LS §2.1 is unrelated to (2).

The remaining inputs, on type $\mu$, have the descriptions of I §§2,4 and A §2. The data are a high profile $\alpha$ in $(c,i]$ and $q$ low positions, with
$$
      j=1+\ell(\alpha)+q\le a,\qquad
      k=\text{linear count},\qquad \ell=j-k .
$$
There is at most one input per such profile and grade. The input is a subspace of $V_i W_\alpha \operatorname{gr}^k L_q$, where the filtration uses at least $k$ linear positions, with the larger upper bound $V_i W_\alpha V_k L^{(2)}_{q-k}$ when needed. We have $h\le\ell+1$ by Pieri. The cases are exactly A for $\ell\ge L$, B for $\ell<L,\ j\ge4L$ and C for $\ell<L,\ j<4L,\ \max\alpha>a$. They must be compared to the target grades
$$
      W_\beta \operatorname{gr}^t L_{i-\ell(\beta)},\qquad
                   c<\beta_j\le a,\qquad i-t>L.                    \tag{3}
$$
Whenever $i-t-h\ge L$ these have the full spaces $W_\beta V_t L^{(2)}_{i-\ell(\beta)-t}$ on type $\mu$, by A §2.

## 4. Small gaps, $g\le7U$

Use the A construction of A §3 and the B,C constructions of I §4. In particular use the two modified intervals for A. In these arguments the restriction on $gd$ bounds the number of forbidden thresholds, total weight to be shifted, and possible large degrees on reversal. We supply all three bounds using (2).

In the old high profile (after separating one old maximum for case C) there are at most $U$ entries above $i-D>a/2$. At most $gU$ thresholds $u\in[i-D,i-g]$ are excluded by requiring the absence of $u+1,\ldots,u+g$. After lowering all levels above $u$ by $g$ the total decrease satisfies
$$
          \Delta\le gU\le 7U^2=7a/65536\le L/200 .
$$
In particular the shifted levels and the new receiver $X=x+\Delta$ meet all size and cap requirements in I §4 and A §3. In C, $X>a/2$ still holds, so (2) bounds its possible positions in a given output by $U$. All common injections, independence and recovery statements are unchanged.

Each input has at least $(D-2gU)(3L/8-2-P)$ assignments, since the threshold interval has size $D-g+1$ before exclusions. For each output at most $(2P+gU)D$ groups are needed, allowing $g$ choices for the old maximum in C. The ratio of the group count to the assignment count is bounded by
$$
     \frac{.1+.005}{(1-.01/.249)(3/8-.001-.05)}<1/2 .
$$
Thus this region is covered as in I §5.

## 5. Large gaps, $g>7U$

The shift of §4 will no longer be used. Let $m$ count the donor of degree $i$ and **all** entries of $\alpha$ above $a$. Thus $1\le m\le U$ by (2). Separate the latter $m-1$ entries by polarization, writing them as $v_1,\ldots,v_{m-1}$ in decreasing order. Denote the residual profile by $\delta$, with degrees in $(c,a]$. Replace the separated block of $m$ positions by a block of
$$
                              n_*=8m
$$
new distinct high positions. This uses $7m$ extra sites, possible even at $j=a$ since $i-j\ge g>7m$.

Use the following table. In case C we have $m\ge2$. The column $p$ gives the number of quadratic positions to insert, $k'$ the linear degree remaining before adding linear sites, and $v'_j$ the old separated degrees after the quadratic insertion.
$$
 \begin{array}{c|c|c|c|c}
     &p&k'&\text{change to }v_j& R\\ \hline
   A &0& k&\text{none}&j+7m\\
   B &L& k-2L&\text{none}&j-L+7m\\
   C &L& k& v'_1=v_1-2L&j+L+7m
 \end{array}
$$
Put
$$
          \ell'=\ell+p+7m,\qquad t=i-\ell',\qquad R=i+k'-t .
$$

In A use the actual grade. Apply $Z_1^{t-k}$ from F §4 to the distinguished donor and low kernel. This adds $t-k=i-j-7m\ge0$ linear brackets, commutes with projected translations and leaves degree $R$ in the donor. It induces an injection on the grades by the two-position strings $V_i V_k\to V_R V_t$, since $R\ge k$ and $t\le i$. The output low count is $q+t-k=i-\ell(\delta)-n_*$, with its required linear count $t$. Thus the comparison uses the actual target grade.

In B and C enlarge the input to the upper bound of §3. Insert $L$ quadratics in $L^{(2)}_{q-k}$ by V Theorem 1, from $V_k$ in B and $V_{v_1}$ in C. Indeed $k>3L$ in B, and $v_1>a$ in C. In either case the remaining degree of this donor exceeds $q-k<L$. With old factors above degree two fixed, the number of old quadratics is at most $q-k$, giving injectivity. The insertion commutes with the minimum-two projected derivatives. Now use $V_i V_{k'}\to V_R V_t$. The number transferred is $t-k'=i-j+L-7m>0$ in B and $i-j-L-7m>0$ in C. The transfer is injective by the strings since $t\le i$. For these cases $\ell'-h\ge L$ by $h\le\ell+1$. Thus (3) gives the full target grade, with
$$
                   i-\ell(\delta)-n_*-t=q-k+p
$$
low nonlinear sites as required.

### Assigning the new high degrees

In all cases we have $m$ labelled degrees $R,v'_1,\ldots,v'_{m-1}$. Their average after padding with zeros to length $n_*$ satisfies
$$
          a/256\le \overline y=\frac{R+\sum_j v'_j}{8m}\le i/8 .
$$
Indeed each degree is at most $i$ by the constructions. At $m=1$ we have only A or B and $R\ge L+7\ge a/32$. At $m\ge2$ we have $v'_j\ge a-2L\ge15a/16$.

Choose ordered, distinct integers $x_1,\ldots,x_{n_*}$ of the same total, avoiding $\delta$. At every free choice require
$$
         \left|\sum_{l=1}^k x_l-k\overline y\right|\le a/1024
                       \qquad(1\le k<n_*) .
$$
Determine the last entry by subtraction. Every entry lies within $a/512$ of the mean and therefore in $[a/512,a/4]\subset(c,a]$. By (2) at most $V_0$ old positions forbid values in this interval. At the last free choice impose the exclusions also for the determined entry and forbid equality of the two. Each free choice has at least
$$
          a/512-2-2(V_0+n_*)\ge a/1000
$$
options, using $n_*\le\sqrt a/32$ and $a\ge2^{40}$.

The padded input list dominates every such choice. At a proper prefix of length less than $m$, use the $m-1$ old degrees at least $15a/16$. Longer prefixes already have the entire sum on the input side. Thus two-coordinate transfers on labelled factors give a multiplicity injection for each assignment. The new factors require no grouping with each other or the old profile. Tensor with the untouched factors and use the target (3) for $\beta=\delta\sqcup\{x_1,\ldots,x_{n_*}\}$ at $t$. This also verifies $\ell'\le i$ and $\ell'>L$, the latter since either $\ell\ge L$ or $p=L$.

### Reversal and dimension count

Fix the case and $m$. On a given output $(\beta,t)$, record the $n_*$ ordered new degrees in at most $V_0^{8m}$ ways by (2), using Pieri at the output. Removing them gives $\delta$. Record the original $m-1$ degrees above $a$ in at most $g^{m-1}$ ways and $j$ in at most $a$ ways. This recovers $\alpha$, $q=j-1-\ell(\alpha)$, $\ell=i-t-p-7m$ and $k=j-\ell$. There is no remaining choice to recover.

Sum the dimension inequalities over all assignments and divide by the lower bound on their number. With $1000\le a^{1/4}$, the contribution at fixed case and $m$, in multiples of the dimension of (3) summed over the second target region, is at most
$$
       \frac{V_0^{8m} a^m}{(a/1000)^{8m-1}}\le a^{3/4-m}.
$$
Summing over the three cases and $m\ge1$ gives at most $3a^{-1/4}/(1-1/a)<1/2$. This count requires no assertion of independence between assignments. The first target region was covered separately in §3, proving the proposition. $\square$
