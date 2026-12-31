# A quantitative gain for ordinary Foulkes multiplicities

Research draft of 31 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. We use earlier research drafts. Independent mathematical review and formal verification are pending.

## 1. Statement

Take $a<b$, $\lambda\vdash ab$ of length at most $a$, padded by zeros, and write
$$
    S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
    g=b-a,\qquad q=\lambda_2=a+s,\qquad N=\lambda_1-q.
$$

Write $T^-=[s_{(\lambda_1-a,\lambda_2,\ldots)}]h_{b-1}[h_a]$ if $N\ge a$, and put $T^-=0$ otherwise. Thus the subtracted term uses the same tail.

**Theorem (proposed).** Put $X=\min(a,N)$ and $H=X^{1/25}$. Suppose
$$
   X\ge 2^{40000},\qquad 1\le g\le s,\qquad
        sg\le H,\qquad N\le a^{1.041}.                               \tag{1}
$$
Then
$$
                       \boxed{\quad T-T^-\ \ge\ X^H S .\quad}        \tag{2}
$$
In particular $T\ge X^H S$. If $b>q>a$ this latter bound holds with the **reduced** $X,H$ whenever (1) holds after replacing $b$ by $q$ and shortening just the first row by $a(b-q)$. This follows from [fixed-tail stability](../singleton-angles/Proof.md), §1. The shortened label is legal since $\sum_{i>1}\lambda_i\le(a-1)q$. We make no claim about the increment at the original larger gap by this reduction.

The lower bound on $X$ is explicit and very large. No asymptotic result from another paper enters (2). The proof uses the finite constructions cited below. Longer labels have $S=0$ by Pieri. The unrestricted ordinary conjecture remains open.

### Examples and scope

At gap one the theorem allows $s$ as large as $X^{1/25}$. At $b=q$ it allows $s$ up to $X^{1/50}$. Even at fixed $s$ the first-row difference $N$ can grow arbitrarily slowly as $a\to\infty$.

For a positive source, let $b=q=a+1$ be even and $\lambda=(b+N,b^{a-2},b-N)$ for even $0<N\le a$. In (3) below $\sigma=(N)$ and the source is a symmetric translation kernel on $a$ sites with minimum zero. It contains the nonzero polynomial $\sum_{i<j}(y_i-y_j)^N$ in one letter. In general a multiplicative bound allows joint zeros.

Section 7 compares the result with the qualitative and quantitative consequences of Liu's preprints.

### Idea

