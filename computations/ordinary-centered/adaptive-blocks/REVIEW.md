# Internal review of the two width estimates

The draft and checks were developed in the same AI-assisted investigation. A separate review of Sections 2–9 against [Ordered blocks](../ordered-blocks/Proof.md) and [its companion](../ordered-blocks/Direct-blocks.md) found a collision in the initial encoding of the distinguished singleton. The revision described below repairs it. A subsequent review addressed the substitution in Section 10. Both arguments use the earlier complement, generator and exactness results cited in the proof. Independent mathematical review and formal verification are pending.

## 1. The literal singleton

In the initial version, $p_D^*=s+\kappa+4KL$ was independent of $g_D$. For $w=3,j=2$ the two trees having a root and one child, both counts one and levels $(1,2)$ or $(2,1)$, have only one satellite, namely $D$. Their maps were identical. Both used the same reserved and literal coordinates, the same profile set and the same parameter exponents. The two generator copies would give a relation already in one generator's site degree.

In the revision the distinguished power is
$$
          \ell_D=4KL+2g_D+\eta,\qquad \eta\in\{0,1\}
$$
with $\eta$ chosen for even total. The ordinary $\ell_i$ have fixed parity from $d_i,q$, so this choice is independent of $I,\beta$. Giving literal variables and the literal term in the marker bound zero weight during the $v$ step preserves the other profile tests. The size bound separates $D$ from the ordinary satellites. After recovering all ordinary degrees from their sizes and $A$ intersections, the total degree determines $\beta$, even before recovering $g_D$. The two candidates for $\ell_D$ from $p_D,\beta$ are consecutive and the total parity picks exactly one. This gives $g_D=\lfloor(\ell_D-4KL)/2\rfloor$ and restores the entire list of groups.

## 2. Marker coordinates and filtrations

The coordinate changes of OB preserve total letter weight. At defect at most $B_*$ the original marker data have at most $B_*$ letters outside $A$, so the reserved set always has size at most $H+B_*\le2L$. Every core position has at least $2L+2$ omissions before adding the original marker. Distinct letters there from any marker substitutions number at most $H+B_*$. Thus projecting the full variable away introduces no commutator in this region on the original generator maps. Degree projection on the reserved set is linear and equivariant.

After retaining only polynomial small factors, an ordinary satellite has degree at most $p_i$, and $D$ has at most $p_D=\beta+\ell_D-\varepsilon$ by parity. Here $\varepsilon$ is independent of the profile since total parity and every ordinary parity are fixed. The normalized $u$ weight is bounded above by $\sum d_i-\varepsilon$. Equality forces no centered marker letters on the core, and all remaining core data are the reserved set. Maximizing the core $A$ count then preserves the exact $A$ intersections on every satellite. The adjusted $v$ weight at ordinary positions is the negative square of the error from (4). Its marker correction is well defined on equal-degree orbit monomials. Each degeneration is bounded separately at a fixed site degree, and nonvanishing minors lift back in reverse order.

For $n_i=s-|T_i\cap A|$ we have $t_i\le n_i$, $|T_i\setminus A|=n_i-t_i$ and $\sum n_i\le L$ since $\sum(n_i-1)$ is the satellite part of the defect. Thus $Kn_i\le\ell_i\le3Kn_i$ at ordinary sites and the literal profile fits $[4KL,5KL]$. The sum is below $9KL$ and every ordinary size is below $3KL-1$. These are compatible with one common choice of profiles on the enlarged spaces.

## 3. Dyadic words

At scale $r$ the ordinary word halves have sizes in $[Kr/4,3Kr]$ by $r/2<n_i\le r$ and the extra $Kt_i$ term. At $D$ use $r/2<L\le r$. The scales in a row satisfy $\sum r_i^{\rm sc}\le4L$. The tuple count includes the local forbidden sets, as the number of subsets of $[64Kr]$ of size at most $2r$ is at most $\binom{64Kr+2r}{2r}$. Its logarithm bound follows from $\log_2(6Kr+1)\le3+\log_2 K+\log_2 r$, $\log_2(r+1)\le r$ and $\binom{64Kr+2r}{2r}\le(100K)^{2r}$.

