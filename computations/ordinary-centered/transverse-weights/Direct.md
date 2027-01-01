# Low variation and the actual scalar capacities

Research draft. Work over $\mathbb C$. Let
$\lambda=(A,B,\nu)\vdash ab$ with $b=a+g>a$ and $\ell(\nu)\le a-2$.
Pad $\nu$ to length $a-2$ and put
$$
 q=\nu_1,\quad E=a-1-q,\quad e=a-q,\quad K=B-a-1,\quad k=K/a,\quad
 M=\frac1a\min_r\sum_{i\le a-2}|\nu_i-r| .
$$
Use the earlier [chain lemma](../carrying-exponents/Stages.md) (Stages)
and [binary covariant lemma](../carrying-exponents/Center.md) (Center). This is a proposed proof
awaiting independent verification.

**Theorem.** Suppose along a sequence
$$
 \begin{gathered}
    a\to\infty,\quad \operatorname{median}(\nu)\sim a,\qquad k=o(a),\qquad
    k\ge E/3,\qquad M+g=O(\log a).
 \end{gathered}                                                       \tag{1}
$$
If either $(\log a)^3=o(E)$ or $(\log a)^4=o(k)$,
then eventually $[s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a]$.
There is no requirement $q\le a$ or upper bound on $k/E$ for $E>0$.
We impose no condition on $A-B$
beyond dominance. In applications along failures, $k=o(a)$ and the median hypothesis follow
from the earlier [polynomial-gap corollary](../corner-response/Proof.md#1-statements). For $k<E/3$
the [ordinary estimate](../carrying-exponents/Proof.md) already applies under
either growth hypothesis.

Use an integer $T$ such that
$$
   (\log a)^3=o(T),\quad T\le k/10000,\qquad
   e\ge1000T\quad\text{or}\quad (1+M)T=o(k).
$$
For the first growth hypothesis use $T=\lfloor E/10^5\rfloor$.
For the second one can take $T=\lceil\sqrt k\log a\rceil$ eventually.
Throughout the proof $q\ge(1-o(1))a$, $k\to\infty$ and $g=o(T)$.
The variation and median bounds give $q=O(a\log a)=o(K)$.

## 1. Binary columns and complementary weights

We use [Binary, Section 1](Binary.md#1-binary-columns-and-complementary-weights)
with $m_0=a-2$, $U=\mathbb C^2$, $W=\mathbb C^b$, and
$$
   \omega=(q-\nu_{m_0},\ldots,q-\nu_1),\qquad
   \beta=(q^g,\omega),\qquad d=|\beta|=(b-2)q-|\nu|.
$$
Besides the two anchors $z_1,z_2$ distinguish $g$ active labels
$y_1,\ldots,y_g$, and put $y=y_1$. The remaining $m_0$ labels are
called ordinary. The number of marks including the anchors is $h=g+2$.

Write $X_i$ for the binary columns and $V_X=\ker X$.
With the sign twist under permutations, our map for the transverse
variables is
$$
       \operatorname{sgn}^q S_\beta W^* \longrightarrow S_\nu V_X,
       \qquad f\longmapsto \Phi_X^{\otimes q}\otimes f|_{V_X}.
                                                                    \tag{2}
$$
As explained in Binary, each weight $w$ uses site degrees $q-w_i$.
Thus we must fill precisely $e+w_i$ per site by binary covariants of
order $\Delta=A-B$, with $be+d=\Delta+2(B-q)$. For generic $X$ the
nonanchor covectors restrict to a basis of $V_X^*$.

## 2. A middle space with marked labels

First take the weights of $S_\beta$ on the $b-2$ nonanchor basis
directions. A weight $w$ means the number $w_i$ of occurrences of
each direction, so these are nonnegative and at most $q$. Denote
$D_i=e+w_i$, and put $w_{z_1}=w_{z_2}=0$. Restrict for now to
$$
    D_y\ge0.2a,\qquad w_{y_j}=q\quad(2\le j\le g),\qquad
             D_i\ge1000T\quad(i\ \text{ordinary}).                   \tag{3}
$$

For each such weight take its space with sign twist, tensored by all
scalar monomials on the ordinary labels with individual caps
$$
                   m(w_i)=\lfloor0.88\min(D_i,2k)\rfloor .
$$
Let $J$ denote the dimension on summing these spaces over weights
and taking invariants under permutations of the ordinary labels.
There is no scalar centering or total degree condition in $J$.

For any weight $v$ of $S_\omega$ on the $m_0$ basis vectors, uniformly,
$$
      \#\{i:e+v_i<1.9k\}=O(a(1+M)/k)=o(a).                         \tag{4}
$$
In fact $\sum_i(e+\omega_i)=m_0a-|\nu|\ge2K+2-ag$
by $2B+|\nu|\le ab$. Thus its mean is at least $(2-o(1))k$.
The mean absolute deviation about the mean is $O(M)$ by the triangle
inequality. The weight is majorized by the shape, so passing to a
weight cannot increase this absolute deviation about the mean.
This proves (4). For a weight as in (3) we also have
$$
          \#\{i\ \text{ordinary}:D_i<1.9k\}=o(a).                 \tag{5}
$$
Indeed in rank $b-2$ the shape of the effective degrees is
$(a^g,e+\omega)$. Appending the $g$ entries changes the mean and
mean absolute deviation by $O(g)$, since
$\omega_i+e=a-\nu_{m_0+1-i}$ and the mean is $O(a)$ in absolute
value. Use majorization again.

## 3. The actual source cap

On the source highest polynomials of site degree $b$ at $a$ sites,
set the transverse rows at two sites to zero. This is injective,
since at a generic binary matrix these entries can be killed by
adding combinations of the two binary rows. The remaining $m_0$
sites are called ordinary. In this uncentered model the transverse
space on them is the Schur space of type $\nu$ on the permutation
module, equivalent to the sign twist of $S_\omega$ on its dual.

Record the powers of the second binary coordinate at the two
special sites in $(b+1)^2$ choices. For a raw transverse complementary
weight $v$ on the ordinary labels, the transverse degree there is
exactly $q-v_i$, so the remaining powers $b_i$ of the second binary
coordinate satisfy
$$
           \sum_i b_i\le B=(1+o(1))K,\qquad
                         0\le b_i\le e+v_i+g .                        \tag{6}
$$
The powers of the first coordinate are determined. It suffices to
bound the invariant dimension on the ordinary labels subject to (6).

Call label $i$ deficient when $e+v_i<1000T$. There are
$O(a(1+M)/k)$ such labels by (4), and $T$ times their number is
$o(a)$ since either there are none or $(1+M)T=o(k)$. For a deficient
label take $r_i=T$. Otherwise take $r_i=\lfloor0.8\min(e+v_i,2k)\rfloor$.
Write
$$
         b_i=x_i+c_i r_i,\qquad 0\le x_i<r_i .
$$
The tag of the label consists of its deficiency flag, residue $x_i$
and color $c_i$. Together with $v_i$ these recover $b_i$ uniquely.
For deficient labels $c_i\le1001$ by (6), and
$$
                              W_0=\sum_i c_i\le0.68a                 \tag{7}
$$
eventually. Indeed on the sites with $e+v_i\ge1.9k$ the divisor
is at least $1.52k-1$, so these cost at most $(1+o(1))a/1.52$.
At the remaining nondeficient labels the quotient is at most one by
$g=o(T)$ and (6). Both the remaining and the deficient labels are
$o(a)$ in number.

Split the invariant space by the histogram of the tags. Within one
histogram choose one assignment to the ordinary labels. Its contribution
embeds into the invariants of $\operatorname{sgn}^q S_\omega (\mathbb C^{m_0})^*$
under the subgroup preserving the tags. More precisely keep only the
weight spaces for which (6) and the tag inequalities hold with the
reconstructed $b_i$. This is an injection since all these weights
are distinct summands and an invariant on the orbit is determined
at one assignment. All restrictions on degrees are preserved by
the diagonal torus.

## 4. Assigning scalar positions

Take $R=\lceil2k\rceil$. At least $0.3a$
nondeficient labels have color zero. Peel $\lfloor T/4\rfloor$ of them into
individual singleton classes, leaving each original class nonempty,
using the largest classes first and breaking ties by tag. There are
at most $R=o(a)$ original nondeficient color-zero classes, hence at most
$O(1+TR/a)=o(T)$ donors are needed by averaging the removable counts.
Treat the peeled labels as new tags of color zero, indexed by
$0,\ldots,\lfloor T/4\rfloor-1$ in a fixed order. Their old tags
can be restored by recording the donor indices and counts, assigning
the peeled labels in order of donor index. This refinement can only
increase the source dimension upper bound.

For old tags use the integer codes $i=2(x+Rc)+\mathbf1_{\rm deficient}$. They are distinct, with
sum even counting repetitions at most $6K$ by (6) and (7). Thus
there are at most $\sqrt{12K}+1$ old tags. The additional peeled tags
have a separate index set. Give each old tag its permutation space
on the corresponding labels, with weight equal to the color times
the multiplicity. All peeled tags have weight zero.

Use [Stages](../carrying-exponents/Stages.md) with $Q=\lfloor19a/20\rfloor$,
$\delta=10^{-3}$, $\epsilon=1/10$ and
$\alpha=\delta T/(1000\sqrt K)$. Here $K$ can exceed $O(aT)$, but
the proof there uses this upper bound only for $K=o(a^2)$ and
$\log K=O(\log a)$, both valid. We spell out the change of assignment.

* Exceptions $F$ of size at most $\delta T$ use distinct new scalar
  positions $T,T+1,\ldots$ in index order, with the peeled tags first.
* Nonexceptional peeled tags keep their own index as position. Give
  them independent batch times as for the low indices of Stages, with
  terminal probability $1/10$.
* For old nondeficient tags, partition the $x$ indices into blocks of length $T$,
  including absent indices, padding at the end. Let $P=\lceil1.01T\rceil$.
  Block $j\ge0$, for $jT\le x<(j+1)T$, gets the positions
  $[4T+jP,4T+(j+1)P)$. Within it reserve
  $\lceil T(f_s-f_{s-1})\rceil$ positions for stage $s=1,\ldots,J_0$
  where $J_0$ is the last geometric stage of Stages, $f_{J_0}=0.9$.
  The remaining positions suffice for $\lceil0.1T\rceil$ in the final
  batch because $J_0=O(\log a)=o(T)$.
* All old deficient tags use a separate block of length $T$
  for the $x$ indices, mapped to the positions $[2T,2T+P)$ with
  the same batch reservations. No nondeficient tag uses this block.
* For each block and each color $0\le c\le b$ independently apply
  the permuted grid of Stages on the $T$ indices, with a uniform
  phase. Within each batch use the reserved positions in order of
  grid rank, doing this before ignoring absent and exceptional tags.
  Thus each position has a prescribed batch and the position and
  color recover the tag uniquely.

These choices have exactly the properties used in the proof of
Stages. Here $L=\max(1,\#\{i:\nu_i\le Q\})=O(\log a)$ by (1) and the median hypothesis.
There is no middle interval to thin. All ordinary batch
indicators have mean $f_s$ with the same nonpositive within-grid
covariance estimates. All positive weights are on the grids, whose
law is invariant under common rotation. The independent terminal
sample has expectation at least $0.1(\lfloor T/4\rfloor-\delta T)$.
There are $O(K)$ possible tags, so the empirical list proof still
has polynomial size. The expected initial exception count under
the same probabilities is at most
$\delta T/50+10^6(J_0+1)L^2$ since there are at most $5\sqrt K$
occupied tags. The Casimir cost uses
$\alpha Q/T\asymp a/\sqrt K\to\infty$ and
$L^2(1+\log a)=o(T)$. Thus the joint good projections of Stages are
injective with at least $T/100$ terminal classes and cost bounds
$$
   D_s\le1.1 f_s W_0\quad(1\le s\le J_0),\qquad D_{J_0+1}\le W_0 ,
$$
where $D_s$ sums all nonexceptional color degrees through stage $s$.
These projections preserve the weight restrictions in Section 3
since they commute with the full coordinate torus.

For any nondeficient site of raw old weight $v_i$, its new scalar position $p_i$
satisfies $p_i\le m(v_i)$ eventually. For old nonexceptional tags
the stated intervals give
$$
                p_i\le 1.02 x_i+6T
                   \le0.816\min(e+v_i,2k)+6T .
$$
Indeed $P\le1.02T$ eventually. The remaining labels use positions
below $2T$. In both cases the slack suffices by $e+v_i\ge1000T$ and $k\ge10000T$.
The deficient tags all have positions below $4T$ and are determined
as a set by the output position histogram and the record below.

## 5. Putting the colors in the top row

For each assignment, ignore the colors and use the new scalar positions
as exponents on the ordinary labels, fixing all marked labels at zero. The output
histogram is under the ordinary permutation group. In addition record
the donor indices and counts, the identities of the exceptional tags,
and the choice from the polynomial list. The logarithm of the number
of records at each fixed output is at most
$$
        (2\delta+o(1))T\log(a/T)+O(T+\log a).                         \tag{8}
$$
Indeed the $o(T)$ sorted donor indices are in $[0,R)$ with $R\le a$
eventually. Their subset costs $o(T)\log(a/T)+O(T)$ in logarithm
and their weak compositions cost $O(T)$. Exceptional peeled tags
cost at most $O(T)$ as a subset. For at most $\delta T$ exceptional
old tags use the sorted codes of sum at most $6K$. A sorted list
of $r$ distinct nonnegative integers of that sum or less has at most
$\binom{6K+r}r/r!$ possibilities by adding one and counting positive
compositions. Its logarithm is at most
$r\log(1+6K/r^2)+O(r)\le2r\log(a/T)+O(T)$ since $K\le a^2$
eventually. This proves (8).

Fix an output and record. The spaces $Y,X_s,Z$ for the exceptional
tags, successive batches and terminal tags are now fixed as sums of
permutation modules on positions, since each position has a unique
role. Write $b_0=J_0+1$. As in [Orbits, Section 4](../carrying-exponents/Orbits.md#4-the-first-row-carries-the-colors), start
with a source branch $S_\theta Y\otimes S_{\mu_0}(U_{m_0}/Y)$ inside
$S_\omega U_{m_0}$. Restrict it along the successive batches with chain
$\mu_0\supseteq\mu_1\supseteq\cdots\supseteq\mu_{b_0}$, obtaining
$$
  S_\theta Y\otimes
  \bigotimes_{s=1}^{b_0} S_{\mu_{s-1}/\mu_s} X_s
       \otimes S_{\mu_{b_0}}Z .
$$
Here $U_{m_0}$ denotes the permutation space on ordinary directions,
with the torus counting occurrences. Use the common sign twist. The good chains satisfy
$q-(\mu_s)_1\ge0.9\gamma_s Q$ for $0\le s\le J_0$.

Start the target in $S_{(q,\omega)}(U_{m_0}\oplus\mathbb C e_y^*)$
with the same $S_\theta Y$ and remaining shape $(q,\mu_0)$. The
multiplicity is unchanged by equality of skew shapes. At successive
steps take remaining shapes $(q-D_s,\mu_s)$. Indeed for $s\le J_0$,
$D_s\le 1.21\gamma_{s-1}(0.68a)\le0.9\gamma_{s-1}Q$ eventually.
At the final step $0.81Q-0.68a\ge Q/20$ eventually. Thus the
batch skew shapes split as the old shapes together with detached
top strips of sizes $D_s-D_{s-1}$, taking $D_0=0$. On $Z$ plus
the remaining fixed direction $e_y^*$, branching and Pieri allow
the direct sum of
$$
        S_{\mu_{b_0}}Z\otimes\operatorname{Sym}^j Z,
                           \qquad 0\le j\le\lfloor Q/20\rfloor .
$$
At every batch take in the extra symmetric power the monomial orbit
whose individual exponents are the colors. Its stabilizer inside
the position groups is precisely the old tag refinement. Frobenius
reciprocity therefore recovers the old invariant spaces simultaneously.
All maps on the displayed Schur decompositions respect the diagonal
torus on the ordinary labels. Thus a contributing raw weight $v$
becomes a weight $w$ with $w_i\ge v_i$ at each ordinary label.
Explicitly the monomial orbit adds the individual colors, translating
both the old weight and the color list together under the position
groups. On $Z$ a terminal monomial adds its nonnegative degrees.

Distinct old chains and total color sequences use distinct target
chains. For a fixed chain and sequence the color orbits distinguish
all possible old tag histograms, including the recorded peeled tags.
For one tag histogram, fixing the old weight recovers all original
scalar exponents, as in Section 3. On the terminal labels, each a
singleton, at least $T/100$ independent invariant linear forms give
the additional factor
$$
   \binom{\lfloor Q/20\rfloor+\lceil T/100\rceil}{\lceil T/100\rceil}
        \ge\exp((T/100)\log(a/T)-O(T)).
$$
All these branches have $w_y=q-D_{b_0}-j$, hence
$e+w_y\ge a-0.68a-Q/20\ge0.27a$. Adjoining the directions
$y_2,\ldots,y_g$ at weight $q$ each places the whole space in
$S_\beta$ on the nonanchors, by successive one-variable branching.

To enforce (3), let $I$ be the set of deficient labels, known
at fixed output and record and invariant under the position groups.
At each such label the current effective degree $e+w_i$ lies between
$-g$ and $1000T+1001$, since this label was never peeled and its weight
increased by at most its color. Apply the single common operator
$$
                       \prod_{i\in I} E_{i,y}^{2000T}
$$
on this whole target subspace, where $E_{i,y}$ replaces a basis
direction $e_y^*$ by $e_i^*$ infinitesimally. The factors commute and
their product respects the position groups. At every step the donor
weight exceeds the receiving weight by at least $0.2a$ eventually,
since $2000T|I|=o(a)$. Each power is injective by the two-direction
$\mathfrak{sl}_2$ strings, and different initial weights at fixed
record remain distinct after this common shift.

Now $e+w_y\ge0.2a$ and all deficient labels have effective degree
at least $1000T$, enough to allow their positions below $4T$ in
the cap $m(w_i)$. The nondeficient labels already meet (3) and
their caps by monotonicity. Thus all the dimensions paid at this
output and record count simultaneously in $J$. The terminal gain
beats (8), leaving a fixed positive multiple of $T\log(a/T)$
in logarithm. Summing over records, using joint injectivity on
the source and absorbing the original $(b+1)^2$ choices, proves
for some fixed $c>0$
$$
                  J\ge \exp(cT\log(a/T))[s_\lambda]h_a[h_b],           \tag{9}
$$
for all sufficiently large parameters.

## 6. Giving both anchors a binary degree

Put $H_0=2T$, reserve $H_0$ binary degrees at each of all $b$ sites
for recovering the $h=g+2$ marks and the auxiliary binary indices
below, and put
$$
    t=\lfloor T/100\rfloor,\qquad m=\lceil(H_0-e)_+/t\rceil,\qquad
    R=mt,\qquad d_0=(m_0-m)t .
$$
As $q=O(a\log a)$ and $T\gg\log a$, we have $m=o(a)$.
This allows two disjoint subsets of $m$ ordinary labels.
If $m>0$ then on all the inputs in (3)
$$
                 w_i\ge1000T-e\ge R+t
                 \quad(i\ \text{ordinary}).                         \tag{10}
$$

Let $D=(D_1,D_2)$ run over all such ordered pairs of disjoint
subsets. Use the following divided powers of the substitution operators of
Section 5 and binary multipliers
$$
  E_D=\prod_{\ell=1}^2\prod_{i\in D_\ell}
                   \frac{E_{z_\ell,i}^{t}}{t!},
  \qquad
  P_D(X;Y_1,Y_2)=\prod_{\ell=1}^2
          \prod_{i\ \text{ordinary},\ i\notin D_\ell}[X_i,Y_\ell]^t .
$$
Let $\rho_X$ denote (2) and set
$$
          \mathcal T_X(f)=\sum_D P_D(X;Y_1,Y_2)\rho_X(E_D f).
$$
The operators in each product commute. This construction is
equivariant under ordinary permutations and invariant under simultaneous
binary $\mathrm{SL}_2$ on $X,Y_1,Y_2$. Its degree in each auxiliary
binary variable $Y_\ell$ is $d_0$. At ordinary site $i$ the total
degree for input weight $w$ is $q-w_i+2t$, independent of $D$, since
membership in $D_\ell$ gives the degree $t$ through the transfer and
nonmembership gives it through the filter. Thus the binary capacities
still to be furnished at the sites are
$$
  \widehat D_i=
  \begin{cases}
      e+w_i-2t & i\ \text{ordinary},\\
      e+R & i=z_1,z_2,\\
      e+w_i & i=y_1,\ldots,y_g .
  \end{cases}
  \qquad
  \sum_i\widehat D_i=\Delta+2(B-q)-2d_0 .
$$
In particular all capacities are at least $H_0$.

**Generic injectivity.** Over the rational function field of $X$,
the map $\mathcal T_X$ on the whole direct sum of weight spaces in (3)
is injective. This remains true on the chart $X_i=(1,s_i)$.
To check the rank, fix one pair $D$. Give the anchors distinct chart
points, set $X_i=Y_\ell=X_{z_\ell}$ for $i\in D_\ell$ and both $\ell$,
and give the other ordinary columns points distinct from the anchors.
Here $Y_\ell=X_{z_\ell}$ also when $m=0$. All filters except $P_D$
vanish, because every other proposed pair omits a member of one
of the two chosen subsets. The surviving filter is nonzero.

Restriction to $V_X$ sends the anchor directions $e_{z_\ell}^*$
to vectors $u_\ell$ in the nonanchor basis. Each has coefficients
$-1$ on its own $D_\ell$ and zero on the other subset, by solving the
two binary row relations. The determinant identification in (2) is
invertible, hence it remains to check the simultaneous substitution
coefficient
$$
   [\prod_{\ell}\prod_{i\in D_\ell}t_i^t]\,
      f(e_i^*\mapsto e_i^*+t_i u_\ell,\ i\in D_\ell)
$$
with the other basis directions fixed. It equals the projection of
$E_D f$ by divided powers. Since there are no coefficients on the
opposite subset, the two groups of substitutions can be performed
successively. The first leaves every weight of the second unchanged.

For one group write $u=\sum u_i e_i^*$ and
$A_i=\sum_j u_j E_{j,i}$. List its donors, each repeated $t$ times,
in any order $i_1,\ldots,i_R$. The coefficient is the product
applying, in succession for $n=1,\ldots,R$, the operators
$$
                   A_{i_n}-(n-1)u_{i_n}\operatorname{Id},
$$
divided by $(t!)^m$. Indeed in tensor slots, $A_i$ replaces a
direction $e_i^*$ by $u$. Each of the $n-1$ already replaced slots
contributes exactly $u_i$ times itself, canceled by the correction.
Ordering the fresh slots accounts for the factorials. This tensor
calculation passes to each Schur functor.

Before step $n$, the weight in direction $i=i_n$ is at least $R$
by (10), since that direction loses at most $t$ occurrences in
all. On the component of weight $w'$ in this direction, the operator
has diagonal $u_i(w'-n+1)\ne0$ and all other summands lower the
weight. Taking the largest weight in any nonzero input proves
injectivity at each step. This proves full rank at the specialization
and hence generically. Only the matrix has been specialized, so this
also proves injectivity for inputs whose coefficients depend on $X$.

## 7. Binary degree at the effective cap

For one orbit of allowed raw weights $w$ under the ordinary
permutation group, take a representative with stabilizer $H$,
a product of symmetric groups. Its contribution to $J$ pairs the
weight space (with sign twist) with all scalar monomials of individual
caps $m_i=m(w_i)$ on the ordinary sites under $H$. Put $m_i=0$
at the marks. Homogenize the monomials to the binary product
$\bigotimes_i \operatorname{Sym}^{m_i} U$.
Let $G$ be the set of ordinary labels with $D_i\ge1.9k$ and
$n=|G|\sim a$ by (5). Reserve $T_1=\lfloor k/40\rfloor$ further
degrees at each site of $G$. Write
$$
  b_i^*=\widehat D_i-m_i-H_0-T_1\mathbf1_{i\in G},
  \qquad u=2(B-q)-2d_0-\sum_i m_i-bH_0-nT_1 .
$$
The $b_i^*$ are nonnegative, since $m_i\le0.88D_i$,
$H_0+2t\le0.003D_i$ on ordinary sites and $T_1\le D_i/76$ on $G$.
Also $\max b_i^*\le a$, $\sum_i b_i^*=\Delta+u$ and
$u\ge0.18K$ eventually by $m_i\le1.76 k$, $T\le k/10000$,
$b\sim a$, $d_0\le aT/100$ and $q=o(K)$. At either anchor $e+R$ is $e$ if $R=0$ and is less
than $H_0+t$ otherwise, so it is also at most $a$.

In the binary decomposition of the scalar product the strings
$\operatorname{Sym}^s U$ with $s\le nT_1/20$ account for at least
half the dimension of each $H$-type multiplicity space eventually.
Indeed the principal specialization variance of Center §2 applies
to each stabilizer factor separately. If it permutes $h$ labels of
cap $m'$ its variance is at most $m'h(h+2m')/12$. These variances
add on the tensor product, giving $O(k a^2 +k^2a)$ uniformly.
A string of order $s$ contributes variance $s(s+2)/12$, with the
same midpoint for all strings. Thus the fraction beyond $nT_1/20$
is $O(1/k)=o(1)$. This estimate carries over to pairing with the
raw transverse weight space.

Take $3b\le l\le3b+3$ with $l\equiv u\bmod4$ and put $j=(u-l)/4$.
For the binary vectors $X_i$, with first coordinates $X_{1i}$, and
a binary test variable $Y'$ define
$$
    P_w(X;Y')=\sum_{\Gamma,c,f}
        \prod_{\{i,i'\}\in\Gamma}[X_i,X_{i'}]^2
                              \prod_i[X_i,Y']^{c_i}X_{1i}^{f_i},
$$
where $\Gamma$ has $j$ undirected edges with repetition allowed
and no loops, $\sum c_i=l$, $\sum f_i=\Delta$, and
$2\deg_\Gamma(i)+c_i+f_i=b_i^*$ with nonnegative integers.
Such terms exist. The vertex capacities $\lfloor b_i^*/2\rfloor$
have sum at least $(u-b)/2\ge2j$ and sum outside any one vertex
at least $(u-2b)/2\ge j$. Truncating each capacity at $j$ therefore
leaves sum at least $2j$. Pick $2j$ units, list them consecutively
by vertex, and pair the halves in order to avoid loops. The remaining
capacities sum to precisely $l+\Delta$ and may be split as required.
This polynomial respects $H$, uses the exact residual degrees and
is nonzero at $X_i=(1,s_i)$ for distinct real $s_i$ and $Y'=(0,1)$
by positivity.

For one of the small string orders $s\le nT_1/20$, view a multiplicity
vector paired with the transverse weight space as a binary covariant
$F(X;Y')$ of order $s$, of multidegree $(m_i)$ in the sites. It has
values in the initial weight space of $w$ and respects $H$. Multiply by
$P_w$. The result has degree $s+l\le nT_1/10$ in $Y'$ eventually and
$s+l\equiv nT_1\bmod2$, since $H_0$ is even and $s\equiv\sum m_i\bmod2$.
Contract all these binary indices against each of the $s+l+1$ symmetric
covariants of this order and degree $T_1$ in each of the $n$ sites of
$G$, available by Center §1 since $T_1\to\infty$, $T_1=o(n)$.
The contractions are jointly injective even on the chart. Indeed the
tests still span generically there by separate homogeneity. Multiplication
by $P_w$ is injective on the chart, and the values of $F$ there
determine it by separate homogeneity.

The results are $H$-invariant and have individual binary degrees
$\widehat D_i-H_0$. Each is binary highest of order $\Delta$.
In each summand all factors except the $\Delta$ copies of the first
coordinates couple to a binary invariant. Summing translates under
ordinary permutations loses no dimension because the initial weight
spaces are independent. The same applies to distinct weight orbits.
Now perform $\mathcal T_X$. The generic injectivity of Section 6
ensures all these dimensions are retained. The outputs have degree
$a-H_0$ at each site and are invariant under ordinary permutations.
The auxiliary variables $Y_1,Y_2$ are still present, each of degree
$d_0$. With these included in the binary action the outputs remain
binary highest of order $\Delta$, transverse highest of type $\nu$,
and fixed under adding binary rows to transverse rows.

Let $\mathcal B$ denote the space of such marked polynomials,
regarding the coefficients in the two auxiliary variables as values in
$$
       C=\operatorname{Sym}^{d_0}U^*\otimes\operatorname{Sym}^{d_0}U^* .
$$
Since each order costs polynomially many tests and there are at most
$O(K+1)$ orders each of length $O(K+1)$, we obtain
$$
                         J\le a^{O(1)}\dim\mathcal B.               \tag{11}
$$

## 8. Recovering all marks

For every label define its binary tag
$$
        L_i(X)=X_i\otimes\prod_{j\ne i}X_j
                   \in D=U\otimes\operatorname{Sym}^{b-1}U .
$$
This is separately linear in every site. At generic chart points
the $b$ tags are independent. In the second factor evaluation
against $X_j^{b-1}$ via determinants kills every tag except the one
for $j$, and that remaining value is nonzero. Thus the ordered tensor
products of $h$ tags are independent too.

There are $(2b)^h(d_0+1)^2$ symmetric binary covariants $G_\alpha(X)$ of
degree $T_0=H_0-h$ at each site with values in $(D^*)^{\otimes h}\otimes C^*$
spanning that space at a generic tuple. Indeed decompose the desired
representation into irreducibles for $\mathrm{SL}(U)$. Each has order
at most $bh+2d_0\le bT_0/10$ eventually and parity
$bh+2d_0\equiv bT_0\bmod2$. Here $h=o(T)$ and $d_0\le bT/100$.
Center §1 applies to each copy, since $T_0\to\infty$ and $T_0=o(b)$.
The finitely many open conditions at each rank hold simultaneously
and persist on the chart.

Let $I=(z_1,z_2,y_1,\ldots,y_g)$ be the ordered list of marks. For
$F\in\mathcal B$ form the contraction
$$
      \left\langle G_\alpha(X),
           \left(\bigotimes_{i\in I}L_i(X)\right)\otimes F(X,Z)
      \right\rangle
$$
and average over all site permutations. The tag and test factors
add exactly $H_0$ degrees per binary site. The contraction is
$\mathrm{SL}(U)$-equivariant, so the result is binary highest
of order $\Delta$. It is also transverse highest of type $\nu$,
and fixed under the row additions, since the tags and tests depend
on $X$ alone. Together with total degree $ab$ this gives highest
weight $\lambda$ in the target.

If every average vanishes, generic spanning gives
$$
         \sum_{I'}\left(\bigotimes_{i\in I'} L_i(X)\right)
                                      \otimes F_{I'}(X,Z)=0 ,
$$
where $I'$ ranges over ordered choices of $h$ distinct labels and
$F_{I'}$ is the translate by any permutation carrying $I$ to $I'$.
This is well defined by the ordinary-label symmetry. Independence of
the tags forces $F=0$, so
$$
           \dim\mathcal B\le(2b)^h(d_0+1)^2 [s_\lambda]h_b[h_a].
$$
Since $h=O(\log a)$ and $(\log a)^3=o(T)$, this loss and the loss
in (11) are absorbed by (9). This proves the theorem. $\square$
