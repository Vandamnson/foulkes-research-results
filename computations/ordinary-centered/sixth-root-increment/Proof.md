# A sixth-root scale for ordinary Foulkes increments

Research draft of 31 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. We use several earlier research drafts. Independent mathematical review and formal verification are pending.

## 1. Results

Take $a<b$, $\lambda\vdash ab$, $g=b-a$, $q=\lambda_2=a+s$, $N=\lambda_1-q$. Use
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Write $S^-,T^-$ for the corresponding multiplicities at $b-1$ with the first part of $\lambda$ shortened by $a$. Both are defined as zero for $N<a$. A fixed tail $\mu$ is legal at order $b$ when $ab-|\mu|\ge\mu_1$. Take missing parts as zero.

For $x\ge2^{40000}$ put
$$
      H(x)=\frac{x^{1/6}}{2^{60}(\log_2 x)^3}.
$$
This function increases and satisfies $H(x)\ge x^{.164}$. Indeed $(1/6-.164)z\ge60+3\log_2 z$ at $z=40000$ and the difference increases. All decimals in the proof are exact.

**Theorem 1 (proposed).** Put $X=\min(a,N)$. If
$$
 X\ge2^{40000},\quad 1\le g\le s,\quad sg\le H(X),\qquad
                  N\le 2^{25}a H(a)\log_2 a,                         \tag{1}
$$
then
$$
                    \boxed{\quad T-T^-\ge X^{H(X)} S .\quad}           \tag{2}
$$

**Theorem 2 (proposed).** If $a\ge2^{40000}$, $N\ge a$ and $sg\le H(a)$ whenever $b\le q$, then
$$
                          T-S\ \ge\ T^- - S^- .
$$
In particular
$$
                    \lambda_2\le a+\sqrt{H(a)}
$$
suffices for monotonicity of the ordinary difference throughout the legal orders at every fixed tail, without a restriction on the height. This includes $\lambda_2\le a+a^{.082}$.

For the deduction, if $b>q$ the cap increase leaves $S$ unchanged and adding a site cannot decrease $T$. If $b\le q$, use (2) with $X=a$ through the upper bound on $N$ in (1). Beyond it use [fixed-tail monotonicity](../fixed-tail-increase/Proof.md) (FT), Theorem 2, since $s\le H(a)$ and $\log(2a)\le\log_2 a$ at this onset. For the last assertion use $sg\le s^2$ at $b\le q$.

### Idea and scope

We build on [the symmetry argument](../symmetry-recovery/Proof.md) (SR), its [interpolation](../symmetry-recovery/Graph.md) and [interlacing chains](../symmetry-recovery/Chains.md), and the [growing-excess argument](../growing-excess/Proof.md) (GE). The interpolation can be used on the input even when the old permutation character acts on the small degrees. This lets us retain almost all the marker symmetry. In the other case we distribute the correction over minors of different heights. Interlacing patterns then pay for all the corrections at once.

The main estimate in [the weight argument](Weights.md) uses the **total** degree of each step. With $k$ pairs of rows available, we can reduce the step spacing roughly by $k$. Many old patterns can give the same modified one, but counting possible remainders by their total costs at most $2^{3k}$ per step. This is small compared with the gain from the independent walks. Only a factor exponential in the number of positions is needed after the old character is retained.

The upper and lower degree scales in the proof meet when the cube of the number of exposed sites is comparable with $\sqrt X$. The logarithms allow for choices in the filtrations and compression. This explains the sixth root in the estimate and does not show it is optimal.

As in FT, the first legal order can be above $a$. Theorems 1 and 2 give separate information at such a boundary and at subsequent steps. Section 5 spells out the distinction. The unrestricted comparison remains open.

## 2. The filtrations at the new scales