The sampling gives both directed comparisons. Discarded blocks number at most $r/(8K)$, so even the largest length fits with quota at most $4K$ on each retained block. The ratio to the available size is at most $1/12$. For the forward test use specified draw positions. For the reverse test use specified earlier letters, since the probability of including $h$ specified permitted letters in a quota $k$ out of $n$ is $(k)_h/(n)_h\le(k/n)^h$ in falling factorials. Block choices are independent. Disjoint earlier intervals have total scale at most $r$, giving the stated family bound. The reverse test conditions on events on proper dyadic subintervals. By independence on the two halves their joint success probability is at least $2^{-(2r-2)}$, and the remaining bad probability still gives the required factor $1/2$. At $K=256$, $0.6K-10-C_K=18.6>2$, and this difference increases thereafter. This proves simultaneous existence including equal-interval comparisons.

For a paired word its two aligned intervals and $\tau$ recover the position. The output size separates $D$, the $A$ intersection fixes the ordinary scale, and the data outside $A$ contain at most $r$ letters. Thus (7) gives uniqueness of each half. The shifts by $r\lfloor i/r\rfloor$ keep the second-bank intervals strictly increasing under (9), since the difference from the unrounded position shift is less than $r$.

## 4. Large tests, data and interpolation

The prefix in (2) is symmetric after summing all labelled profiles within equal-degree groups. The total parity retains the nonzero even direction sum in the Cartan calculation. On a fixed labelled row the satellite sizes and data degrees fix each ordinary profile, and the total parity fixes the literal profile. Thus the nonzero labelled coefficient cannot be cancelled by a second profile at the same row. The core copy permutations preserve the relevant degrees, and the signs split as in OB.

The common array argument only needs the bound $B_*$ on old data outside $A$. Repeated or mixed core positions would force two omissions at more than $L$ array letters. A larger copy level would force at least $6R$ letters into a reserved set of size at most $2L$. First-bank starts are strictly increasing and cost at most $\log_2\binom{q+L}{L}$ bits. Once scales, tuples, tree and starts are specified, the second-bank shifts are fixed. The order of groups among test positions is read from the size data after Section 1, so there is no extra factorial for the order. The tree bound follows from $4^{v-1}\binom Wv\binom Mv$ and $W\le M$.

After equality of the reserved sets, (7) identifies all participating halves. No half can repeat because each true old contribution outside $A$ has size at most the corresponding scale, and a half has more than twice that size. Pair counts and strict rearrangement fix the pairs. The resulting transfer graph has equal in-degree and out-degree at each position. For a letter in a prescribed head $k$ the effective rank $u_k+\delta_x$ differs from $u_k$ by at most the scale. The ranks for distinct heads are strictly separated by (9), so the cost is strictly improved by undoing any nontrivial transfer. Equal-$b$ subsequences are weakly ordered using the final tie resolution of OB.

At fixed whole-set multiset each distinct set occurs at one ordinary scale and at most one further literal scale. The sum of all list sizes is at most $2q$. The interpolation substitution is consistent between groups and gives a linear dimension of $a+2$ since the ordinary choice $S=A$ gives enough distinct evaluations. All trials in a bank are disjoint, including failed trials at the same position. Within a list the bucket differences telescope. The size, digit and shift make the multiplier strictly increasing when earlier data are held fixed. The determinant and depth arguments then follow OB §§6–7 without changing the algebraic degree bounds.

## 5. Restricted exactness and the total cutoff

