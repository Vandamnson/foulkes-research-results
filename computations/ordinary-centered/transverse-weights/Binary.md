# Retaining the first two rows

This appendix works directly in the highest polynomial model from
[the main paper](Proof.md). Write $g=b-a>0$, $n=b-2$, $m_0=a-2$,
$e=a-q$ and $p=|\nu|$. The binary variables are the first two rows
of the letter matrix. The other rows are called transverse.

## 1. Binary columns and complementary weights

Let $U=\mathbb C^2$, with the determinant pairing $[-,-]$.
Write $m_0=a-2$ and
$$
           \omega=(q-\nu_{m_0},\ldots,q-\nu_1),\qquad
           \beta=(q^g,\omega),\qquad d=|\beta|=(b-2)q-|\nu|.
$$
On the target side use $b$ binary column vectors $X_i\in U$ formed
from the first two letters and use the transverse matrix $Z$ for
the remaining letters. Work in the polynomial model of multiplicity,
requiring homogeneous degree $a$ at each site and invariance under
permutations of sites. We specify a concrete way to construct highest
vectors.

Fix two ordered anchor labels $z_1,z_2$. Let $W=\mathbb C^b$.
At a binary matrix $X$ of rank two, with rows $\xi_1,\xi_2\in W^*$,
put
$$
    V_X=\ker X,\qquad
    \Phi_X=\iota_{\xi_2}\iota_{\xi_1}(e_1\wedge\cdots\wedge e_b)
                       \in\det V_X .
$$
When the two anchor columns are independent, restriction to $V_X$
identifies the span of the other $b-2$ coordinate covectors
isomorphically with $V_X^*$. Use these restrictions as the basis.
Call the $n$ labels other than the anchors active.

Use the map
$$
       \operatorname{sgn}^q S_\beta W^* \longrightarrow S_\nu V_X,
       \qquad f\longmapsto \Phi_X^{\otimes q}\otimes f|_{V_X}
                                                                  \tag{2}
$$
with the complementary Schur identification. Interpret its values as
highest polynomials of transverse type $\nu$ evaluated on the rows of
$Z$. The sign twist is for the permutation action only.

This expression is polynomial in $X,Z$ even where $X$ has lower rank.
For example realize the Schur module by its exterior columns and
contract each column on one copy of $\Phi_X$, reversing column order
for complementation. Use empty columns through width $q$.
Exterior duality sends the Cartan component isomorphically to the
Cartan component after the determinant twist, as follows by applying
the exterior isomorphisms to the unique summand of highest weight the
sum of the column weights. Thus the construction uses polynomial
operations. It is invariant under binary $\mathrm{SL}_2$ acting on $X$
and under addition to any transverse row of a combination of the two
binary rows. Each raw coordinate weight $w$ of $S_\beta W^*$ gives
degree exactly $q-w_i$ in the site $(X_i,Z_i)$. Indeed each exterior
contraction gives the determinant with precisely those labels omitted
that occur in the dual column. Under permutation the volume introduces
exactly the sign twist in (2).

Consequently for each raw weight $w$ it suffices to supply binary
polynomials with degrees
$$
        e+w_i\quad\text{at the sites},\qquad
        \text{highest order }\Delta=A-B .
$$
Here and below a binary highest polynomial is fixed under adding a
multiple of the first row to the second and has the given weight
difference. Since
$$
             be+d=A+B-2q=\Delta+2(B-q),
$$
the resulting highest weight in all letters is correct.
The needed permutation symmetry will be imposed at the end.

## 2. The source after two transverse evaluations

Let $U_j=\mathbb C^j$ with its permutation action. At $a$
source sites set the transverse entries at two specified sites to
zero. This is injective on highest polynomials. Indeed when the two
binary columns there are independent, one can achieve these zeros by
adding combinations of the first two rows to each transverse row.
Such operations preserve a highest polynomial. The generic set suffices
by polynomiality.

On the $m_0$ remaining sites the transverse type is represented by
$S_\nu U_{m_0}$, or equivalently
$\operatorname{sgn}^q S_\omega U_{m_0}^*$ on permutations.
At a complementary weight $v$ the transverse degree at site $i$
is exactly $q-v_i$. Thus the second-letter exponents $b_i$
on the remaining sites satisfy
$$
          0\le b_i\le b-q+v_i,\qquad \sum b_i\le B .