We prove Theorem 1. Labels longer than $a$ have zero source by Pieri and nonnegative target increment by adding a site as in FT §2, so pad $\lambda$ to length $a$. With the assumptions (1) set
$$
 \begin{gathered}
 Z=\log_2 X,\quad H=H(X),\quad P=\lceil 2^{14}HZ\rceil,\quad
 M=\lceil Z\rceil P+sg,\quad U=2^{18} HZ^2,\\
 R=256U\sqrt N,\qquad
 C=L_0=\left\lfloor\frac{\sqrt X}{4096U}\right\rfloor,\qquad
 d=\lfloor C/3\rfloor .
 \end{gathered}
$$
Thus
$$
 \begin{gathered}
  X\le N\le X^{7/6},\qquad
  2^{14}HZ\le P\le 2^{15}HZ,\qquad M+P\le 2^{16}HZ^2,\quad
  H\le U\le X^{1/6},\\
  2^{113} U^2 Z^3\le C=\lfloor 2^{30}X^{1/3}Z\rfloor\le X^{.335},
                  \qquad R\le X^{.751}.
 \end{gathered}                                                       \tag{3}
$$
Indeed the upper bound on $N$ matters only for $X=a$. For the upper bound on $C$ use $30+\log_2 Z\le(.335-1/3)Z$ at $40000$ and thereafter.

Use the notation and reductions of SR §3 with these scales. We detail the parameter checks and the additional symmetry retained. Set
$$
        \sigma=(q-\lambda_a,\ldots,q-\lambda_2),\qquad
        \theta=(q^g,\sigma),\quad A=|\theta|=sb+N\le3a X^{1/6}.
$$
Use $V_i=\operatorname{Sym}^i V$ in sufficiently many letters. A group at a common degree uses symmetric power for even $q$ and exterior power for odd $q$. Write $W_\beta$ for the product of groups by degree in a multiset $\beta$. Denote by $J_{v,s,c}$ the image of the simultaneous derivative kernel at $v$ sites of degrees $0,\ldots,c$ on projection to degrees $s,\ldots,c$, in the chosen site character. Write $[Y]_\theta$ for the multiplicity of type $\theta$.

### The bounds from GE

The increment $T-T^-$ equals the capped kernel multiplicity $T_{<q}$ by GE §2. For $c=C$ or $C-1$ individually,
$$
 \sum_{\ell(\beta)\le b,\ c<\beta_i<q} B_\beta(c)\le T_{<q},
 \qquad B_\beta(c)=[W_\beta J_{b-\ell(\beta),s,c}]_\theta.             \tag{4}
$$
Indeed for a contributing profile $\ell(\beta)\le A/c\le6a X^{-1/6}$, so $(b-\ell(\beta))c>A+q$ as required in GE (4).

By GE §3 use marker counts in the degrees $s-g,\ldots,s-1$ totaling $j$, $K=a-j$ and the old high profile $\alpha$ of degrees in $(C,q]$. Here $|\alpha|\le2N$, $\ell(\alpha)\le\min(K,2X^{5/6})$ by excess over the floor $s-g$. The [marker argument](../fixed-excess-ties/Promotion.md) (MR), §3, keeps $m_1=\min(j,M)$ markers, since $M\ge sg$. It uses $g$ determinant remainders of degrees $D_i$ between $s+K$ and $q$. This includes $s=1$ by the degree-zero insertion in GE. As in SR, $w=\max(\alpha,D_1,\ldots,D_g)$ satisfies $K\le w\le2X$. In fact at $X=N<a$ the maximum is at most $s+N+M$ using the original counts. For $j\le M$ the remainders have degree $q$ and we separate $f=P$ low sites. Otherwise $f=0$. The remaining low count $v_0$ is at least $a-3X^{5/6}$.

If $w\le R$, necessarily $j>M$. At least $q-w$ markers started at the minimum, and hence
$$
           |\alpha|\ge N-(g+C)w\ge N-2CR\ge N/2.
$$
Here $2CR\le\sqrt{NX}/8$. Thus $w^2\ge N/2$ and
$$
            \ell(\alpha)\ge\sqrt N/(512U)\ge L_0 .
