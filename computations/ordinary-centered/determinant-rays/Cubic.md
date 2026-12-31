# The last exceptional step on a ternary cubic determinant ray

This companion to [the ray argument](Proof.md) and [Asymptotic.md](Asymptotic.md)
gives an exact cutoff for the linear growth of a fixed ternary cubic
multiplicity. The proof below is independent of the asymptotic estimate.

Research draft developed with OpenAI Codex. Independent mathematical review and formal verification are pending.

## 1. The step and its cutoff

Fix $b\ge3$ and a partition $\lambda$ of $3b$ with at most three parts,
padded by zeros. For $c\ge0$ write

$$
 T_c=[s_{\lambda+(c,c,c)}]h_{b+c}[h_3],\qquad
 r=\lambda_1-\lambda_2,\qquad s=\lambda_2-\lambda_3,\qquad
 k=\lambda_1-2\lambda_3 .
$$

Let $\chi$ be the character of $U=\mathbf S_\lambda\mathbb C^3$,
evaluated on diagonal matrices, and let $\omega$ be a primitive cube
root of unity. For $p=0,1$ put

$$
 d_p=\frac{\dim U+8\chi(1,\omega,\omega^2)
                       +9(-1)^p\chi(1,1,-1)}{18}.
$$

**Theorem.** If $c\equiv p\pmod2$, then

$$
 0\le T_{c+12}-T_c\le d_p,\qquad
 T_{c+12}-T_c=d_p\quad\text{for }c\ge k-9.
$$

The least nonnegative cutoff valid for both parities is
$\max(0,k-9)$. In fact, put

$$
 h_p=
 \begin{cases}
 k   & p\equiv k\pmod2,\\
 k-1 & p\not\equiv k\pmod2,\ r>0,\\
 k-3 & p\not\equiv k\pmod2,\ r=0 .
 \end{cases}
$$

On parity $p$ the step equals $d_p$ whenever $c>h_p-10$.
If $h_p\ge10$, the last exception occurs at $c=h_p-10$ and
the step there is exactly $d_p-1$. If $h_p<10$, there are no
exceptions on that parity.

In particular $T_c=d_p(b+c)/12+O_\lambda(1)$ on each parity, so
the constant $C_3$ of [Asymptotic.md](Asymptotic.md) is $1/12$.
When $d_p=0$ the entire parity vanishes, as the proof will show.
The result has no hypothesis on the source multiplicity.
For example, if $\lambda=(6m,0,0)$ and $b=2m$ with $m\ge2$, the
last exceptional step starts at $c=6m-10$. Thus even this single
family requires cutoffs growing with the initial shape. At $m=2$,
for instance, $d_0=9$ and $T_2,T_{14},T_{26}$ are $1,9,18$.
The first step gains eight copies and each later step from $c=14$
in this progression gains nine.

