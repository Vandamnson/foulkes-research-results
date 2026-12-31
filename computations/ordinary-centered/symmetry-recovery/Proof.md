# Using the input symmetry in the ordinary Foulkes comparison

Research draft of 31 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. This note depends on earlier research drafts. Independent mathematical review and formal verification are pending.

## 1. A larger range for growth and monotonicity

Write $\lambda\vdash ab$, $a<b$, $q=\lambda_2=a+s$, $g=b-a$, $N=\lambda_1-q$ and
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Use $S^-,T^-$ at $(a,b-1)$ with the first row shortened by $a$, keeping every other row. Take them both to be zero if $N<a$. An order is legal when its first row has length at least $q$. All logarithms are natural.

**Theorem 1 (proposed).** Put $X=\min(a,N)$ and $H=X^{3/25}$. If
$$
      X\ge2^{40000},\qquad 1\le g\le s,\qquad sg\le H,\qquad
                         N\le a^{1.121},                            \tag{1}
$$
then
$$
                   \boxed{\quad T-T^-\ge X^H S .\quad}              \tag{2}
$$

**Theorem 2 (proposed).** Suppose $a\ge2^{40000}$, $N\ge a$. If $b\le q$ assume $sg\le a^{3/25}$. Then
$$
                      T-S\ \ge\ T^- - S^- .
$$
In particular the ordinary difference is nondecreasing at a fixed tail throughout the legal orders $b\ge a$ whenever $q\le a+a^{3/50}$.

Theorem 2 follows from Theorem 1 and [fixed-tail monotonicity](../fixed-tail-increase/Proof.md) (FT), Theorem 2. Indeed (2) applies through $N=a^{1.121}$ at $b\le q$. Beyond it use $2^{25}\log(2a)\le a^{.001}$ and $s\le a^{.120}$ in FT (3). At $b>q$ the source is constant and the target cannot decrease. For the last assertion use $sg\le s^2$ whenever a condition is required.

The bounds extend [the growing-excess comparison](../growing-excess/Proof.md) (GE) and FT, Theorem 1, replacing $1/25$ by $3/25$. The onset remains explicit and very large. As explained in FT §2, the first legal order can lie strictly above $a$. In that event the monotonicity assertion alone leaves an initial comparison.

### Why keep the input symmetry?

When changing a list of degrees to more balanced ones, some new degrees can already occur many times. Imposing the final permutation character on the whole enlarged list costs a factor as large as a factorial. But the old positions at the new degrees already have the required character amongst themselves. A family of [highest polynomials separating permutations](Graph.md) lets us multiply the input space by the order of this old group at the cost of changing the partition by a rectangle. The [interlacing argument](Chains.md) removes this rectangle, gaining weight multiplicity at the same time. This is useful when a large gap occurs near the top of the partition. When the gaps are further down, we modify many pairs of rows in separate time intervals.

We prove (2) by retaining the filtrations, projections and lifting constructions in GE. We give the new parameter estimates and degree choices in detail. All uses of the growth lemma in GE are replaced. As in GE, labels with more than $a$ rows have zero source by Pieri and nonnegative target increment by adding a site. Henceforth pad $\lambda$ to length $a$.

## 2. Using just two replacement degrees

We give an alternative to the balancing construction in GE. Suppose $m\ge100000$, $m+2\le h\le1.001m$, a nonnegative integer list $y$ of length $h$ has maximum $v\ge1000h^2$, and at least $m$ positions have entries at most $s_*\le h$. Suppose at most $1.01v$ other old positions have entries in
$$
                    [.06v/h,(1-.06/h)v].                           \tag{3}
$$
One can replace $y$ by $h-1$ copies of $p$ and a single $p'$ in this interval, of the same total, so that after adjoining all old entries at $p,p'$ the rank $n$ is at most $2.1m$ and every proper prefix has surplus at least $v/(20n)$ at the input.

Indeed let $Y=\sum y_i$, $\bar y=Y/h$ and $z=(Y-v)/(h-1)$. Then $\bar y\le.002v$. Allow integers
$$
                 z+.06v/h\le p<\bar y,\qquad p'=Y-(h-1)p.