The defect of an actual site factor is nonnegative. For abstract generators the determinant contributes zero when shifted by its level in sites, and the remaining marker factor has nonnegative defect too. Thus the exactness and Hilbert-series proof of DB §8 can be performed separately by site count and letter weight in this region. Freeness over the enlarged list gives freeness on adapted subsets without requiring the data grading to be preserved by the change of basis.

For a total cochain weight with defect $\mathfrak d$, the actual coefficient at degree $p'$ has defect $\le\mathfrak d+p'$. Under (13) all arrows through degree $p+2$ have coefficient weights in range. Passing to a shifted kernel at the quotient step decreases the last-letter count by at least one and does not increase total defect, so the required estimate persists for the degree-$p+1$ application. An odd generator uses the new quotient in this induction, but its site shift is positive as required by the site-count induction. The final quotient and the full generator ideals are equivariant. An equivariant section extends the derivative on the relevant weights to an equivariant linear operator on the ambient quotient. Thus highest projections commute with each required equation, without assuming global derivative stability of the projected ideal or equivariance of an individual ordered initial list.

After stripping the tree determinants the weight is $\sigma_w$ at $a+1-w$ sites. Subtracting $w-1$ full columns removes the first $w-1$ zero parts on the original padded tail side. If $k=a+1-w-j$, the LR term at position $k-1+i$ in the ordinary transpose is exactly $q-\lambda_{j+2-i}$. The positive-surplus estimate (11) and the lifting argument still apply before ruling out large $j$, since every vertex separately contributes at most its count times $H$ in marker degree. Under (i) averaging the nonincreasing prefix excludes $j>J$. Under (iii) the first-$s$ deficit is unchanged by removal of determinants and sites together. Under (ii) each group has its own required sign, so the unused-index inequality is $j-v\le S<J$, giving $j\le J+W-1$. This suffices even when the product initially has more than $M$ formal markers. No discarded tree is needed to take a derivative.

## 6. Explicit constants and reproducibility

With $z=Z_0\ge2$, $t=\lceil\log_2(2z)\rceil\ge2$, $x=q/L\ge2^{18}z^2 t$ and $K=128z$ one has
$$
 \frac{q}{256K}\ge8ztL\ge32L,
 \qquad 3q/(2^{16}K)=\tfrac{3}{256}\,q/(256K).
$$
This gives $26L+3q/(2^{16}K)<N_0$ even accounting for the floor. Also $R\ge q/(16z)-1$, so $R>(9K+2W)L$, $z(12R+2)+R+2L<q$, and $(R-4L)/z\ge q/(20z^2)\ge400L$. For the row union bound at $x_0=2^{18}z^2 t$ use $\log_2 z\le t$ and $\log_2 t\le t$. After division by $L$ the left side is bounded by $2\log(2)(1090+75t)$ and the right side is at least $0.9\cdot 2^{18}t/20$, which dominates it and has greater derivative in $x$ thereafter.

For fixed missing-row count the width cost is linear in $J+H+S$. In particular at $\lambda_3\le a$, condition (i) allows $J=s$ and $S=s-1$, giving the stated linear dependence on $s$. The optional first-row alternative uses only $H+S\le L$, which suffices in DB §10.

## 7. The shorter list

Section 10 needs the actual total marker count even when it is smaller than $W$. Every tree has at most $M_0$ vertices, each with positive count. Summing by vertex count bounds the list by $(4W+1)^{M_0}$. This removes the use of $W\le M$ in the earlier row count. The group indices continue to use the full $W$. At $x_0=4096 Z_0^2\ell$ the revised logarithmic bound requires $2\log(2)(166+21\ell)<184.32\ell$, which holds already at $\ell=2$. The original grid, omission and interpolation estimates hold with $M_0$ in place of the older product bound. All single-marker levels are retained. The length restriction on the active coefficient is available before reattaching the trees, so the proof of Section 9.1 applies here as well.

The revised [checks](README.md) reproduce the determinant arithmetic and include the singleton and smaller-list cases. They do not verify the entire underlying cohomological argument.
