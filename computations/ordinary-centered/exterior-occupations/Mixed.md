# Odd common length above the larger site degree

Research draft, 1 January 2027. We extend [the exterior projection estimate](Density.md). Work over $\mathbb C$.

## 1. Statement

Let $b=a+g>a,\ c=a+r>b,\ d=r-g$, and suppose $c$ is odd.
Write a partition of $ab$ of length at most $a$, padded with
zeros, as
$$
 \lambda=(c+\alpha_1,\ldots,c+\alpha_p,c^{a-p-h},
                         c-\omega_h,\ldots,c-\omega_1),
 \qquad \beta=(c^g,\omega),\qquad n=p+g+h.
$$
Here $\alpha,\omega$ have positive parts, allowing $\alpha$ empty.
Assume $n=a^{o(1)}$. Thus $|\omega|=ad+|\alpha|$ and
$|\beta|=br+|\alpha|$. Since $\omega_i\le c$, $r\le2n$
eventually. Also $L=|\alpha|\le a^{1+o(1)}$.

**Theorem.** For some absolute constant $c_0>0$, eventually
$$
                T=[s_\lambda]h_b[h_a]\ \ge\
                 e^{c_0 a/n^3}[s_\lambda]h_a[h_b]=e^{c_0 a/n^3} S. \tag{1}
$$