$$
The allowed range has at least $.93v/h$ integers, by $\bar y-z=(v-\bar y)/(h-1)$. We have $p<\bar y<p'$ and $p'\le v-.06(h-1)v/h$, proving (3). Every given old entry can equal either $p$ or $p'$ for at most one choice altogether. Thus some choice meets at most $(1.01/.93)h\le1.09h$ old positions. The resulting rank is at most $2.09h\le2.1m$.

For $0<j<h$, the average of the smallest $h-j$ original entries is at most $z$, whereas the $h-j$ smallest replacement entries are all $p$. Thus the first $j$ original entries in decreasing order exceed the sum of the first $j$ replacements by at least $(h-j)(p-z)\ge.06v/h$. For a proper prefix in the enlarged sorted output using exactly $j$ changed entries, replace them by the top $j$ original ones. If there are no changed entries, exchange one old entry in the prefix for $v$. If all the changed entries occur there, restore the original list and exchange one small entry for an omitted old position. These endpoint exchanges give a gain of at least $.06v/h-s_*\ge v/(20h)\ge v/(20n)$. The output has at most two new values and no varying counts to record.

## 3. The inputs to the degree comparison

Use the notation of GE §§2–4. Thus
$$
 \sigma=(q-\lambda_a,\ldots,q-\lambda_2),\quad
 \theta=(q^g,\sigma),\quad A=|\theta|=sb+N .
$$
Take
$$
 \begin{gathered}
 C=\lceil X^{.375}\rceil,\quad d=\lfloor C/3\rfloor,\quad
 R=\sqrt N\,X^{.124},\\
 P=\lceil100000H\rceil,\qquad M=P+sg,\qquad L_0=\lceil X^{.375}\rceil .
 \end{gathered}
$$
We have $X^{.0005}\ge2^{20}$, $X\le N\le X^{1.121}$, $X^{.624}\le R\le X^{.6845}$, $A\le3aX^{.121}$ and $M\le100002H$. Decimal exponents are exact. The same power convention $F$ on sites means symmetric for even $q$ and exterior for odd $q$. All references to numbered equations of GE below concern the finite arguments there.

### Separation and the projected pair

GE §2 gives $T-T^-=T_{<q}$ by integration in the full site. For each $c=C,C-1$ we have GE (4),
$$
 \sum_{\ell(\beta)\le b,\ c<\beta_i<q}B_\beta(c)\le T_{<q},
 \qquad B_\beta(c)=[W_\beta J_{b-\ell(\beta),s,c}]_\theta .           \tag{4}
$$
Here $W_\beta$ is the product of grouped sites at the indicated degrees, $J$ the image of the full derivative kernel after imposing a degree floor. Indeed $\ell(\beta)\le A/c\le6aX^{-.254}$ on contributing profiles, so $(b-\ell(\beta))c>A+q$, as required for the full-kernel lift.

In the source bound of GE §3 let $j$ count the markers, $K=a-j$, and let $\alpha$ be the high profile in $(C,q]$. By the same excess count
$$
      |\alpha|\le2N,\qquad \ell(\alpha)\le2X^{.746}.
$$
Apply GE (5) with $m=\min(j,M)$ retained markers of degrees $t_i<s$ and determinant remainders $D_1,\ldots,D_g$. Indeed $M\ge\sum_{i=s-g}^{s-1}i$. When $s=1$ the sole marker degree is zero. The insertion lemma cited below includes this degree, so the same argument of GE §3 applies. The maximum $w$ among the old high degrees and these remainders satisfies $K\le w\le 2X$. For $X=N<a$, this uses the bound $N+s+M$ on the remainders by the original marker counts, exactly as in GE. When $j\le M$ all remainders have degree $q$ and we separate $f=P$ low sites. Otherwise $f=0$. The remaining low kernel has site count $v\ge a-3X^{.746}$.

If $w\le R$, then $j>M$ and
$$
     |\alpha|\ge N-(g+C)w\ge N-3\sqrt N X^{.499}\ge N/2 .