$$
Impose the [pair projection](../growing-excess/Insertion.md) on the largest old high degree and $D_1$ as in SR. The selected degree exceeds $C$ and at most $a-\ell(\alpha)$ sites are active at the first insertion. The projected pair will require second row at least $L_0$ on its containing type.

### The quotient and the retained markers

Use the low-kernel image $J$ and quotient $Q$ of GE §4. For the quotient the resolution gives $u\le2A/C\le6a X^{-1/6}$, $\ell=v_0-u\ge a-9aX^{-1/6}$. Thus $su<\ell$ since $s\le H$. The deleted row has size $e<s$, and $(C-s)u\le N+m_1s+s$ gives $u\le4X^{5/6}$ and $a-\ell\le7X^{5/6}$. The [reassignment](../all-fixed-excess/Reassignment.md) and [lifting](../all-fixed-excess/Lifting.md) steps of GE apply since $P\ge e$, $\ell-P\ge\max(3,s+1)$ and $2s+1\le d\le C-s-1$. The donor has degree above $C$ and is taken outside the pair when present.

When $w\le R$, in MR §3 leave the last group of markers at degree $s-1$ in its original character. The stages before it have kept at most $\sum_{i=s-g}^{s-2}i\le sg$ markers. Thus at least $\lceil Z\rceil P$ of the $M$ markers are in the last group. The pair projection uses different factors. Row deletion and the subsequent two determinant multiplications in reassignment §1 tensor with this group. In the substitution in its §2 a coefficient preserves the character on all sites receiving zero, and at most $s$ sites can receive positive amounts. The eliminated small factor there is one of the $P$ new factors, and the donor is an old high site. We can therefore retain a permutation group on
$$
                             d_*=\lceil Z\rceil P-s                  \tag{5}
$$
unchanged markers, chosen in fixed order. This uses no new record. In particular the group is retained *before* the comparison of local weight multiplicities.

### Common input

Thus $S$ is at most the sum of the terms of GE (6)
$$
 P_I=\left[J_{b-\ell(\delta)-h,s,c}\ W_\delta
                     \bigotimes_{i=1}^h V_{y_i}\right]_\theta,
$$
with the pair and marker restrictions just specified when $w\le R$. As there, $c=C$ for $J$ and $c=C-1$ for $Q$. The remaining external profile $\delta$ has degrees in $(c,q)$. The list $y$ includes all original full sites, the chosen maximum, the external determinants and markers, the $f$ separated degrees and the other labelled sites specified in GE §4. On contributing terms $v=\max_i y_i\le q$, with
$$
 \begin{gathered}
       .999w\le w-d\le v\le w+s,\quad v\ge\sqrt X/2,\quad \min y_i\le C+s,\\
       P\le h\le M+g+f+P+2s+4+2N/q\le U .
 \end{gathered}                                                       \tag{6}
$$
For the last bound, $2N/q\le 2^{26}HZ\le 2^{11}HZ^2$ by (1) at $X=a$ and trivially at $X=N<a$. Also $w\ge\sqrt{N/2}$ in both ranges.

For $w\le R$ there are no old full sites. Set $m=M$ on $J$ and $m=M+P-1$ on $Q$. There are at least $m$ entries at most $2s$, including the group (5), with
$$
            m+2\le h\le m+3s+3\le1.001m,\qquad
            h-d_*\le 2m/Z,\qquad 2.1m\le U .                       \tag{7}
$$
In fact $h-d_*\le P+sg+4s+3$, while $m\ge ZP$.

For fixed $c,f,h,\delta$ the record count SR (7) becomes
$$
                         X^{10s+25+.335 f}.                         \tag{8}
$$
Indeed $C^f\le X^{.335f}$ covers the separated entries and each of the $g+3+2s+4+2(s+3)$ remaining fields still has at most $12X$ choices. In particular the marker count at the minimum is recorded by its deficit from $a$, the resolution index by $a-\ell$, and all removed old degrees are at most $2X$. The untouched old profile is recovered as in GE. The choice of the $d_*$ markers follows from the recorded substitutions.

