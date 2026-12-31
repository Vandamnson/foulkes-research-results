# The ordinary Foulkes comparison at every fixed second-row excess

Research draft of 31 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. The proof uses earlier project drafts. Independent mathematical review and formal verification are pending.

## 1. Statement

For $a<b$ and $\lambda\vdash ab$, put
$$
     S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$

**Theorem (proposed).** For every fixed integer $s_0$ there is an $a_0(s_0)$ such that
$$
  \boxed{\qquad a\ge a_0(s_0),\qquad \lambda_2\le a+s_0
                       \quad\Longrightarrow\quad S\le T.\qquad}
$$
The onset is uniform in the gap $b-a$, height, parity and remaining parts. No repetition of the second part is required. Equivalently, along any sequence of failures with $a\to\infty$, the excess $\lambda_2-a$ must tend to infinity.

The theorem concerns the ordinary multiplicities. It gives neither a practical onset nor an injection for a specified Foulkes map. The unrestricted conjecture remains open.

### Idea of the argument

In a complemented model, a derivative is set to zero at a prescribed minimum site degree. Separating the high degrees leaves a kernel on low sites. Earlier work lifted this separation term by term when many parts equal the second part. Without that hypothesis, we can still lift the image of a kernel with minimum zero. The quotient can be large. We compare the **whole quotient** with a small fraction of the target.

Three operations make this possible.

1. Cohomology bounds the quotient by a Schur multiplicity with an extra short row. Removing that row, then multiplying by a minor, leaves a large group of minimum-degree sites and many small labelled factors.
2. A highest vector with fewer rows than sites can be recovered from substitutions of a single site. We use this to free one small site. A horizontal strip from a large degree then gives it a new degree strictly between the minimum and the cutoff. This puts the new low character back inside the part that lifts.
3. Redistribute the other labelled degrees. For large degrees we have many distinct choices. In the denser range a two-site projection and a weight multiplicity bound pay for collisions, signs and all the preceding losses.

We give the low-degree arguments separately in [Lifting](Lifting.md) and [Reassignment](Reassignment.md). In particular the short row in Step 1 can have any of the finitely many lengths $0,\ldots,s-1$ at fixed excess $s$. This is why one argument handles arbitrarily many fixed columns beyond $a$.

### Relation to a near-rectangle result