$$
Indeed at least $q-w$ markers are at the minimum, so the marker excess is at most $gw$ and the low sites use at most $KC$. Thus $w^2\ge|\alpha|\ge N/2$ and
$$
             \ell(\alpha)\ge \sqrt N\, X^{-.124}/2
                       \ge X^{.376}/2\ge L_0 .
$$
As in GE impose a projection to second row at least $L_0$ on the pair of the largest old high degree with $D_1$ before the remaining insertions. The [pair insertion lemma](../growing-excess/Insertion.md) applies because the selected old degree exceeds $C$ and the first stage uses at most $a-\ell(\alpha)$ sites. It preserves the grouped factors on the other old positions. We do not impose the projection if $w>R$.

### Returning to a kernel that lifts

Use the decomposition into the image $J$ and quotient $Q$ of GE §4. In the quotient the resolution there gives $u\le2A/C\le6a X^{-.254}$ and $\ell=v-u\ge a-9aX^{-.254}$. Now $su<\ell$, so the removed row has size $e<s$ by Pieri. From $(C-s)u\le N+ms+s$ we get $u\le4X^{.746}$. The row deletion and reassignment in GE §4 apply with $P\ge e$, $k=\ell-P\ge\max(3,s+1)$, and $2s+1\le d\le C-s-1$. The donor has degree above $C$ and is taken outside the pair when present. These are all the size conditions of the [lifting](../all-fixed-excess/Lifting.md) and [reassignment](../all-fixed-excess/Reassignment.md) steps there.

Consequently $S$ is bounded by the sum of terms in GE (6),
$$
 P_I=\left[J_{b-\ell(\delta)-h,s,c}\ W_\delta
                         \bigotimes_{i=1}^h \operatorname{Sym}^{y_i} V
               \right]_\theta ,                                    \tag{5}
$$
with the pair projection imposed for $w\le R$. Here $c=C$ on $J$, $c=C-1$ on $Q$, the profile $\delta$ has levels in $(c,q)$, and $y$ is the labelled list of GE §4. Use only nonzero terms. Thus $v_*=\max y_i\le q$ by Pieri. Also
$$
 \begin{gathered}
    .999w\le w-d\le v_*\le w+s,\qquad v_*\ge\sqrt X/2,\qquad
                      \min y_i\le C+s,\\
     P\le h\le M+g+f+P+2s+4+2N/q\le X^{.122}.
 \end{gathered}
$$
Here $2N/q\le2X^{.121}$ bounds the old full count. In the range $w\le R$ there are no old full sites, $m=M$ and $f=0$. In this range put $m_0=M$ on $J$ and $m_0=M+P-1$ on $Q$. Then at least $m_0$ entries are at most $2s$, with
$$
      m_0+2\le h\le m_0+3s+3\le1.001m_0,\qquad
                         2.1 m_0\le X^{.121}.                        \tag{6}
$$

At fixed $c,f,h,\delta$ the record count GE (8) becomes at most
$$
                           X^{10s+25+.376 f}.                         \tag{7}
$$
Indeed $C\le X^{.376}$ bounds the choices for each separated entry. The marker fields, with the minimum count recorded by its difference from $a$, cost at most $X+1$ choices apiece since at most $X$ sites lie above the minimum. We have $a-\ell\le7X^{.746}$ on the quotient. The same list of $g+3+2s+4+2(s+3)$ fields suffices for the counts, kernel indices, allocations and removed old degrees, each with at most $12X$ possibilities. No individual Schur labels are recorded.

## 4. Distinct assignments when $w>R$

Use the mean and dominance comparison of GE §5 with a bound on the **running sum**. Write $\bar y=\sum_i y_i/h$ and $D=v_* /(10h)$. For the first $h-1$ entries keep $e_i=\sum_{j\le i}(x_j-\bar y)$ in $[-D,D]$, starting with $e_0=0$. If $e_{i-1}\le0$ use the interval $[\bar y,\bar y+D]$, otherwise $[\bar y-D,\bar y]$. Each interval has length $D$ and enforces both $|e_i|\le D$ and $|x_i-\bar y|\le D$. The last entry is determined by subtraction and meets the same mean bound. Since the old list contains a maximum and one entry at most $C+s$, the new entries are in $[v_* /(2h),(1-1/(2h))v_*]$. In particular they are strictly above $C$ and below $q$. At each proper prefix of length $i$ the old surplus above $i\bar y$ after sorting is at least $\min(i,h-i)(v_*-C-s)/h$, while that of the new list is at most $\min(i,h-i)D$. This gives dominance.