## 3. Distinct degrees at $w>R$

Use the running sums of SR §4. At each of the first $h-1$ positions, take an integer in an interval of length $D=v/(10h)$ immediately above or below the mean $\bar y$, choosing the side which keeps the running error from the mean in $[-D,D]$. The last entry is determined and within $D$ of the mean. All new degrees are in $[v/(2h),(1-1/(2h))v]$, hence above $C$ and below $q$. The original degrees dominate the new ones, by the maximum and the small entry in (6) as in SR.

Require all new entries to be distinct and avoid $\delta$. The number of positions on either side above or at the lower bound $v/(2h)$ is at most $8hN/v$ by excess over $s$, since this excess is at most $N+hs\le2N$ on $\delta$ and at most $N$ on a contributing output in (4). On reversal use the common lower bound $v\ge.99R$ when $f=0$ and $v\ge.99X$ when $f=P$.

* For $f=0$, $D\ge25\sqrt N$ and at most $\sqrt N$ old positions or output positions must be considered. Thus each free entry has at least $D-2-2(\sqrt N+h)\ge 8\sqrt N$ choices. This includes checking both of the last two positions at the final free choice.
* For $f=P$, $D\ge .099 X^{5/6}$ and at most $9 X^{1/3}\le X^{.334}$ positions are eligible, by (3) and $N\le X^{7/6}$. The same exclusions leave at least $X^{.830}$ choices per free entry.

For every assignment the two-coordinate strings give $P_I\le B_{\delta\sqcup x}(c)$ for the new list $x$. At fixed $c,f,h$ record the $h$ new positions in order at the output and then use (8). Sum the inequalities over assignments and divide by the minimum number of assignments per input. For $f=0$ the cost as a multiple of $T_{<q}$ is at most
$$
        X^{10s+25}\frac{(\sqrt N)^h}{(8\sqrt N)^{h-1}}
                           \le X^{-100H}.
$$
Here $h\ge P\ge 2^{14} HZ$ and $\sqrt N\le X$. For $f=P$ the cost is at most
$$
        X^{10s+25+.335P+.830-(.830-.334)h}\le X^{-100H}.
$$
No joint independence of assignments is required.

## 4. Two replacement degrees at $w\le R$

Apply SR §2 with $s_*=2s\le m$ and (6)–(7). Indeed $m\ge100000$, $v\ge1000h^2$, $.06v/h>C$, and at most $K\le w\le1.01v$ other sites lie in the indicated interval, since they can only be original high sites. Obtain $h-1$ copies of one new degree and one copy of a larger degree, both in $[.06v/h,(1-.06/h)v]\subset(C,q)$. Adjoin to the block every remaining occurrence of either of these two degrees. Write $\alpha_0,\beta_0$ for the input and output lists on the enlarged block of size $n=m+r$. Then $2\le r\le1.1m$ and $n\le U$. Reorder the input so the $m$ chosen small entries are last.

We need a margin that takes the length of a suffix into account. For $1\le j<n$ let $d_j$ be the sum of the largest $j$ entries of $\alpha_0$ minus that for $\beta_0$. We claim
$$
         d_j\ge .05\min(n-j,m)v/h
               \ge .02(n-j)v/h\ge 40(n-j)C.                         \tag{9}
$$
Consider a largest-$j$ selection in the output with $l$ changed entries. If $l>0$, restore the $l$ largest terms of $y$. By SR §2 this gains at least $.06(h-l)v/h$, including zero at $l=h$. Put $z=h-l$. There are at least $(m-z)_+$ small entries among those restored and $n-j-z$ omitted old entries. Exchange as many as possible, gaining at least $.06v/h-2s\ge.05v/h$ each. If $l=0$, exchange one old degree for $v$ and gain at least $.06(h-1)v/h$ by the actual upper bound on the larger new degree in SR §2. This proves the first inequality. The others use $n\le2.1m$, $v\ge\sqrt X/2$ and $h\le U$.