Use the mixed determinant description in [the earlier common length comparison](../sparse-changes/Proof.md#2-removing-the-incidence-equations).
Name the $p$ letters of the positive change $U$, and the letters
of the negative change $V$. In the target $V$ consists of $g$
new letters $Y$ followed by $h$ old letters $X$. Use $1$
as the index of $Y_1$ in $V$. A source pattern is $(u,x)$
with $|x|=d+|u|$. A target pattern is $(u,y,x)$ with
$|y|+|x|=r+|u|$.

* $S$ is at most the number of size-$a$ subsets of distinct
  source patterns with sums $\alpha,\omega$.
* $T$ counts highest vectors of types $\alpha,\beta$ in the
  joint harmonics of exterior degree $b$ on
$$
 W=\bigoplus_{k\ge0}\operatorname{Sym}^k U
                       \otimes\operatorname{Sym}^{r+k} V .
$$
  Use the derivations induced by the one-site contractions
  $\partial_{U_i}\partial_{V_j}$. Their joint kernel
  has the same character as the incidence quotient by [the harmonic realization](../harmonic-products/Algebra.md#1-harmonic-realization). The determinant twist gives sign since $c$ is odd.
  All representations may be cut off in finite $k$ as needed.

Assume $S>0$. Then $n\to\infty$, since otherwise $d=O(1)$,
$L=O(a)$, and at least half a source subset lies in bounded
degree among boundedly many patterns.

The proof divides at $L=a^{.2}$. In the small case all $U$
letters occur in harmonic blocks of tagged sites, while regular
sites use $k=0$. In the other case a few auxiliary sites remove
the incidence conditions. A common integral estimate applies.

## 2. The density estimate on two groups

Here $U$ may be absent. Use
$\gamma=.0001,\ R=a^\gamma$.
Let $\mu,\nu$ be desired types on $U,V$ with
$|\nu|-|\mu|=r b_0,\ b_0=a+O(a^{o(1)})$,
$|\mu|\le a\operatorname{poly}(n)$, $\nu_1\sim a$.
Use the model above cut off at $k\le3R$. Call letters with
desired part $\lambda_i^*$ at least $a^{.1}$ active, those
with part at least $a^{.9}$ large. In each alphabet use the
active prefix and the remaining small suffix.

Let $v$ be a unit vector on $t\le a^{.2+o(1)}$ exterior
tag sites. Their one-site space $\mathcal Z$ is spanned by
patterns using only large and small letters and $Y_1$-degree
at least seven. The wedge $v$ has fixed large-letter weight
$D$ and is highest of the desired small types for the two
small groups. Thus $|D|\le a^{.2+\gamma+o(1)}$.
Use as $\mathcal M$ the patterns on active letters with
$k\le 2R$ and $Y_1$-degree at most two, and write
$\mathcal X$ for their span. Take Bernoulli occupations
$p_P$ on these patterns with
$$
         \sum p_P P_i=\lambda_i^*-D_i
                        \quad\text{on all active letters},\qquad
              \sum p_P=b_0-t .                                     \tag{2}
$$
Write $w_P=p_P(1-p_P)$. Suppose there are weights $u_P\ge0$
on centers with $Y_1=1,\ k\le2R-1$, such that
$$
 \begin{split}
       & \sum u_P\sim a,\qquad \sum u_P P_i=O(\lambda_i^*),\\
       & w_P\ge u_P/\operatorname{poly}(n),\\
       & w_{P-e_1^V+e_i^V}\ \ge\
              \frac{u_P\nu_i}{a R\operatorname{poly}(n)}
                      \quad(i\ne1,\ i\text{ active in }V),\\
       & w_{P+e_1^V+e_i^U}\ \ge\
              \frac{u_P\mu_i}{a R\operatorname{poly}(n)}
                      \quad(i\text{ active in }U).                  \tag{3}
 \end{split}
$$
Require also some active $\nu_i$ with $i\ne1$ at least
$a/(3n)$.

Impose one further condition. The one-site tags use either one small letter or none. Changing just the small letter of a tag with one cannot produce a tag with none. When the entire $U$ alphabet is confined to the tags and carries its required highest type, omit this group from the integral and impose this condition only on small $V$ letters.

Under these hypotheses the dimension of the highest space of
types $\mu,\nu$ in exterior degree $b_0$ is at least
$$
                        \exp\left(\sum_P h_2(p_P)-2a^{.8}\right).   \tag{4}
$$
This applies to any stable subspace containing all $e_E\wedge v$
of positive product probability in degree $b_0$.
We give details of the modifications to Density §§4–7.

### Global decay

Use normalized monomials in each summand. For unitary matrices
$G,H$ on $U,V$, respectively, denote the action on $W$ by
$\mathcal R(G,H)$ and put $q_P=\|(\mathcal R(G,H)-I)e_P\|$.
Use the density and the integral of Density §4 on the product
group. As in Density §5, the row-wedge argument bounds the
absolute integrand by $\exp(-Q/2)$, $Q=\sum w_P q_P^2$.
We claim
$$
 \min_{\zeta^r=1}\left(
     \sum_{i\in V_{\rm act}}\nu_i\|(H-\zeta I)e_i\|^2+
     \sum_{i\in U_{\rm act}}\mu_i\|(G-\zeta^{-1}I)e_i\|^2\right)
                       \le R^4\operatorname{poly}(n)\, Q.           \tag{5}
$$
For $V$ use $d\mathcal R(E_{i1}^V)$ as in Density (11),
of norm $O(R)$. The sum of squared coefficient errors
weighted by $\nu_i$ as in Density (12) is at most
$R^3\operatorname{poly}(n)Q$ by (3), including the loss
$R$ in the neighbor bound. Thus either (5) follows immediately
when $|H_{11}|\le1/2$, or the active $H$ columns are
controlled in this weighted norm squared at that same cost
relative to $z=H_{11}/|H_{11}|$.

For $U$ use the operator between distinct summands of $W$
that creates $e_i^U e_1^V$. On normalized monomials its
coefficient is $\sqrt{(P_i^U+1)(P_1^V+1)}$. It is zero on
the last summand and has norm $O(R)$. The scaling is the
symmetric tensor multiplication rescaled by the square roots
of the two new degrees, so conjugation transforms the two
creating letters by $G,H$. The same commutator argument gives
$$
        |G_{ji} H_{11}-\mathbf1_{j=i}|
                    \le O(R)(q_P+q_{P+e_i^U+e_1^V})
$$
for every active $i$ and every $j$ of $U$.
This controls $G$ relative to $z^{-1}$ with the same bound.
The action of $(z^{-1}I,zI)$ on every center is $z^r$.
As in Density (13), weighted telescoping costs one more factor
$R$, using $\sum u_P P_i=O(\lambda_i^*)$.
Replacing $z$ by the nearest $r$-th root proves (5).

### The integral near the center

An additional allowed convention is to take the entire $U$
alphabet as small if every $U$ letter occurs only in the
tags. In that case the second sum in (5) is empty and the
$U$-group can equivalently be left out of the integral, since
the full highest type there is already prescribed.

Use the region where the left side of (5) is at most $a^{.01}$.
By (5) the complement contributes at most $\exp(-a^{.009})$
eventually. The root-of-unity factor is immaterial, since
the degree difference in every pattern is $r$. If $U$ is omitted from the integral, its degree $|\mu|$ occurs entirely in the tags. The extra phase $\zeta^{|\mu|}$ from the $V$ action on the tags then cancels the same phase in the highest coefficient since $|\nu|=r b_0+|\mu|$.
In each alphabet use $J=(U_{\rm mat}-I)|_{\rm act}$
as in Density §6, with $U_{\rm mat}$ the relevant unitary.
Then $\|J\|\le a^{-.045}$ and its individual large columns
have norms at most $a^{-.445}$, also for the adjoint.
Apply the cancellation in Density (15) to each group.
It replaces each small-to-small block by the identity by
left multiplication by its inverse and costs the product of
the two small dimensions. This remains true for an arbitrary
highest tag vector $v$, since the two small groups generate
a single irreducible copy from $v$.

The tag separation in Density (16)–(17) still applies.
On each summand both tensor degrees together are $O(R)$,
and $R a^{-.045}=o(1)$. The off-diagonal norms cost at
most $O((R a^{-.445})^5)=O(a^{-2})$ by the $Y_1$-degree
separation. To control the tag-to-tag block replace all large
columns in both alphabets by their identity columns, at
cost $O(R\sqrt n a^{-.445})$ in tensor norm. Use the tag condition from the statement of the estimate.
Then the tag compression after replacement is the identity,
since a small letter staying small is fixed. In the small-$L$
construction below, where all $U$ are treated as small,
$U$ is acted on identically after the cancellation, so only
the analogous requirement for small $V$ matters.
The resulting tag error in (17) is $o(1)$ since
$t\le a^{.2+o(1)}$.

On the active prefixes apply Density (18) to the direct sum
of the tensor products of degree at most $O(R)$.
For the differential $Y$ of the two active logarithms, the
operator norm is $O(Rs)$, $s=\max\|J\|$, and the squared
Hilbert–Schmidt bounds with the square root of the occupation
matrix are $O(RZ)$, by summing over the letters of both
alphabets as in that proof. Here
$Z=\sum_i b'_i\|Je_i\|^2\le a^{.01}$ by (2) using each
alphabet's $J$. The bound with $Y+Y^*$ gains $s^2$
as before. Thus the imaginary error after subtracting the two
highest-coefficient phases is $O(R^2sZ)+O(|D|a^{-.445})=o(1)$.
All remaining steps of the central estimate in Density §7 follow,
including the small-ball lower bound $\exp(-O(n^2\log a))$.

Finally the number of patterns here has logarithm $O(n\log a)$
by the degree bound. In the information concentration estimate
of Density §4 use cutoff $\exp(-n^2\log^2 a)$ instead of
$\exp(-n^2)$. The sum of second moments is still
$a^{1+o(1)}$, proving (4). Exterior degree $b_0$ is forced
by the total weight difference. Thus even for the stable-subspace
version, all contributing terms of the highest projection are
in that subspace.

## 3. When $L=|\alpha|\le a^{.2}$

Take $b_0=b,\ \mu=\alpha,\ \nu=\beta$ and treat all $U$
as small. A source subset has at least $a-L$ patterns with
$k=0$. Thus $d\to\infty$ as in Density §1. In fact at
least $a-L-na^{.9}=a-o(a)$ patterns use only the large old
$X$'s with $k=0$.

As in Density §2, supply the small $V$ type with distinct
degree-$(r-1)$ tags on large $V$ letters having $Y_1=7$,
each tensored with exactly one small $V$ letter. Their number
is $|\nu_{\rm small}|\le a^{.1+o(1)}$. Wedge a unit highest
vector of the desired small $V$ type there.

### Harmonic blocks for $U$

Write $m$ for the number of large $V$ letters, in their
given order. Use $L$ disjoint blocks of $m+1$ tagged sites
to carry a copy of $U^{\otimes L}$. For every block choose
degree-$(r+1)$ monomials $I_0,\dots,I_m$ in those large
letters, with $Y_1$-degree twelve. Require $I_j$ for
$1\le j\le m$ to contain its $j$-th letter, and require
all monomials in all blocks to have pairwise $\ell^1$
distance at least six.

These choices are available. Adjoin to the preceding large-only
source patterns the $Y$'s with exponents $12,1,\ldots,1$,
then remove ten old units to reach degree $r+1$.
To arrange a specified non-first letter if necessary, transfer
one further old unit to it. Since $d\to\infty$, this can
always be done. The number of preimages is polynomial in $n$,
as is each radius-five ball. Thus greedy choices suffice.

At the ordered sites of one block let
$F=\prod_{\ell=0}^m V_\ell^{I_\ell}$, where $V_\ell$
denotes the column of large variables at site $\ell$.
For $u\in U$ use the polynomial
$$
      \sum_{j=0}^m (-1)^j u_j
                 \det\!\big[\partial_{V_{s,\ell}}\big]_
                     {1\le s\le m,\ 0\le\ell\le m,\ \ell\ne j} F,   \tag{6}
$$
where $u_j$ is $u$ in the $U$-variables of site $j$.
Take its alternating projection on the block. Each term has
$U$-degree one in a single site and zero elsewhere, and
the difference of degrees is $r$ at each site. Every summed
contraction kills (6). Indeed differentiating the $u_j$'s gives
the expansion by a first row of a determinant with a repeated
row of commuting derivatives for a large $V$ letter, and
small $V$ letters do not occur. These equations survive the
alternating projection.

The result is nonzero for a basis letter $u$. Take $j=0$
and the diagonal derivative term, nonzero by construction.
No other placement can contribute to that exterior monomial,
since each site changes its initial $V$-exponents by at
most one, and all are separated. With placements fixed, the
$U$-letter identifies $j$, and each changed exponent
determines the derivative. This embeds $U$ by equivariance.
Different blocks use orthogonal one-site monomial subspaces,
again by separation. Their $Y_1$-degrees eleven or twelve
keep them separate from the earlier small $V$ tags even
after changing one letter of a tag. Thus the tag requirement
in §2 holds, and wedging the block copies embeds $U^{\otimes L}$.

Take in it a unit highest vector of type $\alpha$, wedged
with the small $V$ vector above. This is the $v$ of §2.
It has fixed large $V$ weight since each determinant term
removes one unit of each large letter. The number of tag sites
is $t=(m+1)L+|\nu_{\rm small}|$. All tagged vectors used
are harmonic. If the remaining sites have $k=0$, wedging
them with this tag vector is harmonic as well, by the derivation
rule. The joint kernel is stable under both row groups.

### Regular sites

Use uniform subset marginals on the source as in Density §3
and discard patterns with positive $k$ or a small letter.
Their total mass is at most $L+|\nu_{\rm small}|\le a^{.2+o(1)}$,
and their total $V$-degree weighted by those marginals is
at most $d(L+|\nu_{\rm small}|)+L\le a^{.2+o(1)}$.
Their information cost is at most $a^{.2+o(1)}$ by the
entropy modulus in Density §3. Since $k\le L$ on source
patterns of positive marginal, there are only
$\exp(O(n\log a))$ such patterns.

On the retained patterns carry out Density §3 with $V$ alone.
There are the following numerical changes. Here the new-only
weight remains $c^g$, all other $V$-weights are $\omega$,
and the scale factor is $(b-t)/N=1+O(a^{-.8+o(1)})$.
Each discrepancy $\Delta_i$ is $O(a^{.2+o(1)})$, and
$\Delta_i^-/m_i=O(a^{-.7+o(1)})$ on large letters, or
$O(a^{-.8+o(1)})$ otherwise, with the same zero convention.
All terms of $D$ are supported on large $V$ letters.
Thus the same splitting yields entropy at least
$\log S+c_1 a/n^3$ and (3), with $k=0$ throughout.
Some old row has $\omega_i\ge a/n$.
Applying (4) inside the harmonic kernel proves (1) in this case.

## 4. The larger positive change

Suppose now $L>a^{.2}$, so $p>0$. We explain the incidence
reduction since it uses the shell at negative degree difference.
Put
$$
 f=p+1,\quad D_0=\lfloor a^{.02}\rfloor,\quad
      l=fD_0+\binom f2,\qquad l'=l+fr .
$$
Both strips fit since $\alpha_1\ge a^{.2}/n,\ \beta_1=c$.
Remove horizontal strips of lengths $l,l'$ from $\alpha,\beta$
respectively by deleting bottom boxes in the rightmost columns,
to leave $\mu,\nu$. Put $b_0=b-f$.
Then $T$ is at least the unrestricted multiplicity of
$\mu,\nu$ on $b_0$ exterior sites with $k\le3R$.

Indeed take the $f$ auxiliary sites with first entries $u_i,v_i$
in $U,V$. Use
$$
             \prod_i u_i^{D_0}v_i^{D_0+r}
                                      \prod_{i<j}(u_i v_i-u_jv_j).
$$
This is precisely the [auxiliary-site argument](../sparse-changes/Proof.md#2-removing-the-incidence-equations)
with the two displayed degrees. On the auxiliary incidence locus
it is nonzero at $u_i=1$ and distinct nonzero $v_i$ summing
to zero. Complete the $u$ row to a basis of the annihilator
of that $v$ row and set the remaining $V$ rows to zero.
Thus restriction is injective on its row module of types
$(l),(l')$. Pieri supplies the requested $\alpha,\beta$
with each copy of $\mu,\nu$. The incidence-correcting Laurent
path there applies, as the auxiliary $U$ matrix has full row
rank and replacing any auxiliary site by a regular one decreases
its total degree by at least $2(D_0-3R)>0$.
The leading Laurent coefficient recovers the product after the
alternating projection. This proves the reduction.

Use active, large and small letters for these **reduced** $\mu,\nu$.
When a reduced type has trailing zeros retain them as small letters.
Some active old $\nu_i\ge a/(3n)$ because $|\omega|\ge a$.

### Small letters and source truncation

For each small $U$ box use one tag with large-letter pattern
of difference $r+1$, augmented by one small $U$-letter.
For each small $V$ box use a large-letter pattern of difference
$r-1$, augmented by one small $V$-letter. Require all
large-letter tags of each kind distinct, with $Y_1=7$ and
$k\le R+1$. These supply the desired unit highest vector as
in Density §2, by tensoring the two small-group constructions.
Each tag has exactly one small letter, giving the separation
required in §2. We have $t=|\mu_{\rm small}|+|\nu_{\rm small}|
\le a^{.1+o(1)}$, and $D$ is supported on large letters.

To obtain the tags use any source subset. At least $a-o(a)$
patterns use only letters large after the strip deletions, have
$k\le R$, and $|x|\ge10$. Indeed nonlarge letters originally
have aggregate weight $O(na^{.9}+l+l')=o(a)$, at most
$L/R=o(a)$ sites have larger $k$, and the number of possible
patterns with $|x|<10$ is polynomial in $n$. Adjoin the
$Y$'s as $7,1,\ldots,1$, then remove five old $X$ units
or seven respectively. The multiplicity of either operation
is at most $n^7$. This suffices for all tags and ensures the
claimed degree bound.

Take the uniform source subset marginals. Discard every pattern
meeting any small letter and all with $k>R$. Let $z_{u,x}$
be the remaining masses, and $N$ their sum. Then
$$
    a-N\le n a^{.1}+l+l'+L/R\le a^{1-\gamma+o(1)},\qquad
        \sum h_2(z_{u,x})\ge\log S-a^{1-\gamma+o(1)},               \tag{7}
$$
using again the entropy modulus and a universe of size
$\exp(O(n\log a))$.
Put $N'=b_0-t,\ \xi=N'/N=1+O(a^{-\gamma+o(1)})$.
For each retained old $U$- or $X$-coordinate write $m_i$
for its mean total $\sum z_{u,x}P_i$, with $P=(u,x)$.

## 5. Redistributing the discarded positive degree

Discarded patterns may carry large total weight, concentrated
on few coordinates. We will make a distribution of bounded-degree
centers by thinning, rescaling, then adding matched pairs of old
letters by a common random shift. A pair always consists of
one letter of $U$ and one of $X$.

### Thinning

Set $\delta=a^{-\gamma/2}$. At a pattern $(u,x)$
independently remove each unit of $u$ with probability $\delta$.
If $j$ units were removed, remove a uniformly chosen $j$-set
of the $|x|$ units of $x$, viewed temporarily as labeled.
Let $K$ be this stochastic kernel. The sum over all inputs of
transition probabilities to any one output is at most
$$
                             (1-\delta)^{-ph}.                      \tag{8}
$$
For proof take an output $(u',x')$ with $|u'|=s,\ |x'|=s+d$.
At excess $j$, summing over the deleted multiplicities costs
at most
$$
 (1-\delta)^s\delta^j
    \binom{s+p+j-1}j
    \frac{\binom{s+d+h+j-1}j}{\binom{s+d+j}j}.
$$
Indeed each possible deleted $U$-tuple of size $j$ contributes
the product of binomial coefficients choosing those deletions.
Their sum is $\binom{s+p+j-1}j$ by multiplying generating
functions. For $X$ there is the additional division by the
number of equally likely subsets. Allow all coordinates for this
upper bound. The binomial product and ratio are at most
$\binom{s+ph+j-1}j$ by multiplying the inequalities
$$
              \frac{(z+p)(z+d+h)}{z+d+1}\le z+ph
                               \qquad(z=s,\ldots,s+j-1).
$$
Summing the series proves (8).

Write $\widetilde z=\xi K z$ for the resulting masses with
rescaling (using the convention outputs index rows), of total
$N'$. Every mass is at most
$\xi(1-\delta)^{-ph}=1+O(a^{-\gamma/2+o(1)})$.
Adjoin $Y_i=1$ at every pattern. For a letter $i\in U$ or
old $X$, write $\widetilde m_i$ for the resulting weight
and $M_i$ for the mass of original retained patterns using it.
By direct expectation,
$$
 \begin{aligned}
  \widetilde m_i&=\xi(1-\delta)m_i
                                     &&(i\in U),\\
  \widetilde m_j&=\xi(1-\delta)m_j+
          \xi\delta\sum z_{u,x}\,\frac{d x_j}{d+|u|}
                                     &&(j\in X).
 \end{aligned}                                                      \tag{9}
$$
The second summand is at most $2\delta d M_j$.
Also the mass using any such letter after thinning and scaling
is at least $M_i/2$, since any specified unit survives with
probability at least $1-\delta$.

### A common convolution

For active old letters put
$$
       C_i=\mu_i-D_i-\widetilde m_i\quad(i\in U),\qquad
       A_j=\nu_j-D_j-\widetilde m_j\quad(j\in X).
$$
For retained active letters their target $\lambda_i^*-D_i$
is at least $1-O(a^{-.07})$ times their original length,
because the strip sizes are at most $a^{.02+o(1)}$,
active lengths are at least $a^{.1}$, and $D$ is supported
on large letters of length at least $a^{.9}$. Since
$\xi(1-\delta)\le1-\delta/2$, (9) gives
$$
         C_i\ge \delta\mu_i/4,\qquad
                     A_j^-\le2\delta d M_j .                        \tag{10}
$$
Let $C_*=\sum C_i$, $A_*=\sum A_j^+$.
The sum of the active $\mu_i$'s is $L-o(L)$. Hence $C_*\ge a^{.2-\gamma/2-o(1)}$.
By the degree difference $r$ of each site, including the tags,
$$
     \sum A_j-C_*=-\sum_{i\in Y}(\nu_i-D_i-N')
                                  =O(a^{.1+\gamma+o(1)}).            \tag{11}
$$
In particular $A_*>0$. Put $s_j=(C_*/A_*) A_j^+$.
These are nonnegative and sum to $C_*$.

Add a common random shift to the scaled thinned masses,
using only active $U,X$ letters. It has expected increments
$C_i/N'$ and $s_j/N'$ per center and adds the same number
of units in each alphabet. For example take an integer random
variable of mean $C_*/N'$, rounded up or down with appropriate
probabilities, then sample that many independent letters from
each of the two normalized increment lists. The shift adds at
most $\lceil C_*/N'\rceil=a^{o(1)}$ pairs because
$C_*\le L$. Since the shift law is independent of the input,
its action is a convex combination of injective translations,
so the bound on individual masses is unchanged.

Let $u_P$ be the resulting center masses, keeping $Y_i=1$,
and put $b_i=\sum_P u_P P_i,\ M_i'=\sum_{P_i>0}u_P$.
Then $k\le R+a^{o(1)}\le2R-1$ on all centers. The desired
$U$-totals are exact, $b_i=\mu_i-D_i$.
On active $V$ letters $j\ne1$ the residual errors
$\Delta_j=\nu_j-D_j-b_j$ obey
$$
       \sum_{j\ne1}|\Delta_j|\le a^{1-\gamma/2+o(1)},\qquad
       \Delta_j^-\le a^{-\gamma/2+o(1)} M_j'.                       \tag{12}
$$
For new letters use $b_j=M_j'=N'$ and (11)'s individual
error bound. For old letters $\Delta_j=A_j-s_j$.
The total absolute error is at most $2\sum A_j^-$
plus the absolute error in (11). For $A_j<0$ the individual
negative error follows from (10) and $M_j'\ge M_j/2$.
If $C_*/A_*>1$, then
$C_*-A_*\le a^{.1+\gamma+o(1)}$ by (11), so for
$A_j>0$ one has
$\Delta_j^-\le a^{-.09}s_j$ eventually.
Use $s_j\le b_j\le 3R M_j'$ in that case.
Consequently every $b_j=O(\nu_j)$, including the first
new letter separately.

## 6. Creating the neighboring patterns

Some active old $i_0\in X$ has $M_{i_0}'\ge N'/n$,
because each center uses an old letter ($d>0$).
Put $\rho_{i_0}=1/100$ and
$\rho_i=n^{-14}$ on all other active $U,V$ letters
apart from $Y_1$. At each center $P$, for every active
$j\ne1$ of $V$, make the following two transfers of mass.
$$
 \begin{array}{ll}
       u_P(\rho_j M_j'+\Delta_j^+)/N'
                      &\text{to }P-e_1^V+e_j^V,\\
       u_P\mathbf1_{P_j>0}(\rho_j+\Delta_j^-/M_j')
                      &\text{to }P+e_1^V-e_j^V .
 \end{array}                                                       \tag{13}
$$
Use zero for a zero ratio. For every active $i$ of $U$, make
the additional transfers
$$
 \begin{array}{ll}
       u_P\rho_i M_i'/N'
                      &\text{to }P+e_1^V+e_i^U,\\
       u_P\mathbf1_{P_i>0}\rho_i
                      &\text{to }P-e_1^V-e_i^U .
 \end{array}                                                       \tag{14}
$$
Invalid moves have mass zero. By (12), together they remove at
most $u_P/10$ and at least $u_P/(100n)$. Each family is
injective for fixed $i$ or $j$. Thus every resulting
neighboring mass is at most $1/2$, even allowing coincidences
between different transfers. Neighbors have $Y_1=0,2$. Centers retain $Y_1=1$ and have mass at most $1-1/(200n)$
by the individual bound from §5.
The resulting masses $p_P$ are therefore probabilities.
Both (2) and (3) hold. Indeed (13) adjusts every coordinate
$j\ne1$ exactly, (14) has zero net change, and $Y_1$
is forced by the degree difference. For the neighbor bounds use
$b_i\le3R M_i'$ and $b_i+\Delta_i^+\gg\nu_i$ on $V$,
and $b_i\gg\mu_i$ on $U$.

### Retaining the entropy

Let $c_*=\min(1,(1-\delta)^{ph}/\xi)$. The map from retained
source masses $z$ to $c_* u$ on centers has all row and
column sums at most one, by (8) and the common convolution.
Its column sums equal $c_*\xi=1-O(a^{-\gamma/2+o(1)})$.
By concavity at each output coordinate, adding missing mass at
zero, and by (7),
$$
       \sum_P h_2(c_*u_P)
                       \ge\log S-a^{1-\gamma/2+o(1)} .               \tag{15}
$$
Here $\sum h_2(z)\le a^{1+o(1)}$ by the same entropy modulus.

Starting from these scaled masses perform only the two proportional
terms of (13) for $i_0$, multiplying transferred masses by
$c_*$ and omitting $\Delta_{i_0}^\pm$.
These are disjoint splits. Their entropy gain is at least
$c_*\rho_{i_0}M_{i_0}'\log 2\gg a/n$ as in Density §3.
The sum of the absolute changes needed to pass from this partial
split to the actual final probabilities is bounded by
$$
                 O(a n^{-13})+a^{1-\gamma/2+o(1)}
$$
by (12), the scaling and the remaining proportional transfers.

For the $a^{1-\gamma/2+o(1)}$ part, the entropy modulus
$Z\log(eL_0/Z)$ on a universe of size
$L_0\le\exp(O(n\log a))$ costs $a^{1-\gamma/2+o(1)}$.
For the $O(a n^{-13})$ part it is important that $n$
may grow slowly. We give a direct bound that does not pay
$\log a$.

Indeed for any changes in probabilities of absolute values
$x_P$ and sum $Z$, with $|P|$ now denoting total degree
in both alphabets, one has
$$
        \sum h_2(x_P)\le
           Z(1-\log Z+O(n))+\sum |P|x_P .                          \tag{16}
$$
Use $h_2(x)\le x(1-\log x)$ and bound the entropy of
$x_P/Z$ by the cross entropy with probabilities proportional
to $e^{-|P|}$, whose sum before normalization is at most
$(1-e^{-1})^{-n}$. This follows immediately by concavity of
the logarithm. The changes from the remaining proportional moves
are bounded, before cancellation, by moving an $O(n^{-13})$
fraction of each center to patterns of degree differing by
at most two, so their contribution to the last sum is
$O(a n^{-12})$, since $\sum u_P |P|=O(an)$.
The $\Delta^\pm$ terms of (13) may have total degree as
large as $O(R)$, so for all other changes use the unweighted
modulus above instead. To formalize this
separation, decompose each absolute change $x_P$ into
nonnegative parts bounded by the respective absolute-change
estimates before cancellation. Binary entropy is subadditive
for arguments summing to at most one, so apply (16) only
to the proportional part and the unweighted modulus to all
other parts. The total entropy loss is $o(a/n^3)$.

This proves $\sum h_2(p_P)\ge\log S+c_2a/n^3$ with an absolute
$c_2>0$. Combining the unrestricted estimate (4) with the
incidence reduction of §4 proves (1). $\square$
