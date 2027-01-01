# Restoring an omitted positive-site coefficient at the second count

The theorem of [the three-box calculation](PlusThree.md) extends to
$$
          |\nu|=2m+3,\qquad m\ge48,\qquad N\ge15,\qquad
                         \rho_1\le m+1 ,
$$
where $N=\sum_i(\nu_i-2)_+$ and $\rho=\nu-(1^m)$ as there.
Equivalently the upper bound on $N$ can be dropped except for
$\rho=(m+3),(m+2,1)$.

This supplement uses the same notation as that calculation and
[the calculation at the second count](SecondSlice.md). Keep
$R=m+3=|\rho|$, $k=\ell(\rho)=R-N$, $q=\rho_1+1$, and
suppose $2\le k\le4$. We have $q\le m+2$.

## 1. The sections at $s=R$

The two new issues at $s=R$ are an actual loss from the cap on
positive sites when $k=2$, and possible overlap of the two rows
of line cohomology at adjacent or equal total degrees.

Write $M=s-J$ for the number of positive sites after the binary-line
projection in [the calculation of the sections](../two-above-mean/LineSlice.md).
Since $J\le c$, the site cap in the vertical complex there can
only exclude terms in its initial degree, at $c=J$, of the form
$$
          \operatorname{Sym}^{c+1}X\otimes\operatorname{Sym}^{M-1}X          \tag{1}
$$
where $X$ is the transverse alphabet after deleting a determinant.
Thus an exclusion occurs exactly when
$$
        k=2,\qquad \rho=(R-v,v),\qquad 2\le v\le\min(c+1,M-1).              \tag{2}
$$
Here $v\ge2$ follows from the theorem's hypothesis.
The excluded type has multiplicity one.