Let $G$ be the output permutation group within the two degree values. On input impose $G_0$, the product of the old groups at those degrees and the group on the $d_*$ markers in (5). Use the required characters $\chi,\chi_0$, trivial for even $q$, sign for odd $q$. The order ratio satisfies
$$
       |G|/|G_0|\le n^h/d_*!\le (3e)^{d_*}n^{2m/Z}\le2^{5m}.        \tag{10}
$$
Here $e$ in $3e$ is the base of natural logarithms. Indeed the images of the changed positions determine a coset modulo the old groups at the two new degrees, and $n/d_*\le3$ by (7). The marker group need not be a subgroup of the output group.

For each contributing local type $\omega$ the pair projection gives $\omega_2\ge C$. Matrix Cauchy bounds the input multiplicity by the weight multiplicity $K^{\chi_0}_{\omega,\alpha_0}$ in the indicated character, by dropping only the pair projection at this type. The target uses $K^\chi_{\omega,\beta_0}$. Applying the [weight lemma](Weights.md) by (3), (7), (9) and (10), then restoring the other tensor factors at type $\theta$, gives
$$
                        P_I\le 2^{-m}B_{\delta\sqcup x}(c).
$$
As in SR §5, the two degree values and counts cost at most $X^7$ choices. By (8) with $f=0$ and $m\ge ZP$, at fixed $c,h$ the cost relative to $T_{<q}$ is at most $2^{-m}X^{10s+32}\le X^{-100H}$. Summing the estimates of §§3–4 over fewer than $10X$ choices of range, $c,f,h$ proves (2). $\square$

## 5. First legal orders

At $a\ge2^{40000}$, $s>0$ and $s\min(g,s)\le H(a)$, fix the tail $\mu=(\lambda_2,\lambda_3,\ldots)$ and set
$$
      b_0=\max\{a,\lceil(|\mu|+q)/a\rceil\},\qquad
                   N_0=ab_0-|\mu|-q .
$$
Theorem 2 reduces the ordinary comparison at the given $b$ to that at $b_0$. The diagonal $b_0=a$ gives equality. Otherwise for a label of length at most $a$ we have $b_0\le q$ and $N_0<a$. Thus Theorem 1 already proves the initial comparison when
$$
                N_0\ge2^{40000},\qquad s(b_0-a)\le H(N_0).
$$
In this application $T^-=0$. Smaller separations at $b_0$ can require a further argument.

**Corollary (proposed).** Let $a\ge2^{40001}$, $s>0$ and $\bar g=\min(g,s)$. We have $S\le T$ if
$$
          s\bar g\le H(a/2),\qquad
        \left(q\le b+1\ \text{or}\
        (N\ge2^{40000}\ \text{and}\ s\bar g\le H(N))\right).
$$

Indeed use the proof of [SR §6](../symmetry-recovery/Proof.md), including its references. It treats $s\le2$ outright. At a failure for $s\ge3$, the length is at most $a$. Reduce $b$ to $\min(b,q)$ at fixed tail as there. Whenever a reduction occurs, $q\le b+1$ holds both before and after it, so no condition on the new $N$ is needed for this alternative. In reduced parameters $g=\bar g$ and $s\le 2^{-36}a$, so the same all-height bound gives
$$
           N<1003s(b-1)\log(2a)\le 2^{25}aH(a)\log_2 a .
$$
If $q\le b+1$ then $g\ge2$ and the same penultimate-row bounds in SR §6 imply $N\ge a/2$. Hence either alternative gives $X\ge2^{40000}$ and $sg\le H(X)$. This contradicts (2). $\square$

These are estimates for ordinary multiplicities. For overlap of the positivity statement with available asymptotic results see GE §7. The explicit onset is very large. Neither an initial comparison for all tails nor the unrestricted conjecture follows.