We build on the [fixed-excess argument](../all-fixed-excess/Proof.md) (FE). Its proof assigns some source summands to target summands of exactly the same size. To gain a factor even there, we separate a block of low sites and use a degree filtration **before** splitting off the part of a derivative kernel that lifts. This creates many choices when a full determinant is still available. In the other range the total number of short factors after determinant insertions is already large. A related separation of low positions by degree occurs in [Liu, *Foulkes inequalities near a rectangle*, Corollary 6.1](https://hexagonmath.org/pdf/2612.05492v1#page=20).

When many degrees coincide, a [projected determinant insertion](Insertion.md) ensures that a pair of external sites has a large second row. This step uses the freedom to restrict the inserted letters to a subspace. A [weight estimate in growing rank](Weights.md) (W) then handles the permutation characters by interpolation on the moment curve and modifications of interlacing patterns. In this part of the proof we use at most three new degrees for a large block of sites.

We use the [lifting lemma](../all-fixed-excess/Lifting.md) (L), [reassignment lemma](../all-fixed-excess/Reassignment.md) (RA), and [marker reduction](../fixed-excess-ties/Promotion.md) (MR). All uses of arguments previously given with fixed excess are justified at the parameters here.

## 2. Scales and kernels

Take
$$
 \begin{gathered}
  \sigma=(q-\lambda_a,\ldots,q-\lambda_2),\qquad
  \theta=(q^g,\sigma),\qquad A=|\theta|=sb+N,\\
    |\sigma|=(s-g)a+N,\qquad \ell(\theta)<b,\\
    C=\lceil X^{.39}\rceil,\quad d=\lfloor C/3\rfloor,\quad R=X^{.60},
    \quad P=\lceil10000 H\rceil,\qquad M=P+sg .
 \end{gathered}                                                       \tag{3}
$$
In particular $X^{.0005}\ge 2^{20}$, $X\le N\le X^{1.041}$, $X\le a$, $M\le10002H$ and $A\le3a X^{.041}$. Decimal exponents are exact.

In sufficiently many ordinary letters $V$ put $V_i=\operatorname{Sym}^i V$. Use $F^u$ for symmetric power at even $q$, exterior power at odd $q$, and $F_*^u$ for the opposite. Write $[X]_\nu$ for the multiplicity of $\mathbf S_\nu V$ in $X$, and use products for tensor products. For a multiset $\alpha$ of degrees let $W_\alpha$ group the $V_i$ by their degrees with convention $F$ as in MR. Write $|\alpha|$ for its total and $\ell(\alpha)$ for its length.

Let $L_{v,t,c}$ be the kernel of the simultaneous derivatives on $v$ sites of degrees $t,\ldots,c$, with the chosen permutation character, the derivatives being set to zero on generators at $t$. Put
$$
 J_{v,t,c}=\operatorname{im}(L_{v,0,c}\longrightarrow L_{v,t,c}),
 \qquad Q_{v,t,c}=L_{v,t,c}/J_{v,t,c}.
$$
Projection discards terms with a site below degree $t$. By MR (1),
$$
      S=[L_{a,s-g,\infty}]_\sigma,\qquad T=[L_{b,s,q}]_\theta,
              \qquad T_{<q}:=[L_{b,s,q-1}]_\theta\le T.
$$
Indeed the complementary labels have length below the respective site counts and the same nonnegative total excess $N$. Degrees above $q$ cannot contribute by Pieri. These arguments include $s=1$, where the source floor is zero.

### The increment equals the capped multiplicity

We have $T_{<q}=T-T^-$. If $N<a$ a degree-$q$ site is impossible since $q-s=a$, so suppose $N\ge a$. Use the [complementary site argument](../one-over/Proof.md), §§A–D, with threshold $s$ on $b-1$ and $b$ sites. The complementary label on $b-1$ sites is $\theta^-=(q^{g-1},\sigma)$ of length below $b-1$, with total excess $N-a\ge0$.

For clarity, transpose in the purely odd alphabet of dimension $q$. A degree-$q$ site becomes a single generator $Z_{\rm top}$ of determinant weight. Its parity is even since the original site character is $\operatorname{sgn}^q$. Differentiation in this generator commutes with all the collected letter contractions. Its kernel is exactly the cap $q-1$. On the required types it maps onto the kernel on $b-1$ sites, with the determinant shift $\theta'=(\theta^-)' +(1^q)$.

Indeed, a vector on the latter sites lifts to the full floor-zero kernel by §B of that argument. In odd letters every such full kernel vector on labelled sites is a product of all $q$ simultaneous contractions applied to a vector. A change of site coordinates turns these into contractions on just the first site, so one can multiply by its top monomial to get a preimage. Project the preimage to the site character and then to minimum $s$. These projections intertwine the contractions. Integrate that preimage in the commuting variable $Z_{\rm top}$ and apply the $q$ contractions again. This gives a joint-kernel vector, and differentiation in $Z_{\rm top}$ recovers the prescribed vector. Complete reducibility gives surjectivity at the indicated types. Transposing back proves the identity.

## 3. Filtrations and a block of labelled sites

For $c=C,C-1$ we use
$$
  B_\beta(c)=[W_\beta J_{b-\ell(\beta),s,c}]_\theta,\qquad
  \sum_{\beta:\ c<\beta_i<q} B_\beta(c)\le T_{<q}.                    \tag{4}
$$
Take only legal site counts. This is L §1 with upper cap $q-1$. Every contributing profile has $\ell(\beta)\le A/c\le 6a X^{-.349}$, hence $(b-\ell(\beta))c>A+q$ as required for the full floor-zero Laplacian. The bound holds separately at each cutoff.

In MR (3) the source upper bound has marker counts $n_i$ in degrees $s-g\le i<s$, $j=\sum n_i$, $K=a-j$ and an old high profile $\alpha$ in $(C,q]$ of length at most $K$. Keep only nonzero terms
$$
 \left[\left(\bigotimes_{i=s-g}^{s-1} F^{n_i}V_i\right)
                      W_\alpha L_{K-\ell(\alpha),s,C}\right]_\sigma .
$$
Put $t=s-g$. Every site has degree at least $t$, and the excess above this floor totals $N$. Hence $n_t\ge a-N$, $K\le N$, $|\alpha|-t\ell(\alpha)\le N$ and $|\alpha|\le2N$ as $C\ge 2t$.

Put $m=\min(j,M)$. MR (4) bounds each term by
$$
    [Z W_\alpha L_{a-m-\ell(\alpha),s,C}]_\theta,\qquad
          Z=\left(\bigotimes_{i=1}^m V_{t_i}\right)
             \left(\bigotimes_{r=1}^g V_{D_r}\right).               \tag{5}
$$
Here $t\le t_i<s$ and $s+K\le D_r\le q$ are determined by the marker counts. MR applies since $M\ge\sum_{i=t}^{s-1}i$. No high-profile lifting hypothesis is needed for this upper bound. A pair projection will be imposed in (5) in the smaller degree range below.

Let $w$ be the maximum of the $D_r$ and the degrees of $\alpha$, so $w\ge K$. Use the following two choices.

* For $j\le M$, every $D_r=q$ and $w=q$. Put $f=P$.
* For $j>M$, put $f=0$. We already have $m=M$ short labelled sites.

In both cases $w\le 2X$. This is clear if $X=a$. If $X=N<a$, each old high degree is at most $N+t$. For $j\le M$ one has $a\le N+M$. For $j>M$, MR §3 uses at least $n_t-\sum_{i=t}^{s-1}i$ insertions at each stage except the last, and $j-M$ at the last. Thus all $D_r\le s+N+M\le2X$.

Polarize $f$ of the low sites in (5), retaining the original character on the others. Filter by the sum of the degrees of these $f$ sites. A derivative on this block lowers that degree strictly. On the associated graded only the other sites have a differential. Thus (5) is at most the sum over ordered lists $s\le z_i\le C$ of
$$
           [Z(\textstyle\bigotimes_{i=1}^f V_{z_i}) W_\alpha
                             L_{v,s,C}]_\theta,\qquad
                   v=a-m-\ell(\alpha)-f .
$$
Taking kernels gives an upper bound since the leading part of each kernel vector belongs to the associated graded kernel. The polarization itself is injective by multiplication back. There are enough low sites since $\ell(\alpha)\le 2N/C$ and $v\ge a-3X^{.651}$. This is where the terms with no markers acquire a large number of labelled factors.

### When the largest degree is small

If $w\le R$, then $j>M$. In MR §3 the first determinant has degree $q-r$ with $r\le n_{s-g}$, including at $g=1$. Hence $n_{s-g}\ge q-w$. In the original nonzero summand the markers have total at most $(s-g)a+gw$ and the low sites at most $KC$. Therefore
$$
        |\alpha|\ge N-gw-KC\ge X-3X^{.99}\ge X/2 .
$$
Since $|\alpha|\le K w\le w^2$, we have $w\ge X^{.49}$ here and also when $w>R$. Moreover
$$
       \ell(\alpha)\ge|\alpha|/w\ge X^{.40}/2
                                  \ge\lceil X^{.38}\rceil .
$$
Polarize a largest old site of $\alpha$. Impose the projection onto second row at least $\lceil X^{.38}\rceil$ on its pair with the first determinant remainder $D_1$ in (5), in insertion order. Use the projection **in place of** the original grouping on this site, leaving the remaining group intact. By the [projected insertion lemma](Insertion.md), this still gives an upper bound. Indeed the selected old degree exceeds $C$, and the first stage meets at most $a-\ell(\alpha)$ sites since all old high sites are inert. When $g=1$ this applies separately at every count of the degree-$s$ receptors as in MR §3. Subsequent stages act away from the projected pair, which remains in the external tensor.

## 4. Returning to a kernel that lifts

Split the last kernel into $J$ and $Q$. The first part is already in the required form. For the second part use L and RA as in FE §4. We give the bounds here.

1. For a low label $\eta$ the resolution in L §2 gives a sum over positive indices $\ell$, with $u=v-\ell$. The contribution is bounded by a multiplicity in $F_*^\ell V_{s-1}\otimes F^u V_C$ at $\gamma$. Deleting row $\ell+1$ of length $e$ and adding a column of height $\ell$ gives $\eta$. The finite cohomology computation yields $Cu\le2A$, so $u\le6a X^{-.349}$ and $\ell\ge a-9a X^{-.349}$. Thus $su<\ell$ and Pieri gives $e\le(s-1)\ell/(\ell+1-u)<s$. We also need a bound at scale $X$. By L (2),
   $$
       (C-s)u=|\eta|-sv+e\le N+ms+s.
   $$
   Indeed only the $m$ retained short slots outside this low kernel can have negative excess above $s$. Consequently $u\le 4 X^{.651}$.
2. Set $k=\ell-P$. By RA §1 use row deletion followed by the two minors. This gives a core of type $\xi=\rho+(1^k)$ weighted by $[F_*^k V_{s-1}]_\rho$, then $P$ labelled degrees in $[1,s]$, the $u$ cap sites of degree $C$ with at most $e$ lowered and separated, and the original external factors. Here $P\ge e$. The intermediate Schur labels are summed out as in RA (4).
3. When $w>R$ select a donor of degree $w$ among the $D_r$ and $\alpha$. When $w\le R$ choose any other old $\alpha$ site outside the projected pair, possible by §3. Let $w_0>C$ denote the donor degree. Use RA §2 to eliminate one of the $P$ new small factors of degree at most $s$. This distributes its degree between the core and up to $s$ external sites, counting the core as one recipient. It works because $\ell(\theta)<b$. A share $r$ for the core gives a horizontal strip of size $r$ with length kept at $k$. The donor now has degree $w'\in[w_0,w_0+s]$. The pair projection survives the substitution, even when a member of the pair receives an increment, by [the two-column argument](Insertion.md), §3.
4. By RA §3 replace this strip by a strip of size $d$ and the donor by one of degree $w'-(d-r)$. This loses no multiplicity since $r\le s\le d$, $\xi_k\le s$ and $w'\ge d+s$. By L §3 the sum of the resulting core types with their weights is bounded by $J_{k+1,s,C-1}$. Its finite hypotheses $k\ge\max(3,s+1)$ and $2s+1\le d\le C-s-1$ hold. The $k+1$ sites now include the freed site.

### Common form and counting

Use $c=C$ for the $J$ case and $c=C-1$ for the $Q$ case. The new low count is $v$ or $k+1$ respectively. Take as labelled all of $Z$, the $f$ separated sites, one site of original degree $w$, the projected pair if present and every old site of degree $q$. For $Q$ include the donor, the $P-1$ remaining small sites and all lowered or incremented external sites. Count overlaps just once. Write $y$ for the resulting list, $h$ for its length and $\delta$ for the remaining external profile in $(c,q)$. Thus the common upper bounds have the form
$$
     P_I=\left[J_{b-\ell(\delta)-h,s,c}\ W_\delta
                                \bigotimes_{i=1}^h V_{y_i}\right]_\theta ,
                                                                        \tag{6}
$$
with the pair projection imposed for $w\le R$. Here $I$ comprises all discrete choices made for the term. Drop zero terms.

Write $v_*=\max y_i$. Then $w-d\le v_*\le w+s$. The list includes $m$ entries at most $2s$, and in the $Q$ case a further $P-1$ such entries. Each separated site of the block of size $f$ has degree at most $C+s$. In particular there is always an entry at most $C+s$. Also
$$
       P\le h\le M+g+f+P+2s+4+2N/q\le X^{.042}.
$$
Here the old full count is at most $2N/q\le2X^{.041}$. For $w\le R$ there are no old full sites, $f=0$, $m=M$, and
$$
       m_0+2\le h\le m_0+3s+3\le1.05m_0,\qquad
       m_0=\begin{cases} M& (J),\\ M+P-1&(Q).\end{cases}
       \qquad 4m_0\le X^{.0405}.                                      \tag{7}
$$

At fixed $J$ or $Q$, $f,h,\delta$ the number of records $I$ is at most
$$
                         X^{10s+25+.391f}.                         \tag{8}
$$
To see this, first record the ordered separated degrees in at most $C^f\le X^{.391f}$ ways. All other fields below use at most $12X\le X^{1.001}$ possibilities each.

* Record the $g$ marker counts (use $a-n_t$ instead of $n_t$). They cost at most $X+1$ choices each since at most $\min(a,N)$ sites can have positive excess.
* For $Q$ record $a-\ell,u,e$ and specify the losses of total $e$ and the substitution allocations with at most $2s$ fields. Use indices, one possible recipient for the entire core and padding for unused entries. Fix the eliminated small site by the specified order. Here $u\le4X^{.651}$ and $a-\ell=m+\ell(\alpha)+f+u\le7X^{.651}$. There are at most $P+u+m+g+\ell(\alpha)+f$ external positions under consideration.
* Record the donor, maximum, paired old site and old full count in four fields. Besides full sites, the removed old degrees above $C$ come from the donor, maximum, paired old site and recipients. For each of at most $s+3$ roles keep the old degree and index if needed, including a null code. The old degrees are at most $2X$.

Reconstruct $\alpha$ from the part of $\delta$ above $C$ and these records, restoring each removed site once. Untouched degree-$C$ sites in $\delta$ come only from the cap sites in the $Q$ case. Use fixed orders within all profiles. The number of fields is at most $g+3+2s+4+2(s+3)$ beyond the separated degrees, giving (8). No intermediate Schur labels have been recorded.

## 5. Distinct assignments for $w>R$

Use (6) without a pair. Write $\bar y=\sum y_i/h$. Change the $h$ degrees to distinct integers $x_i$ of the same total, avoiding every value of $\delta$, with
$$
            |x_i-\bar y|\le v_* /(10h),\qquad
           \frac{v_*}{2h}\le x_i\le (1-1/(2h))v_* .
$$
The second bounds follow from the first using the maximum $v_*$ and the entry at most $C+s$. In particular $C<x_i<q$, since $v_*\ge .99w$, $h\le X^{.042}$, $w>R$ and $v_*\le q+s$.

Choose the first $h-1$ integers within $v_*/(40h^2)$ of the mean and the last by subtraction, ensuring the mean bound. Use the following exponents.
$$
\begin{array}{c|cc}
 & \text{outgoing } U &\text{incoming } V'\\ \hline
 f=0 & .515 & .485\\
 f=P & .915 & .085
\end{array}                                                          \tag{9}
$$
On a contributing input, $\sum_{i\in\delta}(i-s)\le N+hs\le2N$ since the low kernel has minimum $s$. On any contributing output in (4), $\sum_{i\in\beta}(i-s)\le N$. A site of degree at least $v_*/(2h)$ has excess at least $v_*/(4h)$. Thus at most $8hN/v_*\le X^{V'}$ old sites can forbid a choice, using $v_*\ge .99X$ for $f=P$. Each free interval has at least $v_*/(20h^2)-1$ integers. At the last free choice impose the exclusions for the determined entry as well and forbid the one possible equality of the last two. Thus each free choice has at least
$$
             v_*/(20h^2)-1-2(X^{V'}+h)-1\ge X^U
$$
possibilities by (1), (3) and $h\le X^{.042}$. There are at least $X^{U(h-1)}$ ordered assignments.

By the elementary surplus estimate in [the earlier weight lemma](../fixed-excess-ties/Lemma.md), §6, the old list dominates the new one. At prefix $i$ the surplus over $i\bar y$ is at least $\min(i,h-i)(v_*-C-s)/h$ for the old list and at most $\min(i,h-i)v_*/(10h)$ for the new. Two-coordinate transfers on the labelled factors therefore give for **each** assignment
$$
                P_I\le B_{\delta\sqcup\{x_1,\ldots,x_h\}}(c).
$$
The changed degrees have no final coincidences requiring a character.

In reverse, at fixed $h,f,c$, record the ordered list of new degrees. Each is among at most $X^{V'}$ positions by the corresponding minimum size bound, using $.99R$ or $.99X$ for the lower bound on $v_*$. Removing them gives $\delta$, so (8) applies. Sum over the assignments, divide by the outgoing count and apply (4). This bounds the contribution relative to $T_{<q}$ by
$$
      X^{10s+25+.391f+U-(U-V')h}\ \le\ X^{-200H},
$$
since $h\ge P\ge10000H$ and $s\le H$. Such bounds are multiplicative inequalities, also valid when $T_{<q}=0$. Only a count of records is needed, with no requirement of independent images across assignments.

## 6. Repeated degrees for $w\le R$

Apply W §5 with base parameter $X$ to $y$, with $m_0$ in place of $m$, $s_*=2s$ and $v=v_*$. We have (7), $v_*\ge .99w\ge X^{.49}/2$. Potentially colliding old entries lie in $[v_* /(10h),(1-1/(10h))v_*]$, strictly above $C$ and below $q$. Their number is at most $K\le w\le1.05v_*$. The lemma yields a list $x$ of $h$ new entries of at most three distinct degrees. Join every old occurrence of these degrees to the changed block, leaving such occurrences unchanged. Its enlarged length $n$ is at most $4m_0$ with $n-m_0\ge2$.

Every contributing label $\omega$ on this enlarged input contains one of the projected two-row types, so $\omega_2\ge X^{.38}$. Its input multiplicity is at most the ordered weight multiplicity by discarding the projection and all symmetries inside this block. W (1) and matrix Cauchy bound that multiplicity by $X^{-m_0/200}$ times the output multiplicity with **all** required permutation characters among the equal degrees. Indeed these are linear characters of a weight stabilizer, and every group meeting the changed list is entirely within this block. Tensoring with all untouched factors and extracting type $\theta$ now gives
$$
                         P_I\le X^{-m_0/200} B_{\delta\sqcup x}(c).
$$
Record the three values and their counts, padding if needed, in at most $(3X+1)^3(h+1)^3\le X^7$ ways since $v_*\le 2X+s$. Removing their new occurrences recovers $\delta$ even if old sites have those same degrees. By (8) with $f=0$, the comparison for fixed $c,h$ costs at most
$$
                  X^{10s+32-m_0/200}T_{<q}\le X^{-30H}T_{<q}.
$$
There are fewer than $10X$ choices of the two ranges, $c,f,h$ together. Adding §5 and using $10X\, X^{-30H}\le X^{-H}$ proves $S\le X^{-H}T_{<q}$, which is (2). $\square$

## 7. Consequences and comparison with previous results

### Increasing the first row

If $N\ge a$, put $S^-=[s_{(\lambda_1-a,\lambda_2,\ldots)}]h_a[h_{b-1}]$. Under (1),
$$
     (T-S)-(T^- - S^-)\ge (X^H-1)S+S^-\ge0 .
$$
This compares the two ordinary differences at a fixed tail, increasing $b-1$ to $b$. At larger original gaps the fixed-tail reduction only transfers the full-target bound of §1. For instance, take $a$ odd, $q=a+1$, reduced label $(3q,q^{a-3})$ and original $b=aq$, extending the first row by $a(b-q)$. At the reduced label $\sigma=(q,q)$ and the source contains the nonzero symmetric translation-invariant highest vector
$$
           \sum_{i<j<k}\det(y_i-y_k,y_j-y_k)^q
$$
in two letters. It is nonzero by evaluation on real plane vectors since $q$ is even. At the original gap the source is unchanged but $|\theta|=q(b-a+2)>b(q-1)$. Thus the original capped multiplicity is zero. The identity of §2 still applies there by the same complement and integration proof, since $b>q$ causes no restriction on the target side.

### A sufficient condition with an explicit onset

**Corollary (proposed).** Suppose $a\ge2^{40001}$, $b>a$. For $s=\lambda_2-a>0$ put $\bar g=\min(b-a,s)$. The ordinary comparison $S\le T$ holds if
$$
  s\bar g\le(a/2)^{1/25}\quad\text{and}\quad
  \left(\lambda_2\le b+1\ \text{or}\
        N\ge \max\{2^{40000},(s\bar g)^{25}\}\right).                \tag{10}
$$
In particular it holds for every height and gap when
$$
                  \lambda_2\le\min\{b+1,\ a+(a/2)^{1/50}\}.
$$

Use [Liu, *Maps and rank defects in the Foulkes problem*, Theorem A](https://hexagonmath.org/pdf/2612.05491v1#page=1) when $s\le1$ and the [two-excess comparison](../two-excess-all-gaps/Two-letters.md) at $s=2$. Otherwise a failure has at most $a$ parts. Reduce $b$ to $\min(b,q)$ as in §1. Use the reduced parameters below, so $g=\bar g$. A change only occurs in the first alternative of (10).

We have $s\le(a/2)^{1/25}\le2^{-36}a$. By [the all-height estimate](../all-height-excess/Proof.md), §5 (10), any reduced failure satisfies
$$
     N<1003s(b-1)\log(2a)\le a^{1.041}.
$$
Indeed $2006\log(2a)\le a^{.001}$ at the stated cutoff and the ratio of the right side to the left increases. In the first alternative of (10) we have $s-g\le1$, so $g\ge2$. By the [two-receiver estimate](../two-color-transfer/Proof.md) at gap two and the [linear penultimate-row estimate](../linear-penultimate/Proof.md), Theorem 1, at larger gaps, $\lambda_{a-1}<\max(218,50(g+1))$. Hence
$$
    N=|\sigma|-(s-g)a\ge2(q-\lambda_{a-1})-a\ge a/2.
$$
In either alternative $X=\min(a,N)\ge\max\{2^{40000},(sg)^{25}\}$. This contradicts (2). $\square$

### What follows already from asymptotic estimates

For perspective, use Mingchang Liu's [*A reduction of the uniform asymptotic Foulkes conjecture to five comparisons*](https://hexagonmath.org/pdf/2612.06971v1#page=2) (R) and [*Foulkes inequalities near a rectangle*](https://hexagonmath.org/pdf/2612.05492v1#page=2) (P). The observations here use their stated estimates, with no attempt to verify the full preprints. They do not enter (1)–(10).

For $a<b\le2a$, the proof of R Proposition 2.1 gives, along any sequence of failures with $a\to\infty$,
$$
 J_a=\sum_{i\le\lfloor a/2\rfloor}
       \log(1+(\lambda_i-\lambda_{a+1-i})/a)=O(\log a),\qquad
     g\mu=O(a\log a),\qquad \mu=\lambda_{\lfloor a/2\rfloor+1}.
$$
These two steps require only R Theorem B and (1.2) since the ratio is already bounded. By P Corollary 9.1 this forces $\mu<2a^{1-10^{-6}}$. At most $O(1)$ of the opposite differences exceed $a^{3/2}$, and the others total $O(a^{3/2})$ by the chord bound for $\log(1+x/a)$. Thus
$$
    ab-\lambda_1\le a\mu+O(\lambda_2)+O(a^{3/2}).
$$
In particular for $\lambda_2\le(1+2^{-36})a$ we may first reduce $b$ as above when $\lambda_2>a$, then use [the prefix-area criterion](../prefix-transfers/Area.md), (A), since the tail has size $o(a^2)$. Smaller second parts are covered by Liu's maps theorem. So positivity alone in a wider linear range follows for sufficiently large $a$ from those inputs. This deduction supplies no numerical onset.

There is quantitative overlap too. For any fixed $M'>0$, a sequence satisfying $T<a^{M'g}S$ with $b\le2a$ would still have $J_a=O_{M'}(\log a)$ and $g\mu=O_{M'}(a\log a)$. Indeed, if $J_a/\log a\to\infty$ on a subsequence, R Theorem B at ranks $a$ through $b$ and (1.2) give $T/S\ge e^{cgJ_a/2}/(2b^g)$ for some fixed $c>0$. If $g\mu/(a\log a)\to\infty$ then $J_b/\log a\to\infty$ by the new zero rows. As in R Proposition 2.1 the Weyl dimension ratio is at least $\exp(c'g\mu)$ for some fixed $c'>0$. The number of weights times $2b!$ is at most $\exp(O(a\log a))$, so R (1.2) at $b$ again gives a contradiction.

In (1), $\mu\ge a/2$ for large $a$ since $A\le3a^{1.041}$ bounds the total deficit from $q$ below the first row. Thus in that last argument $g=O_{M'}(\log a)$. When also $\lambda_1\ge b+2a^{.98}$, [P Corollary 6.1](https://hexagonmath.org/pdf/2612.05492v1#page=20) gives $T\ge a^{.001\lceil a^{.005}\rceil}S$ in the remaining range, ruling out $T<a^{M'g}S$ eventually. This deduction concerns the full target. The present theorem gives a specified gain in the increment, with an explicit onset and with $N$ allowed to grow slowly.
