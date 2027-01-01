# Filtering by the degree of an exceptional site

Use the assumptions (1) and the notation of
[the main calculation](Arbitrary.md), with $s\le R$ and
$t=R-s=d-r-1$. We prove the extra cohomology statement at
the beginning of §3 there.

## 1. Ordinary sites after the exceptional sites are removed

Use the occupied shear complex on a product of $s$ binary lines
with transverse alphabet $X$. In shear degree $u$ it takes
the transverse type $\nu$ in
$$
   \bigoplus
   \mathcal O(c-d_1,\ldots,c-d_s)\otimes
   \bigotimes_i \operatorname{Sym}^{d_i}X
       \otimes\bigwedge^u(U_1^*\otimes X),
            \qquad d_i\ge1,\quad \sum_i d_i+u=2m+d .
$$
The differential replaces a transverse by a binary letter and
wedges with the corresponding shear dual, discarding derivatives
of singletons. Take symmetric site invariants. A site giving first
line cohomology is called exceptional. We take line cohomology
before shear cohomology.

First suppose $c\ge1$. Let $z$ be the number of exceptional sites,
$l$ the number of singletons and $E=\sum_i(d_i-2)_+$.
For a nonzero contribution
$$
  l=2r+2-d+E+u,\qquad
  m\le c+s-l+u,\qquad cz\le E\le c+t .
$$
The height bound uses the fact that the symmetric singleton
terms give at most $c$ rows, by Cauchy.
In particular $z\le d-1$. When $z>0$ we also have $c\le q-2$
by Pieri, since an exceptional site has degree at least $c+2$.