There is also a short deduction of the stated conclusion by combining an earlier estimate here with [Mingchang Liu, *Foulkes inequalities near a rectangle*, Theorem A](https://hexagonmath.org/pdf/2612.05492v1#page=1). Indeed on a sequence of failures reduced as in §2, the gap is at most $s$ and
$$
     \sum_{i=1}^a(\lambda_i-b)_+
           \le N+a(s-g)=O_s(a\log a).
$$
This is exactly within the range of that theorem. For the displayed bound the first part contributes $N+s-g$ and each remaining part contributes at most $s-g$. This deduction needs the upper estimate on $N$ in (1) but no lower estimate. The argument below gives a separate proof without using the near-rectangle theorem. It develops a comparison for the part of a low kernel which fails to lift from minimum zero.

## 2. Reduction and notation

Use the [repeated-part draft](../fixed-excess-ties/Proof.md) (RP), its [marker reduction](../fixed-excess-ties/Promotion.md) (MR), and its [weight lemma](../fixed-excess-ties/Lemma.md) (WL). Suppose the theorem fails along a sequence with $a\to\infty$. By [Liu, Theorem A](https://hexagonmath.org/pdf/2612.05491v1#page=1), we can pass to a subsequence with $\lambda_2=q=a+s$ for a fixed $s\ge2$. One can also use the corollary of RP for the small excesses.

Use RP §2 through its equation (3). The source is nonzero, so pad to $a$ rows. Reduce $b$ to $\min(b,q)$ while keeping the tail fixed. Continue to write $b,\lambda$ for the reduced data. Thus
$$
 \begin{gathered}
   g=b-a\in[1,s],\quad N=\lambda_1-q,\quad
   \sigma=(q-\lambda_a,\ldots,q-\lambda_2),\quad \theta=(q^g,\sigma),\\
    \ell(\theta)<b,\qquad |\sigma|=(s-g)a+N,\qquad
    A=|\theta|=sb+N,\qquad
       N/a\longrightarrow\infty,\qquad A=O_s(a\log a).              \tag{1}
 \end{gathered}
$$
These estimates do not use the number of ties. The lower estimate for $N$ uses the [fixed-distance row thresholds](../fixed-rank-polynomials/Proof.md), Theorem A, at each fixed distance, and the upper estimate uses [the all-height estimate](../all-height-excess/Proof.md), §5 (10).

Take
$$
  C=\lceil a^{2/5}\rceil,\qquad R=a^{3/5},\qquad
  d=\lfloor C/3\rfloor,\qquad M=s^2+100(s+4),\qquad P=10000(s+10).
$$
All implicit constants can depend on $s$. Thus $g,M,P$ are bounded. The choices $C,R,M$ agree with RP for its auxiliary exponent $1/10$. We do **not** assume the cutoff hypothesis MR (2).

For a sufficiently large ordinary alphabet $V$ put $V_i=\operatorname{Sym}^i V$. Write $F^u$ for the symmetric power at even $q$ and exterior power at odd $q$, and $F_*^u$ for the opposite. Write $[X]_\nu$ for the multiplicity of $\mathbf S_\nu V$ in $X$. Products denote tensor products. For a multiset of degrees $\alpha$, $W_\alpha$ is the tensor product of the $V_i$ grouped by their degrees with convention $F$, as in MR. Write $|\alpha|$ for its total and $\ell(\alpha)$ for its number of entries.

Use $L_{v,t,c}$ for the kernel of the simultaneous projected derivatives on $v$ sites of degrees $t,\ldots,c$, with the chosen permutation character. Define
$$
 J_{v,t,c}=\operatorname{im}(L_{v,0,c}\longrightarrow L_{v,t,c}),
 \qquad Q_{v,t,c}=L_{v,t,c}/J_{v,t,c}.
$$
The projection discards every summand having a site of degree below $t$. MR (1) gives
$$
        S=[L_{a,s-g,\infty}]_\sigma,\qquad
        T=[L_{b,s,q}]_\theta,\qquad T_{<q}:=[L_{b,s,q-1}]_\theta .
$$
No degree above $q$ contributes at $\theta$ by Pieri. We will use [Lifting, §1](Lifting.md) in the following forms for $c=C,C-1$.
$$
\begin{aligned}
 T_{<q} &\ge\sum_{\beta:\ c<\beta_i<q}[W_\beta J_{b-\ell(\beta),s,c}]_\theta,\\
 T-T_{<q} &\ge\sum_{\beta:\ c<\beta_i\le q,\ q\in\beta}
                            [W_\beta J_{b-\ell(\beta),s,c}]_\theta.
\end{aligned}                                                        \tag{2}
$$
Exclude profiles of length exceeding the site count. We apply different lower bounds on $T_{<q}$ separately, each with a coefficient tending to zero.

## 3. Taking out the part that lifts

The upper bound MR (3) uses counts $n_i$ of markers of degrees $s-g\le i<s$, their sum $j$, and a high profile $\alpha$ of length at most $K=a-j$ in $(C,q]$. **Discard any input** for which the following original source multiplicity vanishes.
$$
   \left[\left(\bigotimes_{i=s-g}^{s-1}F^{n_i}V_i\right)
                   W_\alpha L_{K-\ell(\alpha),s,C}\right]_\sigma.
$$
MR (4) bounds each remaining input by
$$
     \big[Z W_\alpha L_{v,s,C}\big]_\theta,\qquad
     Z=\left(\bigotimes_{i=1}^m V_{t_i}\right)
       \left(\bigotimes_{r=1}^g V_{D_r}\right),\qquad
     m=\min(j,M),\quad v=a-m-\ell(\alpha).                           \tag{3}
$$
Here the labelled degrees $0\le t_i<s$ and $s+K\le D_r\le q$ are fixed by the count list. The indexing of the $D_r$ is immaterial. Since $|\alpha|\le A$, we have
$v=a+O_s(a^{3/5}\log a)$.

Split the low factor in (3) into $J$ and $Q$. For $j=0$ the $J$ terms together cost at most $T-T_{<q}$. Indeed each $D_r=q$, and all full symbols may be grouped without loss at type $\theta$ by the final argument of MR §3. In the purely odd alphabet of dimension $q$, the full symbol is even and spans a line. Removing the $g$ full symbols recovers each input. Apply (2) at $c=C$.

For $j>0$, apply RP §§3–6 with $J_{v,s,C}$ in place of the common low factor. Those sections use this factor only by tensoring on both sides of the high comparisons. Their lower bound on the total high degree in the denser range uses the original source summand, which we already required to be nonzero. Consequently the sum of these $J$ terms is at most $o(1)$ times the first sum in (2) at $c=C$. In particular it is $o(1)T_{<q}$.

It remains to prove
$$
                    \sum_{\text{retained inputs}}
           \big[Z W_\alpha Q_{v,s,C}\big]_\theta
                         \ \le\ o(1)T_{<q}.                          \tag{4}
$$
This includes $j=0$. All such estimates denote multiplicative bounds, valid also if the right-hand multiplicity is zero.

## 4. From the quotient to one extra low site

Let $w$ be the largest of the $D_r$ and the degrees in $\alpha$. Then $w\ge K$. The original nonzero input gives
$$
       (s-g)a+N=|\sigma|\le(s-1)a+K\max(C,w).
$$
By (1), $w/\sqrt a\to\infty$ uniformly on these inputs. In particular $C=o(w)$. Choose one of the factors of degree $w$ as a donor, polarizing out of its group if necessary. Polarizing specified sites from a group is injective by multiplication back.

Here are the steps in the quotient estimate. We use $\ell$ for a resolution index, distinct from the marker count $j$.

* By [Lifting, §2](Lifting.md), at an occurring low type $\eta$ the quotient is bounded by a sum over $\ell>0$, $u=v-\ell$ and $0\le e<s$. The summand is a multiplicity in $F_*^\ell V_{s-1}\otimes F^u V_C$ at a partition $\gamma$. Deleting its row $\ell+1$ of length $e$ and adding a column of height $\ell$ gives $\eta$. Here $\ell=a+O_s(a^{3/5}\log a)$.
* Put $k=\ell-P$. By [Reassignment, §1](Reassignment.md), the row deletion and a minor give a bound with a core of type $\xi=\rho+(1^k)$, weighted by $[F_*^k V_{s-1}]_\rho$. Outside this core there are $P$ labelled factors of degrees in $[1,s]$, $u$ sites of degree $C$ with at most $e$ of them lowered and separated, and the old factors $Z W_\alpha$. The total site count is $b$, counting the core as $k$. All intermediate low types have been summed out.
* Eliminate one of the $P$ small factors by [Reassignment, §2](Reassignment.md). Its degree $z\le s$ is distributed between the core and up to $s$ external sites. A share $r$ for the core gives a horizontal $r$-strip, keeping length $k$. The donor now has degree $w'\in[w,w+s]$.
* By [Reassignment, §3](Reassignment.md), combine the enlarged core and the donor and split them again. We can use a horizontal $d$-strip on $\xi$ instead, still at length $k$, leaving donor degree $w'-(d-r)$. The comparison of the two strip counts loses no multiplicity. It applies since $\xi_k\le s$ and $w/d\to\infty$.
* By [Lifting, §3](Lifting.md), the sum of these new core types, including their weights from $\rho$, is bounded coefficientwise by $J_{k+1,s,C-1}$. Its hypotheses hold since $k=a+o(a)$ and $2s+1\le d\le C-s-1$ eventually. The $k+1$ sites now include the freed site. The external factors no longer depend on the core labels.

Thus a summand after these operations has the form
$$
                   \left[J_{k+1,s,C-1}\ W_\delta
                                       \bigotimes_{i=1}^n V_{y_i}\right]_\theta.
                                                                        \tag{5}
$$
Take as labelled every remaining small factor, all of $Z$, the donor, all lowered or incremented external sites, and every old site of degree $q$. Include each just once, splitting off sites from their groups as needed. The untouched profile $\delta$ has degrees in $[C,q-1]$. Thus $n+\ell(\delta)=b-k-1$. The list $y$ has three useful properties.

* At least $P-1$ entries are at most $2s$.
* The maximum $w_*$ lies in $[w-d,w+s]$.
* $P\le n=O_s(\log a)$, because the old raw-$q$ count is $O_s(A/q)$, and all other selections are bounded. If $w\le R$ then $n$ is bounded in terms of $s$ alone.

In the dense case we shall also select two more old sites, with a projection on that pair. All the preceding bounds on $y$ still hold, including the bound on $w_*$. In either case write $I$ for the initial input with its discrete choices through this selection. Write $P_I$ for (5), with the projection in the dense case. We use the following deliberately loose uniform count. Given the untouched profile $\delta$ and the new low count $k+1$, one can recover $I$ using at most
$$
                    O_s(a^{10s+20})                               \tag{6}
$$
possible records.

Indeed, the marker counts have at most $(a+1)^g$ choices. The counts $u,\ell$ and $e$ cost $O_s(a^2)$. The specification of the losses adding up to $e$ on the $P$ small and $u$ cap sites costs at most $(P+u+1)^s$ even using labelled site indices. For the substitution use at most $(b+1)^s$ choices recording each recipient, with the whole core one recipient. The donor, the optional pair and the old full count cost at most $(b+1)^4$ choices of indices and count. Besides the full count, the removed old sites of $\alpha$ are just the donor if taken there, at most $s$ recipients and the possible pair. Their old degrees and roles cost $O_s((q+1)^{s+3})$, allowing coincidences and overlaps. To reconstruct, take the part of $\delta$ strictly above $C$, restore these sites and the full count without duplications, then use the specified operations. The unchanged degree-$C$ sites come only from the $u$ cap sites. We can order the original sites within each profile in a fixed way. Repeated occurrences of degree $q$ need only a count, with any special roles already recorded. No ordering of all positions of a repeated degree is needed. This proves (6) with room to spare. Neither $\rho$ nor any of the intermediate Schur labels are recorded, by the coefficient comparisons in the two appendices.

## 5. Assignments when $w>R$

For every output profile $\beta$ in $[C,q-1]$ put
$$
                B_\beta=[W_\beta J_{b-\ell(\beta),s,C-1}]_\theta,
          \qquad \sum_\beta B_\beta\le T_{<q}                        \tag{7}
$$
by (2). For $w>R$ use (5) without the additional pair. Replace $y$ by $n$ distinct degrees $x_i$ of the same total, avoiding all degrees of $\delta$ and satisfying
$$
         |x_i-\bar y|\le w_*/(10n),\qquad
                        \bar y=\sum_i y_i/n .
$$
Their lower bound is $w_*/(2n)$, and their upper bound is $(1-1/(2n))w_*$ since one original entry is at most $2s$. Thus $C<x_i<q$ for large $a$, even if $w_*>q$, as $w_*\le q+s$ and $n=O_s(\log a)$.

There are at least $(c w_*/n^2)^{n-1}$ ordered choices with $c>0$ absolute. Choose the first $n-1$ entries within $w_*/(40n^2)$ of $\bar y$, the last by subtraction. There are $O_s(n a\log a/w_*)=o(w_*/n^2)$ old entries large enough to forbid, by (1). This applies to contributing inputs only, as we may assume. Exclude these and previously chosen entries. For the last free choice impose the same exclusions on the determined entry and avoid the one possible equality between the last two. This gives the claimed count uniformly.

The old list dominates the new one. Indeed the surplus of its first $i$ largest entries over $i\bar y$ is at least $\min(i,n-i)(w_*-2s)/n$ by WL §6, while the new surplus is at most $\min(i,n-i)w_*/(10n)$. Two-coordinate transfers therefore give
$$
                  P_I\le B_{\delta\sqcup\{x_1,\ldots,x_n\}} .
$$
The new degrees have no coincidences requiring a symmetry. The low count agrees because $\ell(\delta)+n=b-k-1$.

For a fixed $n$, record the $n$ new entries in order. Each corresponds to one of $O_s(na^{2/5}\log a)$ positions of the necessary size in the output. Removing them gives $\delta$, and the output already specifies $k+1$. Apply (6). Summing the comparison over the ordered assignments and dividing by the minimal outgoing count gives an upper bound relative to $\sum B_\beta$ of
$$
     O_s(a^{10s+20})
         \frac{(O_s(na^{2/5}\log a))^n}{(c' a^{3/5}/n^2)^{n-1}}
                  \ \le\ O_s(a^{10s+21-(1/5-o(1))n}).
$$
No independence of different assignments is needed in this double count. Since $P\le n=O_s(\log a)$, this is summable over $n$ with total $o(1)$.

## 6. Assignments when $w\le R$

Here $K\le w\le R$. The nonzero original input gives
$$
                 |\alpha|\ge|\sigma|-(s-1)a-KC\ge N-O_s(a)
$$
since $RC=O(a)$. After the bounded number of selections in §4, the untouched entries strictly above $C$ still have total $W$ with $W/a\to\infty$. There were no old full entries in this case.

As in RP §5, polarize those untouched entries temporarily. On each pair of them project onto the sum of its two-row types with second row at least $w^{1/4}$. These projections are jointly injective on type $\theta$. In detail the cross term $\Omega_{ij}$ on two sites of degrees $x_i,x_j$ has eigenvalue $x_i x_j-h(x_i+x_j+1-h)$ at second row $h$. If every projection killed a unit vector, each expectation would be at least $(1-o(1))x_i x_j$ since $w^{1/4}=o(C)$. Twice the sum would have expectation at least $(1-o(1))W^2$ as $w=o(W)$. But the total Casimir estimate of RP §5 gives at most $qW$, since each contributing type on those sites is contained in $\theta$. This is a contradiction.

Sum over these pair choices. For each component keep the required symmetries on all unselected sites, since the projection commutes with them. Use (5) with the two selected degrees added to $y$, removed from $\delta$ and with the specified projection. In this range $n$ stays bounded.

Choose the replacement degrees as
$$
      \underbrace{p,\ldots,p}_{n-1},\ \ p'=\sum_i y_i-(n-1)p ,
         \qquad |p-\bar y|\le w_*/(40n^2).
$$
As in §5 these are well above $C$ and below $q$. We can choose $p$ so that the number of occurrences of $p,p'$ in $\delta$ is bounded in terms of $s$. Indeed none are at $C$, and the untouched entries above $C$ number at most $K\le w$. Each occurrence can contribute at most twice to the sum of collision counts over the possible $p$, and there are $\gg_s w$ choices. Make one such choice.

Include **all** these colliding sites in the selected tensor, keeping their degrees unchanged. The total number $n'$ of sites in this tensor is bounded. Ignore the old group symmetries here for an upper bound. By containment, every contributing label $\omega$ on the selected tensor has $\omega_2\ge w^{1/4}\ge w_*^{1/5}$ for large $a$. Its multiplicity is at most the ordered weight multiplicity at the input. There are at least $P-1$ entries at most $2s$, and $n'-(P-1)\ge2$. The margin of WL §6 holds, since the changed entries include $w_*$ and a small entry, and all unchanged entries are among $p,p'$, bounded away from both endpoints by a positive multiple of $w_*$. Apply WL (2) with $P-1$ small entries and the required full output stabilizer character. Every member of a group meeting the changed sites was included. Tensoring the comparison with all untouched factors gives
$$
                    P_I\le O_s(w_*^{-(P-1)/5})\,
                                  B_{\delta\sqcup\{p^{n-1},p'\}}.
$$

Record $n,p,p'$ at cost $O_s(a^2)$. Removing these $n$ new entries leaves exactly $\delta$, even when some unchanged entries have those same values. Since $w_*\ge\sqrt a$ eventually, (6) bounds the sum in this range by
$$
                O_s\left(a^{10s+22-(P-1)/10}\right)
                                   \sum_\beta B_\beta=o(1)T_{<q}.
$$
This and §5 prove (4). The estimates of §3 now give
$$
          S\le (T-T_{<q})+o(1)T_{<q}\le T
$$
eventually, a contradiction. This proves the theorem. $\square$

## 7. Dependence on the fixed excess

The bound on $N$ from below in (1) uses row thresholds at arbitrarily large fixed distances. In §4 the numbers of labelled sites, the power of $a$ in the counting loss and the number of determinant factors all depend on $s$. In §6 the ranks in WL are bounded in terms of $s$, and its constants depend strongly on the rank. The argument does not yet control an arbitrary unbounded excess.