**Background.** The multigraded series is classical. In
[Broer, *Hilbert series for ternary forms*, CWI Tract 84 (1991),
pp. 1–18, Remark 6.4 and Theorem 6.5](https://ir.cwi.nl/pub/13205/13205D.pdf#page=20),
the nullcone series is related to the polynomial ring series by the
two invariant factors, and an explicit rational function encodes
the multiplicities. Dualizing the ambient representation interchanges
the two highest weight variables, as in Remark 6.6. Here we extract the
last exceptional degrees directly from the geometry of the cusp and
a short list of small multiplicities.

## 2. Invariants and the cusp

Write $E=\mathbb C^3$, $G=SL(E)$, $W=\operatorname{Sym}^3 E$ and
$R=\operatorname{Sym}W=\mathbb C[W^*]$. Let $x,y,z$ be the dual
coordinates on $E$. A diagonal matrix on $E$ acts on these coordinates
by its inverse. Consider the family of cubics and the subgroup

$$
 f=x^3+y^2z,\qquad F(u,v)=f+u xz^2+v z^3,\qquad
 a(t)=\operatorname{diag}(t^{-1},t^{-4},t^5)\in G .
$$

The matrix $a(t)$ has weights $1,4,-5$ on $x,y,z$, so

$$
 a(t)F(u,v)=t^3 F(t^{-12}u,t^{-18}v).
$$

The map $(g,u,v)\mapsto gF(u,v)$ from $G\times\mathbb A^2$ to
$W^*$ has invertible differential at $(1,0,0)$. The six off-diagonal
infinitesimal changes of variables give nonzero multiples of
$x^2y,x^2z,xyz,yz^2,xy^2,y^3$. The trace-free diagonal changes
span $x^3,y^2z$. The remaining monomials are $xz^2,z^3$.
Thus restriction of invariants to the family $F(u,v)$ is injective.
A homogeneous invariant of degree $n$ there contains only monomials
$u^i v^j$ with $4i+6j=n$.

For completeness, the invariant spaces in degrees 4 and 6 both have
dimension one. Write $w_n(\alpha)$ for the coefficient of
$t^n X^{\alpha_1}Y^{\alpha_2}Z^{\alpha_3}$ in

$$
 \prod_{i+j+\ell=3,\ i,j,\ell\ge0}
        (1-t X^iY^jZ^\ell)^{-1}.
$$

By the Weyl alternant formula, the multiplicity of the $GL(E)$ type
$\nu$ in $R_n$ is the alternating sum of
$w_n(\nu+\delta-\sigma\delta)$, where $\delta=(2,1,0)$.
In the order of the six rearrangements of $\delta$ given by
$210,201,120,102,021,012$, the signs are $+,-,-,+,+,-$.
For the invariant type $\nu=(n,n,n)$ the two rows are

| $n$ | 210 | 201 | 120 | 102 | 021 | 012 | alternating sum |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 25 | 21 | 21 | 16 | 18 | 16 | 1 |
| 6 | 103 | 93 | 93 | 80 | 82 | 78 | 1 |

Consequently one can normalize invariants $I_4,I_6$ of degrees
4 and 6 to restrict to $u,v$, respectively. Injectivity of restriction
now proves

$$
 A=R^G=\mathbb C[I_4,I_6]
$$

as a polynomial algebra. These two polynomials are coprime in $R$.
Indeed $G$ is connected, so it preserves the line of each irreducible
factor of an invariant, and it has no nontrivial characters. The
factors and their complementary factors are therefore invariant, and
coprimality follows in $A$. In particular $I_4,I_6$ are a regular
sequence in the polynomial ring $R$.

**The cusp orbit.** We claim that
$D=R/(I_4,I_6)$ is the coordinate ring of the closure of $Gf$.
The common zero scheme $N$ is a complete intersection of pure
dimension eight. Every cubic in $N$ is singular. Indeed the locus of
singular cubics is an invariant hypersurface. To see this, the incidence
of cubics singular at a specified point of $\mathbb P^2$ is a vector
bundle of rank seven over $\mathbb P^2$, since the three first partial
derivatives there impose independent linear conditions. Its image in
$W^*$ is closed and irreducible of dimension nine, as $f$ has only
one singular point. Its homogeneous defining polynomial is invariant
by the same character argument, hence vanishes on $N$.

Moving a singular point to $[0:0:1]$ gives the form
$zQ_2(x,y)+Q_3(x,y)$. A change of variables by $g\in GL(E)$
multiplies the value of $I_j$ by $\det(g)^{-j}$, as one sees by
factoring $g$ into a scalar and a special linear matrix.

* If $Q_2$ has rank two, reduce it to $xy$. The matrix
  $\operatorname{diag}(t^{-1},t^{-1},t^2)$ sends the form to
  $xyz+t^3 Q_3$. Here $I_4(xyz)\ne0$. In fact $F(-3,2)$ has
  $I_4=-3$ and has a singular point at $[1:0:1]$ with nondegenerate
  quadratic part $3(x-z)^2+y^2$ in the chart $z=1$. Applying the
  same reduction and taking the limit proves the assertion.
  This excludes rank two from $N$.
* If $Q_2$ has rank one, reduce it to $y^2$. Unless the form is
  reducible, the coefficient of $x^3$ is nonzero. A shift of $x$
  by a multiple of $y$ eliminates $x^2y$, and a shift of $z$ by a
  linear form eliminates $xy^2,y^3$. Rescaling gives $f$.
  The $GL(E)$ orbit of $f$ equals its $G$ orbit since $a(t)f=t^3f$.
* If $Q_2=0$, the binary cubic factors over $\mathbb C$.

The reducible locus is the affine cone over the image of multiplication
$\mathbb P^2\times\mathbb P^5\to\mathbb P^9$ of a line and a conic.
It is irreducible of dimension at most eight and contains $xyz$ outside
$N$. Its intersection with $N$ has dimension at most seven. Hence the
irreducible cubics in $N$ are dense, all in the orbit of $f$, and
$N$ is topologically irreducible. The normalizations
$I_4(F(u,v))=u$ and $I_6(F(u,v))=v$ show that the two differentials
are independent at $f$. Thus $N$ is generically reduced. A complete
intersection in a polynomial ring is Cohen–Macaulay and has no
embedded associated primes, so generic reducedness implies reducedness
here. This proves the claim, in particular that $D$ is a domain.

## 3. The numerator and its two parity sums

Set $M_j=\dim\operatorname{Hom}_G(U,R_j)$ and
$q_j=\dim\operatorname{Hom}_G(U,D_j)$, with negative subscripts
interpreted as zero. The type of $U$ for $G$ is specified by $(r,s)$.
The unique possible polynomial extension of this type in degree $3j$
has shape

$$
 (r+s+e,s+e,e),\qquad e=j-(r+2s)/3 .
$$

If $e<0$ the multiplicity is zero. In particular $M_{b+c}=T_c$.
The regular sequence and exactness of $G$-invariants in characteristic
zero give

$$
 q_j=M_j-M_{j-4}-M_{j-6}+M_{j-10},\qquad
 \sum_{j\ge0}M_j t^j=\frac{\sum_{j\ge0}q_j t^j}{(1-t^4)(1-t^6)}.
 \tag{1}
$$

The numerator has nonnegative coefficients. In fact, put

$$
 L=(4\lambda_1+\lambda_2-5\lambda_3)/3
   =(4r+5s)/3=b+k .
$$

A $G$-equivariant homogeneous polynomial map from $N$ to $U^*$ of
degree $j$ is determined by its value at $f$, by density of $Gf$.
Since $a(t)f=t^3 f$, this value lies in the weight $3j$ space of
$U^*$ for $a(t)$. On $E^*$ the weights in decreasing order are
$4,1,-5$. The maximum on $\mathbf S_\lambda E^*$ is
$4\lambda_1+\lambda_2-5\lambda_3$, with multiplicity one. It follows
that $q_j=0$ for $j>L$ and $q_L\le1$.

We next show directly that

$$
 \sum_{j\equiv b+p\pmod2}q_j=d_p .
 \tag{2}
$$

One could also deduce (2) by comparing (1) with the leading term in
[Asymptotic.md](Asymptotic.md). We include a proof using smooth cubics
to make the normalization of both parities explicit.

Lift homogeneous bases of $(D\otimes U^*)^G$ to
$B=(R\otimes U^*)^G$. The lifts form a free $A$-basis. Indeed,
reduction modulo $(I_4,I_6)$ is surjective on covariants, and its
kernel is $I_4 B+I_6 B$ by exactness. Degree induction gives generation
and (1) gives independence in each degree.

Let $\widetilde G=\{g\in GL(E):\det(g)=\pm1\}$ and
$V=U\otimes\det^p$. Since $\widetilde G$ is generated by $G$ and
$-I$, the summand $(R\otimes V^*)^{\widetilde G}$ consists precisely
of degrees $j\equiv b+p\pmod2$ in $B$. Indeed $-I$ acts on $R_j$
by $(-1)^j$ and on $V^*$ by $(-1)^{b+p}$. Both generators of $A$
have even degree, so the number of basis vectors in this summand
is the left side of (2).

Write $P=xyz$, $F_0=x^3+y^3+z^3$ and $F_\kappa=F_0+\kappa P$.
The stabilizer in $GL(E)$ of a general $F_\kappa$ is

$$
 H=\{\operatorname{diag}(\eta_1,\eta_2,\eta_3)\pi:
 \eta_i^3=1,\ \eta_1\eta_2\eta_3=1,\ \pi\in S_3\}
 \subset\widetilde G .
$$

Indeed the Hessian determinant of $F_\kappa$ is
$(216+2\kappa^3)P-6\kappa^2 F_0$. It is independent of $F_\kappa$
when $\kappa^3\ne-27$. By the transformation rule for the Hessian,
a stabilizer preserves the pencil spanned by $F_0,P$. Its projective
action permutes the four singular members, given by $\infty$ and
$\kappa^3=-27$ by the three partial derivatives. Only finitely many
projective transformations of the pencil permute these four points,
and each nonidentity one fixes at most two parameters. Thus for
general $\kappa$ the action on the pencil is projectively trivial.
In particular it preserves the three lines of $P$, forcing a monomial
matrix. Comparing coefficients gives exactly $H$.

The translates of nonzero scalar multiples of these general
$F_\kappa$ are dense in $W^*$. At $(1,1,0)$ the differential of
$(g,u,v)\mapsto g(uF_0+vP)$ on $G\times\mathbb A^2$ has full rank
by the six mixed tangent monomials, the two trace-free diagonal
directions and $F_0,P$.

The basis covariants in the chosen parity are independent over
$\mathbb C(W^*)$. Otherwise, express another as a linear combination
of a maximal independent subset over this field. Uniqueness and
equivariance force all coefficients to be $G$-invariant. Every
invariant rational function belongs to $\operatorname{Frac}(A)$,
since its coprime numerator and denominator transform by the same
character of $G$, necessarily trivial. Clearing denominators
contradicts independence over $A$. Thus the basis has full rank
on a dense open set. Evaluating there on a translate of a scalar
multiple of $F_\kappa$ bounds its cardinality by $\dim (V^*)^H$.

For the reverse inequality, the orbit of a general $F_\kappa$ under
$\widetilde G$ is closed in $W^*$. The defining polynomial of the
singular locus from Section 2 takes only finitely many nonzero values
on this orbit, so every point in its closure is smooth as a cubic.
Every smooth cubic has an eight-dimensional $G$ orbit. Indeed its
three partial derivatives are quadrics with no common projective
zero, hence form a regular sequence. The Koszul relations generate
their syzygies, so there is no nonzero linear syzygy and the
infinitesimal stabilizer is zero. A boundary orbit would have smaller
dimension, which is impossible.

Every vector in $(V^*)^H$ therefore occurs as an evaluation. The map
$gF_\kappa\mapsto gv$ for $v\in(V^*)^H$ is regular on the homogeneous
space $\widetilde G/H$. It extends from the closed orbit to a
polynomial map on $W^*$, and exactness of invariants for the reductive
group $\widetilde G$ gives an equivariant extension. The free basis
must consequently have at least $\dim (V^*)^H$ elements.

Finally, among the 54 elements of $H$, three are scalar, six other
diagonal elements and eighteen elements over three-cycles have
eigenvalues $1,\omega,\omega^2$, and twenty-seven elements over
transpositions have eigenvalues $\gamma,\gamma,-\gamma$ for some
$\gamma^3=1$. In the last case the two moved coordinates give
eigenvalues with square $\gamma^{-1}=\gamma^2$. Scalars in $\mu_3$
act trivially on $U$. Averaging the character against $\det^p$
gives $\dim(V^*)^H=\dim V^H=d_p$, proving (2).

## 4. The largest degrees of each parity

For the parity containing $L$ we have

$$
 q_L=1\quad\text{unless }(r,s)=(1,1)\text{ or }(3,0),
 \quad\text{in which cases }q_L=0 .
 \tag{3}
$$

For the other parity, if $r>0$ then $q_{L-1}\le1$. The only way
to lose three units from the maximum torus weight is to lower once
along the simple root with gap three. That space has dimension one
when $r>0$. If $r=0$, then $q_{L-1}=0$ and $q_{L-3}\le1$.
Indeed in that case $U^*$ is a determinant twist of
$\operatorname{Sym}^s(\bigwedge^2 E^*)$. The three weights on
$\bigwedge^2 E^*$ are $5,-1,-4$. There is no loss of three, and
at most one monomial with a loss of nine.

The following small calculations will also give the required
nonvanishings. In the table $j=L-\ell$ for the indicated pair
$(r,s)$. The four entries of the multiplicities column give
$(M_j,M_{j-4},M_{j-6},M_{j-10})$, computed by the six-term
alternant of Section 2 and the shape in Section 3.

| $(r,s)$ | $\ell$ | $j$ | four multiplicities | $q_j$ |
|---:|---:|---:|---:|---:|
| $(6,0)$ | 0 | 8 | $(3,1,1,0)$ | 1 |
| $(0,3)$ | 0 | 5 | $(1,0,0,0)$ | 1 |
| $(2,2)$ | 0 | 6 | $(2,1,0,0)$ | 1 |
| $(4,1)$ | 0 | 7 | $(1,0,0,0)$ | 1 |
| $(5,2)$ | 0 | 10 | $(2,1,0,0)$ | 1 |
| $(7,1)$ | 0 | 11 | $(3,1,1,0)$ | 1 |
| $(1,4)$ | 0 | 8 | $(1,0,0,0)$ | 1 |
| $(9,0)$ | 0 | 12 | $(1,0,0,0)$ | 1 |
| $(3,3)$ | 0 | 9 | $(3,1,1,0)$ | 1 |
| $(1,1)$ | 0 | 3 | $(0,0,0,0)$ | 0 |
| $(3,0)$ | 0 | 4 | $(0,0,0,0)$ | 0 |
| $(3,0)$ | 1 | 3 | $(1,0,0,0)$ | 1 |
| $(1,4)$ | 1 | 7 | $(1,0,0,0)$ | 1 |
| $(2,5)$ | 1 | 10 | $(2,1,0,0)$ | 1 |
| $(0,9)$ | 3 | 12 | $(1,0,0,0)$ | 1 |

Nonvanishing adds in $(r,s,\ell)$. Multiply highest weight vectors
in the domain $D$. The product is a nonzero highest weight vector,
the degrees and weights add, and $L$ is linear in $(r,s)$.

Since $r\equiv s\pmod3$, subtraction of multiples of $(6,0)$ and
$(0,3)$ reduces the pair to one of
$(0,0),(1,1),(2,2),(3,0),(4,1),(5,2)$.
The constant handles $(0,0)$. If the remainder is $(1,1)$ or
$(3,0)$ and a subtraction was made, restore one of the subtracted
pairs. The new remainder is $(7,1),(1,4),(9,0)$ or $(3,3)$.
The rows with $\ell=0$ now prove (3).

If $r>0$ and $r+s\ge11$ then $q_{L-1}=1$. For $r\ge3$ use
$(3,0)$ with $\ell=1$ and (3) for $(r-3,s)$, whose sum is too
large for the exceptions. For $r=1,2$ use $(1,4)$ or $(2,5)$
with $\ell=1$ and add copies of $(0,3)$ with $\ell=0$.
If $r=0$ and $s\ge9$, then $q_{L-3}=1$ by the row for $(0,9)$
and the same additions of $(0,3)$.

Thus for $j\equiv b+p\pmod2$ the numerator vanishes above
$j=b+h_p$. When $h_p\ge10$ its coefficient at $b+h_p$ is one.
Indeed $k=r+s-\lambda_3$, so the preceding size hypotheses hold
in the respective cases.

## 5. Reading off the last exception

Let $f_i$ count the nonnegative integer solutions to $4u+6v=i$,
with $f_i=0$ for $i<0$. For even $i\ge0$ one has
$f_{i+12}-f_i=1$. In $2u+3v=i/2$ the admissible $v$ have a fixed
parity and raising $i$ by 12 increases the upper bound on $v$ by two.
For negative even $i$ the same difference is one at
$-12,-8,-6,-4,-2$ and zero otherwise. It is zero at all odd indices.

Take $n=b+c$ with $c\equiv p\pmod2$. Equations (1) and (2) give
the exact shortfall

$$
 d_p-(T_{c+12}-T_c)
     =q_{n+10}+\sum_{\substack{j\ge n+14\\j\equiv n\pmod2}}q_j .
 \tag{4}
$$

In particular the term at $n+12$ is absent. This proves both step
inequalities. If $d_p=0$ then (2) and nonnegativity force every
numerator term in this parity to vanish, hence also $T_c=0$.

For $c>h_p-10$ all terms on the right of (4) vanish by Section 4.
When $c=h_p-10\ge0$ only the first term survives and it equals one.
Taking the larger of the two last possible exceptional indices gives $k-10$.
If $k\ge10$ this index is attained. Otherwise every step already has
its limiting size. This proves the theorem.

## 6. Smallest uniform step and the zero parities

The integer 12 cannot be reduced uniformly if the increment must
eventually be constant on each parity. For $\lambda=(4,4,4)$ the
even subsequence has slope $1/12$ and the odd subsequence vanishes.
An odd step interchanges them. An even step $h$ with an eventual
constant increment on the even subsequence must have integer increment
$h/12$, by iteration. Thus $12\mid h$. The same example forces the
uniform eventual quasipolynomial period to be a multiple of 12. An
odd period mixes the two different slopes, and a polynomial of degree
one on any even progression has constant step. Conversely, the theorem
gives eventual linear polynomials on residues modulo 12.

Here is the full list of zero factors. Write $t=\lambda_3$, $m=r+s$.
Then $d_p=0$ holds precisely as follows.

| $p+t\bmod 2$ | $(r,s)$ |
| --- | --- |
| 0 | $(0,3),(1,1)$ |
| 1 | $(0,0),(0,6),(1,1),(2,2),(3,0),(6,0)$ |

Indeed let
$$
 D=\frac{(r+1)(s+1)(m+2)}2,\qquad
 A=(1,-1,0)_{r\bmod3},\qquad
 B=\frac{(m+2)\mathbf1_{s\text{ even}}-(s+1)\mathbf1_{m\text{ odd}}}2 ,
$$
indexing the triple from zero. Then
$18d_p=D+8A+9(-1)^{p+t}B$. The dimension is $D$ by the Weyl
formula. For $A$ reduce the exponents $m+2,s+1,0$ modulo three in the
alternant and use $r\equiv s\bmod3$. For $B$ take the alternant
at $(z,1,-1)$ and differentiate numerator and denominator at $z=1$.
The denominator derivative is four. The initial determinant twist
contributes $(-1)^t$ at this evaluation.

We have $|B|\le(m+2)/2$. At $m\ge10$ this gives
$$
 D-9|B|\ \ge\ (m-8)(m+2)/2>8.
$$
For $0\le m\le9$ substitute $0\le r\le m$, $s=m-r$ subject to
$r\equiv s\bmod3$ to get exactly the table. The
[character check](zeros.py) repeats this substitution, testing the
formulas against Jacobi–Trudi through $m=100$. In every unlisted
parity the coefficient is eventually positive.

## Reproduction

Run [cubic.py](cubic.py) with Python 3.8 or later. Its output is
[cubic.txt](cubic.txt). The two finite tables used in the proof are
computed by expanding the ten geometric series. A second calculation
checks every weight through degree 12 using Newton's recursion
$n h_n=\sum_{i=1}^n p_i h_{n-i}$ on the alphabet of cubic monomials.
The [direct raising calculation](raising.py) verifies the same small
multiplicities by exact elimination for the two simple positive roots,
without character extraction. The remaining tests use all 605 shapes for $3\le b\le12$ and all
26,475 steps with $c\ge0$ and $b+c+12\le64$. They check (4), the
parity cutoffs and the size of the last exceptions. The proof for
unbounded weights uses the domain argument in Section 4.