**The uncapped positive-site kernel projects onto the excluded term.**
Use two transverse letters $X_i,Y_i$ at sites $i=1,\ldots,M$.
A highest vector for the term (1), symmetrized on all sites, is
$$
 f=\sum_{i=1}^M X_i^{c+1-v}
   \sum_{\substack{J'\subseteq[M]\setminus\{i\}\\ |J'|=v}}
   \prod_{j\in J'}(X_iY_j-X_jY_i)
   \prod_{\ell\notin J'\cup\{i\}} X_\ell .
$$
Subtracting the means of both letters on the sites is orthogonal
projection for the monomial factorial pairing. If this projection
of $f$ is nonzero, its inner product with $f$ is positive.
The projection is centered, and its positive-site part belongs
to the uncapped kernel and has the required nonzero coefficient.

We check nonvanishing on the two sum-zero hyperplanes.
Put $Y_i=X_i z_i$ for generic distinct scalars $z_i$.
After removing $\prod X_i$ our polynomial becomes
$$
        \sum_i X_i^c e_v(z_j-z_i:j\ne i),\qquad
                \sum_i X_i=\sum_i X_i z_i=0,                               \tag{3}
$$
where $e_v$ here denotes the elementary function.
Each elementary coefficient is generically nonzero. On this
$(M-2)$-dimensional space the $M$ coordinate linear forms are
in general linear position, since any two columns
$(1,z_i)^\mathsf T$ are independent.
For $M\ge4$, $c\ge3$, their $c$th powers are independent since
$c(M-3)\ge M-1$. Indeed for each coordinate, partition the other
$M-1$ forms into $c$ groups of size at most $M-3$ and take a
product of separating linear functionals on the space of forms,
one per group. The same argument covers $c=2$ since $M=R-2\ge5$.

For $c=1$ we have $v=2$ and the elementary coefficient is
a quadratic polynomial in $z_i$ with leading coefficient $\binom M2$,
by including the zero summand in the alphabet of differences.
It cannot be affine at the distinct $z_i$, proving (3) is nonzero.
For $M=3$ we also have $v=2$. Take $X_i=z_{i+1}-z_{i+2}$ cyclically.
Then (3) is $-X_1 X_2 X_3\sum_i X_i^{c-1}$, nonzero generically
since $c-1=m-1\ge2$.

It follows that the cap removes just one kernel copy and creates
no higher cohomology. Consequently the sections calculation at
$s=R$ gives the same graded multiplicity modules
$$
    e_M B_M,\qquad B_{M,d}=G(J,d-J)U_{Md-3-J},\qquad J=s-M,                 \tag{4}
$$
as in the binary-line proof, except that in (2) one copy omits
its generator in degree $J$. Indeed the smaller kernel at degree
$J$ embeds into the uncapped kernel and the actions on the latter
are exactly those of that proof. Here $M\ge k+1\ge3$ by centered
rank, also $J\ge1$ by the singleton estimate
$2M-R\le\rho_1\le R-2$. The line twists $Md-3-J$ are nonnegative
at $d\ge J$, since $(M-1)J\ge3$ for $M\ge3,J\ge1,M+J=s\ge51$.
All modules (4) are torsion-free for multiplication by a nonzero
element of $U_s$, since on the product of a line and $\mathbf P^J$
it acts by multiplication by a nonzero section.

Thus at total degrees $M-3\ge1$ the cohomology of the occupied
sections complex consists of (4) with the stated omission.
In degree zero it fits in the exact sequence
$$
                 0\to P_s\to H^0\to B'_3\to0,                              \tag{5}
$$
where $B'_3$ denotes the possibly modified $e_3 B_3$.

## 2. The other row

Repeat [the second binary-line calculation](SecondSlice.md#2-a-second-binary-line)
at twist $c$. Write $M=s-c$ and $n=m-c-1=M-4$.
The exceptional-site row requires $n\ge0$ and $c\le q-2$.
In that calculation's sheaf Koszul complex on one binary line,
the resolved term now has a $\rho$ component precisely in case
(2), and its sections are
$$
                   U_{(M-1)c-3}=B_{M,c}.                                   \tag{6}
$$
Indeed its line twist is $(c-1)(n+3)+n$. It contributes at
the last column $u=n$ of the Koszul complex, hence at total
degree $n+1=M-3$ on the original product. For $n=0$ this
is a quotient of the kernel at $u=0$. The remaining groups of
that row consist only of the earlier contribution at $u=0$
from the negative line twists, supported at $3\le c\le m-1$.
These assertions follow by taking the two line cohomologies in the
Koszul resolution exactly as there. The only terms outside its
sections row are in columns $-3,-2$ and sheaf degree one.

The whole exceptional-site row is killed by $U_s$ at this stage,
since the exceptional line twist increases from $-2$ to $-1$.
No differential to the sections row can be nonzero, by naturality
and the injective action of a nonzero linear generator on every
positive-degree module there. In particular all the terms (6)
survive in hypercohomology. At $M\ge4$ these are precisely the
copies absent in §1. We next prove that the graded modules are
actually restored.

## 3. Detecting the restored copy

Fix (2) with $M\ge4$, $c=s-M$, $i=M-3=n+1$.
Use binary letters $x,y$ and enlarge the transverse alphabet to
$X\oplus Y$ with $\dim Y=m$. We test against the highest component
$\mathbf S_\rho X\otimes\det Y$ as in the second line calculation.
On its exceptional row this component can only come from $\nu$,
by the height bound there. Choose the highest binary vector in (6).

At twist $c+1$ define the following coefficient test on the occupied
sections cochain at shear degree $i$.

* Each shear dual is $y^*$ with a $Y$ letter.
* There are $c$ singleton sites with $Y$ letters, multiplied by
  the $c$ distinct binary monomials $x^{c-j}y^j$, $0\le j<c$.
* One exceptional site uses $c+1$ letters of $X$ and no binary letter.
  The other $M-1$ sites use one $X$ letter and $x^c$ each.
* Alternate all $m=i+c$ letters of $Y$ and project the remaining
  transverse factors to the $\rho$ copy in (1).

These projections kill every boundary. In fact only differentiation
into a positive power of $y$ could contribute, so the affected site
must be among the displayed $Y$ singletons. Both its $Y$ letter
and the new shear's $Y$ letter would have been in the original
site, where they are symmetric. Alternation kills them. The test
also vanishes on the $x^s$ image of every sections cochain at twist
$c$, since such a cochain has no site of degree $c+1$ in the
transverse letters.

We show that the $x^s$ image of the chosen class passes this test.
Represent the class by the Čech complex of the two usual affine
charts on each binary line, using the tensor product of their
two-term complexes. Before applying $x^s$ the class in the upper
row has a representative $g$ of Čech degree one, shear degree
$i-1$. Its components have the following form.

* The exceptional site has the same $c+1$ transverse $X$ letters
  and one more $Y$ letter, with binary cocycle $1/(xy)$ of twist
  $-2$ on that site.
* The remaining sites have the indicated singleton letters with
  one less power of $x$ apiece. The $i-1$ shear duals are $y^*$
  with $Y$ letters.

Use the determinant of the $Y$ letters, symmetry of sites and
the $\rho$ copy in (1). This represents a nonzero top vector
because at $u=n$ the resolved quotient on the binary line is
obtained by evaluating the $U_{c-1}$ factors at the root, with
a line polynomial of degree $n$ from the shear duals. The indicated
vectors $x^{c-1}$ and $y^*$ evaluate jointly nontrivially at the
binary form $y$.

Write $\partial$ for the shear differential. Lift $g$ to a total
cocycle by adding a Čech degree-zero cochain $h$ with
$\delta h=\pm\partial g$ and $\partial h=0$, where $\delta$
is the Čech differential. Such a lift exists by §2. Explicitly
$\partial g$ is a Čech boundary and the only remaining obstruction
in sections cohomology is the vanishing differential of §2.
We may project the lift to the same full transverse type. Indeed
$g$ already has that type even in the Čech complex. Its singleton
factors are global sections, so their symmetric product still has
height at most $c$ by Cauchy. The exceptional site adds at most
one and the $i-1$ shear duals add at most $i-1$, giving the
height bound $c+i=m$ used in the determinant extraction.
In the component where the exceptional $Y$ enters a $y^*$ shear
dual, $\partial g$ has exceptional coefficient $y/(xy)=1/x$.
Thus $h$ there uses $\pm1/x$ on the $x$ chart and zero on the
$y$ chart. This component is forced, since its exceptional line
has twist $-1$ and no global section.

After multiplying by $x^s$, the cocycle $x^s g$ has exceptional
coefficient $1/y$. Remove it by a Čech primitive supported on
the exceptional $y$ chart. Its shear derivative contributes
nothing on the product of $x$ charts, so the resulting sections
cocycle there is $x^s h$. The tested coefficient is therefore
nonzero. Indeed the factor $1/x$ has become a constant, while
the $Y$ alternation carries the exceptional letter into the shear
list by exterior multiplication, a nonzero scalar on the indicated
determinant. It does not change the $X$ component in (1).

At twist $c+1$ the entire hypercohomology in degree $i$ comes
from sections. This follows from §2 since the top contribution
at this new twist would have degree $i-1$, and for $i=1$ the
twist $c+1=m$ has no exceptional contribution at all.
The same is true at every larger twist. Thus the test detects
the product in (4) itself.

To see the graded module assertion, take the map sending an
element at $c$ to its multiplication from $U_s$ into
$e_M B_{M,c+1}$. Its image consists of maps $v\mapsto b_v$
satisfying $v b_w=w b_v$ in $e_M B_{M,c+2}$. Such maps identify
with $e_M B_{M,c}$, by dividing locally by sections nonvanishing
at a point on $\mathbf P^1\times\mathbf P^J$ and gluing.
Indeed $U_s$ generates the pullback line bundle and (4) uses all
sections. The element detected above is outside the span of the
ordinary starting copies at degree $c$. Since a single irreducible
$B_{M,c}$ was missing, the image is now the entire $e_M B_{M,c}$.

More generally divide after any sufficiently high power of a
linear generator to define a module map from each positive
hypercohomology group to the sections module (4). The same local
division applies, with independence of the power and generator
by commutativity. The target is zero below $J$ because its second
line-bundle degree is then negative. This map is injective on the
ordinary sections cohomology and is now onto. By §2 its kernel
therefore occurs only at height one, at twists $3\le c\le m-1$.
Denote the kernel by $C$. It embeds in the exceptional row and
is killed by $U_s$. The extension at height one splits as graded
modules since $B_4$ starts in degree $m-1$ and $C$ stops there.
Indeed choose an equivariant splitting in that degree, after which
all products land where the quotient map is an isomorphism.
This argument also applies at $k=3,4$ with no omitted copies.

## 4. The degree-zero quotient

The base-point-free Koszul argument of
[the second count](SecondSlice.md#3-koszul-interaction) now applies
to the full hypercohomology. In particular the same separation
from $C$ holds because it stops at $m-1$. The only modification is
the quotient $B'_3$ in (5). For the unmodified $B_3$, all
generators have degree $m$ by formula (9) of
[the occupied calculation](../mean-two/GeneralRow.md#5-why-the-relations-separate),
as $b_1=m-3>0$.

The modified module $B'_3$ can be generated through $m+1$
since only degree $m$ changes. In particular its first Tor is
supported through degree $s$: the full $B_3$ has this property
by (9) there and the quotient by $B'_3$ is concentrated in degree
$m$ with its second Tor in degree $m+2$. Thus (5) again gives
generation of $P_s$ through degree $s$.

When $k=3,4$ there is no $B_3$. Take $k=2$ and write
$\rho=(R-v,v)$, $v\ge2$.
When $v\ge5$ nothing is omitted at $M=3$ and the generators
of $e_3B_3$ at degree $m$ can again be subtracted from the
genuine free remainder. Indeed none of the positive rows can
contribute to bottom generators that early: the repeated-root
contributions start at $s-2=m+1$ or later, and a contribution
from $C$ at $m$ would require $C_{m-2}$ with exceptional degree
$m$, whereas $q=m+4-v<m$.

Suppose $2\le v\le4$. We will allow the **entire** cost of the
generators of $e_3B_3$ without relying on the free remainder.
At twists $\ge s$ the quotient in (5) agrees with this full
module. Thus the calculation of (10)–(11) of the occupied argument
gives the genuine free remainder, the usual repeated-root terms
for $M>2$, the second syzygy terms of $C$ as in
[(1) of the second count](SecondSlice.md), and one extra subtraction
$$
                         - e_3 U_{2m-3}G(s,c-m) .                           \tag{7}
$$

## 5. A reserve in the first cohomology

Claim that at $2\le v\le4$,
$$
                       C_{m-2}\succeq e_3[2][6]U_{2m-3}.                   \tag{8}
$$
At $c=m-2$ the parameter $n$ of §2 is one. Therefore the
earlier contribution to $C$ is the cokernel of the map from
column $-3$ to $-2$ on the first cohomology row of the binary
line Koszul resolution. This map is injective and that cokernel
maps isomorphically onto the degree-zero kernel on the sections
row, since the resolved sheaf has degree one in the complex.
These assertions hold before tensoring with $\operatorname{Sym}^{c+1}X$.
The remaining $X$ degree is four. Retain the row $(4)$, which
combines with $\operatorname{Sym}^{m-1}X$ to give $\rho$ by Pieri.
This supplies the genuine character
$$
          U_{m-3}\bigwedge^3 U_{m-4}
                         -[2]\bigwedge^4 U_{m-4} .                         \tag{9}
$$
In fact $-2$ contributes one symmetric singleton and three
exterior slots with line cohomology dimension one, while $-3$
contributes four exterior slots with line cohomology $U_1$.

The first term of (9) has highest index $4m-21$.
We want all indices $2m-3+2j$ for $-3\le j\le3$.
Their distances in steps of two from the top are
$l=m-9-j$, with $m-12\le l\le m-6$.
Use the elementary partition counts $P_j,F_j$ from
[the Gaussian comparison](MarkedString.md#3-two-smaller-indices).

At distance $l$ the multiplicity in the first term is $P_3(l)$.
Indeed $\bigwedge^3 U_{m-4}=G(3,m-6)$, and in the normalized
weight difference all numerator powers exceed $l$, while
the weight subtraction cancels the denominator from $U_{m-3}$.
The second term costs at most $F_4(l-3)+F_4(l-4)$ since
$\bigwedge^4U_{m-4}=G(4,m-7)$ and the top difference is six.
The same counts as in the cited calculation give
$$
  P_3(l)-F_4(l-3)-F_4(l-4)
    \ge \frac{(l+3)^2}{24}-3
    \ge \frac{(m-9)^2}{24}-3 .
$$
Here $F_4(z)\le(z+6)^2/48+1$ follows from its expression there.
Also $e_3\le (R-2v)/3+1$ since the invariants of the standard
two-dimensional representation of the permutations of three letters
in type $\rho$ are fixed by a three-cycle. That element has
eigenvalues the two primitive cube roots and only one residue class
of exponents survives in $\operatorname{Sym}^{R-2v}$.
Hence the displayed lower bound is at least $2e_3$ for $m\ge48$.
Each of the irreducibles in $[2][6]U_{2m-3}$ has multiplicity at
most two and lies among the tested indices. This proves (8).

We now compare (7) in the only case requiring this reserve,
namely $1\le x=a-s<y=b-s$ with $D=x+y$ odd.
Use $D_h$ from the binary comparison. We have
$$
                         [s][6]D_4\succeq D_3 .                            \tag{10}
$$
To see this use the common-root formula
$$
          D_h=\sum_{i=1}^h G(s-i,D+h)G(i,h-i)T_i,\qquad
           T_i=E_{x+i}^D-E_{x-i}^D .
$$
For $i\le3$ the product $[s-i+1][i+1]$ is contained in $[s][6]$.
On both Gaussian factors of the $D_4$ term apply the identity
$$
             [n+1]G(n,p+1)=G(n,p)+[n+p+2]G(n-1,p+1).
$$
This follows by bracket cancellation. The first summands together
give the $D_3$ term. All remainders and the $i=4$ term are genuine
by the [shift theorem](../folded-products/Proof.md#1-claims) on
the long Gaussian with $T_i$, since its first index is at least
$s-4$, its second at least $D+3$, and their sum at least $s+D$.
As usual telescope $T_i$ when $i\le x$.

At $h=5,v=2$ the [contracting comparison](MarkedString.md) gives
$$
                  [2](U_s D_4-D_5)\succeq [s]D_4 .
$$
Thus (8) and (10) pay the entire cost $e_3 U_{2m-3}D_3$ from
(7) using only the second syzygy at $m-2$. All its remaining
coefficients work by the second syzygy comparison.

## 6. Consecutive twists through $M=R-1$

The [three-box pair estimate](ThreePair.md) still applies with
$M=R-1$, so $B=r$. We give the changes, using $k$ in the
notation of the pair estimate only in this section.
The product shifts and cancellation do not change, and the
long-length comparison now uses $k\ge B-r+2=2$ and $B\ge h+1$.
Here $k+B\le S$ suffices in place of $k+B<S$: equality only
arises at $h=2,i=1,B=3$, and all assigned weights still have
absolute value at most $S-1$, so no overlap is introduced.
The endpoint $h=2$ with $k=B-1$ requires $R=3B-4$ when $r=3$,
impossible here. At $r\ge5$, $h=2$ implies $k\ge3B-r+2>B$.

In the shorter-length range with $k\ge d$ use exactly the same
one-step inequalities. At $h\ge6$ the lower bounds are sufficient
since $(h-3)(h+1)-3h+3=h(h-5)\ge6$.
At $h=5$ we have $R\le6B-1$, hence $B\ge9$. The $h=4,3$
bounds work unchanged, using $R\ge51$.

If $k<d$ then again $h=r-1$, now $B=h+1$.
We have $R=hB+k-r\le h^2+h-3$ since $k\le h-2$.
Thus $h\ge7$. As $K=B-k\ge i+2$, use $u=3,4$ by parity.
This gives
$$
                          q_2\ge h^2-6h+4 .
$$
Hence $u q_2\ge h(h-1)$ for $h\ge8$.

At $h=7$ and $i\ge2$ we have $q_2\ge14$ by the term $3i$ in
its formula. At $i=1$ the choices
$$
\begin{array}{c|rrrr}
       k&2&3&4&5\\ \hline
       u&4&5&4&3\\
       q_2&11&11&13&15
\end{array}
$$
work directly. All other two-step conditions follow as there.

## 7. A late generator at the first count

For the first count $s=m+2$ the
[alternating calculation](Fermion.md) works with $k\ge2$,
$q\le s$. At twist zero we now check the differential between
the two transverse possibilities rather than excluding them by
length. It is
$$
  U_1\otimes\operatorname{Sym}^{s-1}X\otimes\operatorname{Sym}^2 X
       \longrightarrow U^*\otimes\operatorname{Sym}^s X\otimes X .
$$
On the binary factor the nonzero map comes from
$H^1(\mathcal O(-3))\to U^*\otimes H^1(\mathcal O(-2))$.
On the remaining factors split one letter off the quadratic and
multiply the other with the singletons. Its only kernel type is
$(s-1,2)$ by Pieri and the two-slot strings.

At positive twists the argument there is unchanged, with
$C_c=0$ at $c>s-2$ and $W_c=0$ at $c>s-3$ in its notation.
In particular $U_{s-1}W_c-J_c$ and $U_sJ_c-Q_c$ multiply
$D_{h-1}$ and $D_{h-2}$ at $h=s-c\ge3$. At $h-2=1$ use odd
parity to exclude any possible scalar loss at adjacent gap.

Consequently the only new issue is $\rho=(s-1,2)$.
The twist-zero kernel just computed gives exactly one extra
free generator $U_1$ in degree $s+1$ by the same spectral sequence.
Indeed its only possible intermediate target on page $s$ in the
first-cohomology row is zero in twist $s$. We give the reserve
needed to compare its contribution $U_1D_{-1}$, and include
$x=0$ and even gaps in the argument since this generator is late.

Use $L'_c$ from §5 of that alternating proof. At $c=s-3$, $j=2$,
the exceptional degree $s-2$ leaves transverse types $(3)$ and
$(2,1)$ by Pieri. Thus, with $Y=U_{s-5}$ and $Z=U_{s-6}$ as
binary representations,
$$
\begin{aligned}
 L'_{s-3}\succeq{}&
 U_{s-4}Y\bigwedge^2Y+2ZY
       -[2]\big(2\bigwedge^2Y+\operatorname{Sym}^2Y\big)
       -U_{s-1}Z\bigwedge^2 Z .
\end{aligned}
$$
Indeed the first two terms come from the two sources in (2) of
that proof. The sum of the two exterior Cauchy factors on three
singletons is $\bigwedge^3Y+\mathbf S_{(2,1)}Y=Y\bigwedge^2Y$.
The ordinary double with one singleton gives both types. Subtract
the target of its surjection (2) and then bound the incoming image
by $U_{s-1} W_{s-4}$, using those same three-singleton types with $Z$.
The right hand side simplifies to
$$
      [s-5]\big(2[s-4]+[s-6]+[s-8]\big)-[2]\succeq[2]^3 .                   \tag{11}
$$
For the equality use
$[s-3][s-4]-[s][s-7]=[3][4]$,
$[s-7][s-4]-[s-5][s-6]=-[2]$ and
$[s-5][s-2]-[s-4][s-3]=-[2]$.
The inequality follows directly from Clebsch–Gordan.

Here the [contracting comparison](MarkedString.md) also holds at
$x=0$ and every even gap for $1\le v<h$. For completeness take
the graded module map over $\operatorname{Sym}U_s$ given by
the highest inclusion
$$
           U_{s+v-1}\otimes G(s,r-1)\longrightarrow
                                U_{v-1}\otimes G(s,r).
$$
At $r=v$ its adjoint is injective. In symmetric tensors it
multiplies one of the $v$ factors of degree $s$ into the distinguished
factor of degree $v-1$. Vanishing means divisibility by the bracket
of these two binary points. By symmetry all $v$ brackets with the
distinguished factor divide the input, impossible by degree unless
it is zero. The dimensions agree at $r=v$, so the map is onto
there and above. Its kernel is generated through $v+1$.
Indeed the cokernel is supported below $v$, so its second Tor
is supported through $v+1$, and the displayed free presentation
is minimal. At degrees $r=x+h,y+h$ the characters of this kernel
give precisely the comparison in (1) of that proof. Apply
multiplication when $x=0$, and the
[quotient transfer](../even-gap-transfer/Proof.md#3-one-map-at-all-twists)
to the kernel regraded by moving degree $h$ to degree $s$
when the gap is even.

Consequently (11) contributes at least
$$
       [2]^3(U_sD_2-D_3)\succeq [2]^2[s]D_2\succeq[2]D_1 .
$$
The first bound uses the contracting comparison at $v=2,h=3$.
For the second repeat (10) at indices $2,1$ in place of $4,3$,
using $[s][2]$ in place of $[s][6]$ and keeping one factor $[2]$.
The only smaller Gaussian with an exterior subtraction occurs at
$D=3$, $x=1$, where $[2]T_1=[2](U_2-U_0)$ is genuine.
At $x=0$ there is no subtraction, and at even gaps $T_i$ is
genuine by symplectic exterior multiplication.
All other syzygies work by the same contracting comparison or
the scalar-syzygy comparison, now at all gaps.

Finally $D_1+D_{-1}=C(a,b,s-1)$ in the
[hook notation](../hook-classification/Proof.md#2-the-criterion-at-every-gap)
by [the late-generator identity](../two-above-mean/TwoFirst.md#4-the-late-generator).
Its product with $[2]$ is genuine. This pays for the extra
generator, completing the first count.

## 8. Conclusion

Use the same terminal-cut exclusion as in
[the three-box argument](PlusThree.md#1-a-terminal-cut).
At $q=m+2$ the correction criterion still applies as in
[the one-box supplement](../one-above-mean/PlusOne.md#1-internal-cuts-and-the-correction).
Indeed $c\ge a\ge q$ excludes a positive first cut and makes the
centered cap automatic. For each start $M\ge3$ and $J\le c$
the twist $Mc-3-J$ is nonnegative and the correction string
length is at least $(M-1)a-2$, excluding all exceptions.
The first count therefore uses §7.

At $s=R$ use §§1–5 in place of the second count. At $s>R$
the [line calculation](../two-above-mean/LineSlice.md) is unchanged. At each
$s\ge R$ the occupied module is generated by degree $s$, so
only $1\le x<y$ at odd gap needs a comparison by twists.
Nonzero increments have $M\le R-1$ by the singleton estimate,
so §6 covers the extra endpoint. The additional cost at the
second count is paid by §5. All genuine free terms work exactly
as before, since $|\nu|$ is odd. This proves the supplement. $\square$