Require the new entries to be distinct and to avoid the entire old profile $\delta$. Put $\epsilon=(\log_X N-1)/2\in[0,.0605]$. Use the following powers:
$$
 \begin{array}{c|cc}
         & U & V'\\\hline
 f=0&.501+\epsilon&.499+\epsilon\\
 f=P&.877&.244
 \end{array}
$$
The total excess above $s$ on $\delta$ is at most $N+hs\le2N$ by (5), and on any contributing output profile in (4) it is at most $N$. Hence at most $8hN/v_*$ positions on either side can have degree at least $v_* /(2h)$. This bound is at most $9\sqrt N X^{-.002}\le X^{V'}$ for $f=0$, using $v_*\ge.99R$. At $f=P$ we have $v_*\ge.99X$, giving at most $9X^{.243}\le X^{V'}$. These estimates also apply in reverse using the respective common lower bounds $.99R,.99X$ for $v_*$.

The interval length $D$ is at least $.099\sqrt N X^{.002}$ for $f=0$ and $.099X^{.878}$ for $f=P$. Thus at least $D-2-2(X^{V'}+h)\ge X^U$ choices remain at each free entry, even at the last free choice when one imposes exclusions for both remaining entries and avoids equality of the two.

For every such assignment, two-coordinate transfers give $P_I\le B_{\delta\sqcup x}(c)$ by dominance, with no character required at a new value. At a given output record the $h$ new positions in order, leaving $\delta$ and the choices in (7). Summing the comparisons over assignments and dividing by the lower bound on the outgoing count gives at fixed $c,f,h$
$$
      X^{10s+25+.376 f+U-(U-V')h}\,T_{<q}
                         \le X^{-100H}T_{<q}
$$
as an upper bound for the contribution. Here $U-V'=.002$ or $.633$, and $h\ge P\ge100000H$.

## 5. Two degrees when $w\le R$

Use §2 with $m=m_0$, $v=v_*$ and $s_*=2s$. We have $v\ge1000h^2$ and $.06v/h>C$ by $.5-.122>.375$. The interval in (3) is strictly below $q$. Only original high sites can meet this interval, so the number of eligible other sites is at most $K\le w\le1.01v_*$. The last inequality uses $d\le.001w$, since $w^2\ge N/2$ here. Choose the two new values $p,p'$ as in §2 and adjoin all positions of $\delta$ at either of them to the block. Let $n$ be the enlarged size. Then
$$
         m_0+2\le h\le n\le 2.1m_0\le X^{.121}.
$$

For a contributing type $\omega$ on this block, the projected pair gives $\omega_2\ge L_0$. Let $\alpha_0$ and $\beta_0$ be the ordered input and output lists for the enlarged block. The extra positions retain their original degrees. Let $G_0$ permute just these **extra** positions within each of the two degree groups, and let $G$ permute all the positions in the enlarged output within each group. The required characters are the trivial character at even $q$ and the sign character at odd $q$ on both groups. The index satisfies
$$
                   |G|/|G_0|\le n^h\le n^{1.001m_0} .
$$
Indeed a coset is specified by the images of the $h$ changed positions in order. The $m_0$ chosen small entries of $\alpha_0$ are outside the extra positions, so put these $m_0$ small entries last as required by the weight lemma.

By matrix Cauchy, after forgetting the pair restriction on this type alone, the input multiplicity is at most $K^{\chi_0}_{\omega,\alpha_0}$. The bound **retains** all the imposed characters of $G_0$. The desired output multiplicity is $K^\chi_{\omega,\beta_0}$. Equation (3) and the prefix argument of §2 give the margin $v_* /(20n)$, and the maximum on the enlarged input is still $v_*$. Thus all hypotheses of [the uniform weight estimate](Chains.md), §6, hold by (6). Restoring the spectator factors and taking type $\theta$ gives
$$
                 P_I\le X^{-m_0/200} B_{\delta\sqcup x}(c).
$$
The old groups at $p,p'$ were included in full, so the output has exactly the required symmetries. The choice of $p,p'$ precedes the decomposition at $\omega$, even though the argument proving the weight estimate can vary with that label.

The two values and their new counts require at most $X^7$ records by $v_*\le2X+s$ and (6). Removing the new entries recovers $\delta$. By (7) with $f=0$, the cost for fixed $c,h$ is at most
$$
                X^{10s+32-m_0/200} T_{<q}\le X^{-100H} T_{<q}.
$$
There are fewer than $10X$ choices of range, $c,f,h$ in §§4–5. As $10X\,X^{-100H}\le X^{-H}$, summing proves (2) even when $T_{<q}=0$. $\square$

## 6. The first legal order and positivity

Write $\lambda=(ab-d,\mu)$, where $d=|\mu|$. Let
$$
         b_0=\max(a,\lceil(d+q)/a\rceil), \qquad N_0=ab_0-d-q .
$$
Suppose $a\ge 2^{40000}$, $s>0$ and $s\min(s,b-a)\le a^{3/25}$. If $b_0=a$, Theorem 2 gives $T\ge S$ at every legal order up to $b$, starting with equality. Otherwise one comparison at $b_0$ suffices. For a label of length at most $a$ one has $b_0\le q$. Thus when $b_0>a$ this initial comparison already follows from Theorem 1 if
$$
              N_0\ge \max\{2^{40000},(s(b_0-a))^{25/3}\}.
$$
This leaves the possibility of a tied or nearly tied first row.

**Corollary (proposed).** Suppose $a\ge2^{40001}$ and $b>a$. For $s=\lambda_2-a>0$ put $\bar g=\min(s,b-a)$. Then $S\le T$ if
$$
  s\bar g\le (a/2)^{3/25}, \qquad
  \left( q\le b+1 \quad\text{or}\quad
       N\ge\max\{2^{40000},(s\bar g)^{25/3}\}\right).                 \tag{8}
$$
In particular the comparison holds for all heights when $s>0$ and $q\le\min\{b+1,a+(a/2)^{3/50}\}$.

Follow [GE §7](../growing-excess/Proof.md). For $s=1$ use [Liu's maps theorem](https://hexagonmath.org/pdf/2612.05491v1#page=1) and for $s=2$ use [the two-excess comparison](../two-excess-all-gaps/Two-letters.md). Suppose there is a failure at $s\ge3$. There are at most $a$ rows. Reduce $b$ to $\min(b,q)$ by fixed-tail stability, shortening only the first row as in GE §1. The new label remains legal since $d\le(a-1)q$, and is still a failure. This change only occurs when $q\le b+1$, an inequality that persists. Use the reduced parameters below, with $g=\bar g$.

Since $s\le (a/2)^{.120}\le2^{-36}a$, [the all-height estimate](../all-height-excess/Proof.md) §5 (10) gives
$$
           N<1003s(b-1)\log(2a)\le a^{1.121}.
$$
Here $2006\log(2a)\le a^{.001}$. If $q\le b+1$, then $s-g\le1$ and $g\ge2$. By [the two-receiver estimate](../two-color-transfer/Proof.md) when $g=2$ and [the penultimate-row estimate](../linear-penultimate/Proof.md), Theorem 1, when $g>2$, we have $\lambda_{a-1}<\max(218,50(g+1))$. Hence
$$
             N=|\sigma|-(s-g)a\ge 2(q-\lambda_{a-1})-a\ge a/2.
$$
In both alternatives of (8) we have $X=\min(a,N)\ge\max\{2^{40000},(sg)^{25/3}\}$. Theorem 1 now contradicts the failure. $\square$

The result concerns the ordinary comparison. It does not prove injectivity of a prescribed map. For overlap with asymptotic work, see GE §7 and FT §1. In particular positivity alone in a wider range for sufficiently large $a$ follows from the estimates discussed there. Here the onset is explicit, and Theorems 1–2 concern the increment. The unrestricted conjecture remains open.