Fix $z>0$ and filter this row by increasing total transverse
degree $T$ on its exceptional sites. The differential on an
exceptional site lowers $T$, or maps to the line twist $-1$.
The associated graded differential is therefore just the occupied
sections differential at the other $s-z$ sites. More explicitly,
fixing the exceptional degrees and sites leaves their line
cohomology factors and transverse symmetric powers as coefficients.
Take the ordinary site invariants, and then the invariants for
permutations of equal exceptional degrees, with the sign from first
line cohomology. These operations are exact. By Pieri the remaining
transverse types $\eta$ are obtained by removing $z$ horizontal
strips, each of size at least $c+2$, as in
[§2 of the main calculation](Arbitrary.md#2-the-occupied-sections-complex).
Thus there is cohomology only at $u=0$, with ordinary factor
$P'_{s-z,c}$. It follows that the filtered row too has cohomology
only at zero and these factors give its associated graded.

## 2. A bound from double sites

For $z>0$ it now suffices to estimate the terms at $u=0$.
We show
$$
                             q\le 2c+2d-r .                                \tag{1}
$$
Let $w$ count sites of degree at least three. All exceptional
sites are among them and $w\le E-(c-1)$. Call a site of
degree two a double.

Enlarge the alphabet to $X\oplus Y$, where $\dim Y=m$
and $X$ is sufficiently large. Test for $\det Y$ and type
$\rho$ on $X$. The occurrence of $\nu$ implies that this test
is nonzero by vertical Pieri. It need not exclude other types.
Each site uses at most one $Y$ in this test, and the singletons
use at most $c$ in total. The latter follows by alternation
of the $Y$ labels on singleton sites with binary factor $U_{c-1}$.

Write $a_0$ for the number of doubles carrying no $Y$ and $b_0$
for the analogous number among the $w$ higher degrees. Then
$$
       a_0+b_0\le c+s-l-m=c+t-E .
$$
The doubles carrying a $Y$ label contribute exterior powers
of $U_{c-2}\otimes X$ after this test. Indeed the site symmetry
is reversed by the determinant on $Y$. Their total transverse
width is at most $c-1$ by exterior Cauchy, also true when $c=1$
and there are no doubles. The higher degrees use $E+w+b_0$
letters of $X$ and the singletons use $r+1-a_0-b_0$.
Consequently
$$
 \begin{aligned}
 q-1=\rho_1
 &\le c-1+2a_0+E+w+b_0+r+1-a_0-b_0\\
 &\le r+2c+t+w
 \le r+2c+2t+1 ,
 \end{aligned}
$$
as asserted. By (1) and the hypotheses on $q$ we have
$c\ge d+1$ and $c\ge5$. This also forces $z=1$ since
$(z-1)c\le t$.

For $c<0$ all contributions have line cohomology degree $s$.
At $c=0$ every site would use at least two letters, leaving
$d-2r-2-u$ in excess over two. There are at most that many higher
sites. In the same determinant test at least $m-d+2r+2$ doubles
must use a $Y$, since the shear duals can carry at most $u$.
Their line cohomology now has dimension one and the sign from
that cohomology cancels the determinant sign. These doubles
therefore give a symmetric power of $X$ of degree at least
$m-d+2r+2$, impossible since $\rho_1\le m-3d+1$.

At positive twists the surviving first line cohomology now
contributes a module $C$ in total degree one. It has no possible
differential to degree two on sections by (4) in the main proof.
The identification with the kernel on that row is canonical
since sections have no degree-one cohomology.
The filtration by $T$ is preserved by multilinear multiplication.
In fact each pure power $\xi^s\in U_s$ acts by multiplication
by $\xi$ at every site. The exceptional twist increases by one,
so an exceptional line factor remains exceptional or is killed.
The graded layer at $T$ thus has components
$$
 H^1(\mathbf P^1,\mathcal O(c-T))\otimes P'_{s-1,c}
                        \qquad(1\le c\le T-2),                              \tag{2}
$$
summed over $\eta$ obtained by removing a horizontal strip of
size $T$. The action of $\xi^s$ multiplies by $\xi$ on the
first factor and by $\xi^{s-1}$ on the second.

## 3. Freeness in the range of (2)

For each nonzero layer we have $d+3\le T\le q$.
Fix such a $T$ and $\eta$, and put $s'=s-1$.
Then $s'-R'=T-e-1-t>0$, with $e=m-\ell(\eta)\le1$.
At every positive twist the ordinary product of $s'$ lines
therefore has no exceptional terms by the elementary count
of §1, since $c(z'-1)\le R'-s'$ for its exceptional count $z'$.
At zero all terms vanish since $|\eta|=2m+d-T<2s'$.
At negative twists all nonzero groups have height at least $s'$.
By §1 and the sections calculation invoked there,
up to and including twist $T-2$ the only other group is
$P'_{s',c}$ at height zero.

Apply the [base-point-free Koszul argument](../mean-two/GeneralRow.md#5-why-the-relations-separate)
to these ordinary sites over $\operatorname{Sym} U_{s'}$.
Through internal degree $T-2$ the first Tor on the bottom row
must vanish. Indeed the only possible incoming maps into column
$-1$ would need a source to the left of $-s'-1$. Choosing
equivariant lifts of the minimal generators therefore gives a
free presentation with no relations in that range.
In (2) we may replace $P'_{s',c}$ by the direct sum of
$$
                         A_g\otimes G(s-1,c-g),
$$
as modules through degree $T-2$, where $A_g$ is the corresponding
generator space. By §2 every relevant $g$ satisfies
$g\ge\max(5,d+1)$.

## 4. A presentation on the exceptional line

Work over $\mathcal R=\operatorname{Sym} U_s$ and take Tor
against the residue field. Write $w$ for internal degree.
Each generator in §3 gives, up to its factor $A_g$ and shift
$g$, the module
$$
 M_v(j)=H^1(\mathbf P^1,\mathcal O(j-v-1))\otimes G(s-1,j),
       \qquad j\ge0,\qquad v=T-g-1\ge1 .
$$
It is supported at $0\le j\le v-1$.
Its action comes from the bundle map
$$
           U_s\mathcal O\longrightarrow U_{s-1}\mathcal O(1),
                  \qquad \xi^s\longmapsto \xi^{s-1}\otimes \xi .
$$
This map is onto at every point, for instance by evaluating on
the binary monomial basis in coordinates adapted to the point.
Its kernel is the line bundle $\mathcal O(-s)$ by determinants.

Take symmetric algebras and twist by $\mathcal O(-v-1)$.
The ideal of the quotient bundle is generated by the kernel
line. Taking cohomology in each degree $j$ thus gives
$$
 \begin{aligned}
 0&\longrightarrow H^0(\mathcal O(j-v-1))\otimes G(s-1,j)\\
  &\longrightarrow [s+v]G(s,j-1)
    \longrightarrow [v]G(s,j)\longrightarrow M_v(j)\longrightarrow0.
 \end{aligned}
$$
Here the brackets are the actual binary modules from first
line cohomology, by Serre duality.
This is a minimal presentation, since $v\ge1$ and its kernel
starts in degree $v+1$. In particular
$$
 \operatorname{Tor}_1 M_v-\operatorname{Tor}_0 M_v=[s+v]w-[v],
      \qquad \operatorname{Tor}_2 M_v\ \text{starts at degree }\ge v+1 .
$$

Finally restore the filtration by increasing $T$.
The second Tor of the new layer starts at least at degree
$g+v+1=T$. The first Tor of the preceding filtered piece is
supported through $T-2$. Indeed for a single earlier layer
$T'<T$ its first Tor has degrees $g'+1\le T'-1$, and this
support bound persists under extensions. Thus the connecting
map from second to first Tor vanishes. The long exact sequence
now gives additivity of the difference of first and zeroth Tor.
This proves (5) of the main calculation, with
$1\le v=T-g-1\le q-g-1$. $\square$