$$
The first-letter exponents are determined. Recording the second-letter
exponents at the two fixed sites costs at most $(b+1)^2$ choices.
The ordinary-site coefficient data still respect all permutations of
the $m_0$ sites. In particular, forgetting the upper bounds at the
individual sites gives
$$
   S_b\le (b+1)^2
   \dim\left(S_\nu U_{m_0}\otimes
                \bigoplus_{l=0}^B\operatorname{Sym}^l U_{m_0}
        \right)^{\mathfrak S_{m_0}} .                               \tag{3}
$$
Keeping the individual bounds will be important for small variation.

## 3. Distinguishing the marked sites

The following observation allows us to impose the full site symmetry
at the end. In addition to $z_1,z_2$, fix an ordered list of
further marks. Let $h$ count **all** marked sites, including the
anchors. For each label $i$ take
$$
           L_i=X_i\otimes\prod_{j\ne i}X_j
                       \in D_0=U\otimes\operatorname{Sym}^{b-1}U .
$$
The product is in the symmetric algebra. For a generic tuple the
$L_i$ are independent. Indeed evaluating the second factor against
$X_i^{b-1}$ via the determinant pairing kills every other term.
Hence ordered tensor products of $h$ such vectors distinguish
all ordered lists of the marks. They have degree $h$ at every site.

Suppose now that a construction before full symmetrization gives
a polynomial $f$ invariant under permutations fixing these marks,
and with values in $\operatorname{Sym}^s U$ in addition to its other
letters. The action on the binary variables is equivariant. Reserve
$h+t$ degrees of each binary vector $X_i$, so that $f$ has
combined degree $a-h-t$ at each site. Assume
$$
    t\to\infty,\qquad t=o(b),\qquad
    s+hb\le bt/10,\qquad s+hb\equiv bt\pmod2.
$$
Multiply by the tensor product of the tags $L_i$ for the ordered
marks. The resulting auxiliary tensor belongs to
$D_0^{\otimes h}\otimes\operatorname{Sym}^s U$.
Every irreducible binary summand has order at most $hb+s$ and the
same parity as $bt$. By the [binary spanning lemma](../carrying-exponents/Center.md#1-a-spanning-lemma-for-binary-covariants)
we can use $(2b)^h(s+1)$ permutation-symmetric covariants into its
dual, each of degree $t$ at every site, spanning the dual at generic
$X$. Apply the lemma to each irreducible copy and intersect the
finitely many nonempty open sets at each rank. Its estimates are
uniform over the indicated orders.

Pair with each of these covariants and average over site permutations.
The resulting maps are jointly injective. Vanishing of all the averages
implies vanishing of the average of the tagged tensor at generic $X$,
by symmetry and spanning. Independence of the tags isolates the
coefficient of the original ordered list, which equals $f$ times a
nonzero constant. This argument permits any additional output variables,
in particular a free binary vector $Y$ in which the final order
$\Delta$ will be recorded.

## 4. A uniform supply of binary degrees

We give one application covering the large-variation range. Assume
$a\to\infty$, $b\sim a$, $q\le a$, and
$k=(B-a-1)/a\to\infty$, $k=o(a)$. For a weight $w$ of
$S_\beta U_n^*$ on the active labels set $d_i=e+w_i$. Let
$W^+$ be any permutation-stable sum of these weight spaces, with
the sign twist in (2), such that $d_i\ge1.7k$ for every active
label. Put $m=\lfloor k\rfloor$. We claim
$$
 J=\dim\left(W^+\otimes(\mathbb C^{m+1})^{\otimes n}\right)^{\mathfrak S_n}
                    \le a^{O(1)}T_b .                               \tag{4}
$$
Here the action permutes the tensor factors. We keep $\Delta=A-B$
arbitrary, including zero.

Take a third mark $p_0$ among the active sites. In addition to
the three tag degrees reserve $t=\lfloor k/20\rfloor$ degrees at
each site, and put $r=(t+3-e)_+$.
We transfer $r$ copies of the active basis covector at $p_0$ to
each of the two anchors in $S_\beta W^*$. Concretely substitute
$$
   e_{p_0}^*\longmapsto e_{p_0}^*+
               u_1 e_{z_1}^*+u_2 e_{z_2}^*
$$
and take the coefficient of $u_1^r u_2^r$.
This operation is defined on each weight space. Its target has
weight $w'$ with $w'_{p_0}=w_{p_0}-2r$, $w'_{z_i}=r$,
others unchanged. For $r>0$ the inequality $w_{p_0}\ge 2r$
follows from $d_{p_0}\ge1.7k$ and $e<t+3$.
Set
$$
         c_i=e+w'_i-t-3-m\mathbf1_{\{i\ \mathrm{active}\}} .
$$
Each $c_i\ge0$, since $m+3(t+3)\le1.7k$ eventually and
$e+r\ge t+3$. These are the binary degrees still to fill.

**Why restriction remains injective.** Apply (2) to the transferred
vectors. Over the field of rational functions in $X$, both
anchor covectors restrict to linear combinations of the active
basis with nonzero $p_0$ coefficients. The maximal resulting
$p_0$-weight is the original $w_{p_0}$. Its component is a
nonzero scalar times the original vector. Indeed it is obtained
only by replacing both anchors entirely by their $p_0$ components,
giving the multinomial factor for the two transfers times the
two coefficients to power $r$. All other terms have smaller
$p_0$-weight. Distinct active weights of the same $p_0$-degree
remain distinct in these leading components. Thus this construction
is injective simultaneously on the direct sum, even with rational
function coefficients in $X$.

**Short binary strings.** Replace $\mathbb C^{m+1}$ in (4) by
$\operatorname{Sym}^m U$. For each Specht type the proportion
of the multiplicity carried by binary strings of order $s>bt/40$
is $O(1/k)$ by [the principal variance bound](../carrying-exponents/Center.md#2-a-bound-on-the-lengths-of-binary-strings).
Indeed the mean of $s(s+2)$ with weights proportional to string
dimensions is at most $mn(n+2m)$. This estimate survives pairing
with $W^+$. A multiplicity vector for a remaining order $s$
is an equivariant polynomial $f(X;Z')$ with values in $W^+$,
of degree $m$ at each active site, and order $s$ in an auxiliary
binary vector $Z'$, using self-duality for $\mathrm{SL}_2$.
It is invariant under simultaneous permutations of active labels.
There are only polynomially many possible orders and each string
has polynomial dimension.

**Filling the residual degrees.** Put
$$
       u=\sum_i c_i-\Delta=2(B-q)-nm-b(t+3).
$$
This is independent of $w$ and at least $0.8ak$ eventually.
Choose $3b\le l\le3b+3$ congruent to $u$ modulo four and put
$j_0=(u-l)/4$. For each $w$ use the multiplier
$$
        P_w(X;Y,Z')=\sum_{\Gamma,f,h}
         \prod_{\{i,j\}\in\Gamma}[X_i,X_j]^2
         \prod_i[X_i,Y]^{f_i}[X_i,Z']^{h_i}.
$$
The sum is over loop-free multigraphs on the $b$ labels with $j_0$
edges and nonnegative integer lists satisfying
$$
     \sum f_i=\Delta,\quad \sum h_i=l,\quad
                       2\deg_\Gamma(i)+f_i+h_i=c_i .
$$
To verify existence, the capacities $\lfloor c_i/2\rfloor$
sum to at least $(u-b)/2\ge2j_0$, and even omitting one their sum
is at least $(u-2b)/2\ge j_0$, since $c_i\le a\le b$.
Consequently truncating each at $j_0$ leaves at least $2j_0$
units. List $2j_0$ of them consecutively by vertex and pair the
first half with the second half in order. This has no loops. The
remaining degrees have sum $\Delta+l$, so split them between
$f_i,h_i$ as required. Taking $X_i=(1,s_i)$ for distinct real
$s_i$ and $Y=Z'=(0,1)$ makes every term positive.

Multiply each weight component of the covariant by its $P_w$,
then transfer the marked weight and apply (2). This is jointly
injective by the leading component argument and nonvanishing of
each multiplier. The multipliers and transfers commute with the
simultaneous permutations fixing the three marks. The result has
degree $a-t-3$ on every site and orders $\Delta,s+l$ in
$Y,Z'$ respectively. Since $s\equiv nm\pmod2$, we have
$s+l+3b\equiv bt\pmod2$. Also $s+l+3b\le bt/10$ eventually.
Apply Section 3 to the $Z'$ indices with $h=3$.
All remaining polynomials are symmetric at the sites, homogeneous
of degree $a$ there, and covariant of order $\Delta$.
Taking $Y=(0,1)$ reads their binary highest component. It
determines the whole covariant by equivariance, and Section 1
shows that this component has type $\lambda$. Hence the dimension
for each small order is bounded by $(2b)^3(s+l+1)T_b$.
Accounting for the order count, string lengths and discarded
fraction proves (4). $\square$
