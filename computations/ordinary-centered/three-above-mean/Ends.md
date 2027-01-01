# The two remaining first rows at three boxes above mean two

Use the notation and hypotheses of
[the restored-cap calculation](CapRestore.md), except
$$
       R=m+3,\qquad \rho=(R-v,v),\qquad v=0,1,\qquad
                   q=R-v+1,\qquad L=m+2=R-1 .
$$
Remove a final zero in the partition.

**Theorem.** These two residual types also give the ordinary Foulkes
comparison. Consequently the hypotheses
$$
                 |\nu|=2m+3,\qquad m\ge48,\qquad N\ge15
$$
suffice without any upper bound on the transverse width.

We give all changes required at the endpoints. The
[terminal-cut exclusion](PlusThree.md#1-a-terminal-cut)
uses only $N\ge15$. Thus the final cut is always $m$, including
at all smaller degree parameters.

## 1. The correction at a large first row

We explain why the correction argument is still valid when $q>L$.
In the pure-site resolution at outer count $s$ and inner degree
$c\ge L$ use the quotient by shear kernels $\mathcal A$ of
[the line calculation](../two-above-mean/LineSlice.md#1-the-projection).
By [the correction argument §2](../hook-classification/Proof.md#2-the-criterion-at-every-gap)
we need only its negative-degree cohomology for the term before
convolving with $G(c,n-s)$. The alternating contribution is
$\sum_{i<0}(-1)^{i+1}H^i(\mathcal A)$.

Apply the projection and take horizontal homology sheaves as
in that line calculation. At $M=s-J\ge2$ positive sites we
have $M+c>R$, hence the cap is automatic. Only the usual
degree remains, with sheaf
$$
          e_M G(J,c-J)\mathcal O(Mc-3-J),\qquad J\le c ,
$$
in total degree $m-J$. Here $e_M$ denotes the uncapped increment.
Since $Mc-3-J\ge c-3$, only sections contribute.
At $M=0$ the type is absent. At $M=1$ the only extra
possibility is $c=L$, $v=0$. Indeed the cap can delete only
the initial $R$-letter row on that single site. Its derivative
was an isomorphism on the row type, so the remaining term has
degree $m+1-J$ and twist $c-3-J$.
There is no subsequent differential on sheaves. In the
horizontal-first calculation a higher differential from the
ordinary degree into this extra vertical degree would require
an increase of just one in vertical degree, whereas an outgoing
map on page $d\ge2$ increases it by $d$.
For a negative total degree the extra term requires $J=c$.
Then its twist is $-3$, so it has no sections and its first
cohomology contributes only in total degree zero.

Thus the correction uses exactly the same negative terms as in
the uncapped calculation. In
[the rectangle sum](../third-width-transfer/Proof.md#52-keeping-both-ends-of-each-string)
we have $\beta=-3$ and every string length
$E\ge(M-1)a-2\ge48$ for $a\ge L$. Thus
$K_{b,a}-K_{a,b}\succeq Y_{b,a}-Y_{a,b}$ as before.
At $s=L$ no usual negative term is possible, so
$P_{L,c}=K_{L,c}$ for $c\ge L$.

## 2. Two costs at the first count

Here $s=L$, so $R=s+1$. Use the
[alternating calculation](Fermion.md). Its positive-shuffle
exclusion needs no change, since even at $q=s+2$ we have
$s+2q-7<3s$. The twist-zero differential in
[the previous supplement §7](CapRestore.md#7-a-late-generator-at-the-first-count)
is an isomorphism on both types here.
In the table of its first-cohomology calculation, at $c=s-1$
the parameter $j$ is zero and the last line is absent.
At $c=s$ we have $j=-1$, and only the term with $c-1$ zero sites
can occur. It has no target in the first-cohomology row and
occurs only at $v=0$. Thus the same formula for the Tor difference
holds through the end of the list. In particular
$$
   C_s=\begin{cases}U_{s-1}&v=0,\\0&v=1,\end{cases}
   \qquad C_{s-1}\preceq U_{s-2}U_{s-1}.
$$
Indeed at $c=s-1$ the target $U_1$ of the surjection from
$U_{s-2}U_{s-3}$ cancels the other source $U_1$ if present.
Use $U_{s-2}U_{s-3}\preceq U_{s-2}U_{s-1}$ by Clebsch–Gordan.
At $c>s$ there is no first cohomology.
At degree $s$ the Hilbert series can have an extra $+C_s$
besides (4) there, which we may ignore for the desired comparison
since it occurs only on the target at $x=0$.

Take $x=a-s$, $y=b-s$, $0\le x<y$ and write $D_h$ as in
[the contracting comparison](MarkedString.md). Use all its
gaps and $x=0$ as justified in §7 of the previous supplement.
At $c\le s-3$ group together $W_c$, its image $J_c$ and the
Koszul image $Q_c$ exactly as in the alternating proof. All
these groups work separately, including the possible first twist
by odd parity at the adjacent gap. The genuine free generators
through degree $s$ work as before.

The part left at $s-2$ is
$(C_{s-2}-J_{s-3})(U_sD_1-D_2)$, which is genuine by the
second syzygy estimate. Here $Q_{s-2}$ multiplies $D_0=0$.
At $s-1,s$ we are left with exactly
$$
          -C_{s-1}D_1+(U_s C_s-Q_{s-1})D_{-1}.
$$
Thus it will suffice to reserve
$$
                   [2][s]^2D_1 .                                           \tag{1}
$$
Indeed the genuine character
$C_{s-1}+(U_s C_s-Q_{s-1})$ is contained in $[2][s]^2$
by the bounds above. All remaining coefficients of $D_1$ have
odd binary indices, so a scalar loss is impossible.
Also $D_1+D_{-1}$ is the hook difference of
[the late-generator identity](../two-above-mean/TwoFirst.md#4-the-late-generator)
and its product with any of these odd-index irreducibles is genuine.

## 3. Obtaining the reserve

Put $Y=U_{s-5}$, $Z=U_{s-6}$. If $v=1$, the two possible
three-box types at $c=s-3$ and exceptional degree $s-2$ are
again $(3)$ and $(2,1)$. Thus the same computation as in
(11) of the previous supplement gives
$$
         L'_{s-3}\succeq [s-5]\big(2[s-4]+[s-6]+[s-8]\big)-[2] .
$$
If $v=0$, only the row $(3)$ occurs. The corresponding estimate is
$$
 \begin{aligned}
 L'_{s-3}&\succeq
  U_{s-4}\bigwedge^3Y+ZY-[2]\bigwedge^2Y-U_{s-1}\bigwedge^3 Z\\
 &= [s-5]\big([s-4]+[s-8]\big) .
 \end{aligned}
$$
Here the middle two terms cancel and use
$[s-3][s-4]-[s][s-7]=[3][4]$.
In either case the binary character contains
$$
            [2]V,\qquad
           V=\begin{cases} U_s+U_{s-2}&s\text{ even},\\
                            U_{s-1}+U_{s+1}&s\text{ odd} .
                    \end{cases}
$$
In fact each irreducible in $[2]V$ occurs at most twice
and lies among the odd indices between $s-3$ and $s+2$.

As in that same supplement the contribution of $[2]V$ is
$$
                    [2]V(U_sD_2-D_3)\succeq V[s]D_2 .
$$

Set $D=x+y$, $T_i=E_{x+i}^D-E_{x-i}^D$ and
$F=G(s-2,D+2)T_1$. The first two common-root expansions give
$$
 \begin{aligned}
     D_1&=G(s-1,D+1)T_1,\qquad [s-1]D_1=[D+2] F,\\
     [s]D_2&=[2]D_1+[2][s+D+2] F+[s]G(s-2,D+2)T_2 .
 \end{aligned}
$$
This uses the same bracket expansion as
[(10) of the previous supplement](CapRestore.md#5-a-reserve-in-the-first-cohomology).
We have $[2]D_1\succeq0$ and the last term is genuine.
At odd $D$ and $x\ge1$ use the symmetric shift theorem on $F$,
with sum of Gaussian indices $s+D\ge53$ and second index
$D+2\ge5$. At $x=0$ or even $D$ with $D\ge3$ the same applies
by multiplying with the genuine exterior factors.

Thus for $D\ge3$, shortening $[s+D+2]$ to $[D+2]$ if $s$ is
even or shortening both lengths of $[2][s+D+2]$ to $D+2$ if
$s$ is odd gives
$$
            [s]D_2\succeq
            \begin{cases}
              [2][s-1]D_1&s\text{ even},\\
              2[s-1]D_1&s\text{ odd}.
            \end{cases}                                                     \tag{2}
$$
Clebsch–Gordan gives $V[2][s-1]\succeq[2][s]^2$ in the first
case and $2V[s-1]\succeq[2][s]^2$ in the second. Again all
surplus factors of $D_1$ have odd indices. Thus we obtain (1).

For $D=1,2$ we have $x=0$. Perform the same shortenings only
after multiplication by $V$, using Clebsch–Gordan. For each
summand $U_l$ of $V$, $s-2\le l\le s+1$, the required interval
of indices of $[D+2]U_l$ is contained in that of $[A]U_l$
for $s+D+1\le A\le s+D+3$ on the matching parity. Indeed the
latter interval starts at most at $D+4$, while the former starts
at least at $s-D-3$. This proves (1) also here and finishes the
first count.

## 4. The second count and its initial omissions

Now $s=R$. Use §§1–3 of [the previous supplement](CapRestore.md).
The omitted term there is again present exactly for
$v\le\min(c+1,M-1)$ at $c=J=s-M$. For $M\ge4$ and $c\ge2$
the centered projection argument applies with no changes, since
the coefficients in its equation (3) are still nonzero generically.
For $M=3$, $c=m$ the row $v=0$ uses
$\sum X_i^m\ne0$ on the sum-zero plane. For $v=1$ use
$(z_1,z_2,z_3)=(0,1,t)$ and $(X_1,X_2,X_3)=(1-t,t,-1)$
in that same equation. The result is
$$
       (1-t)^m(1+t)+t^m(t-2)+(-1)^m(1-2t),
$$
nonzero by the constant coefficient at even $m$ and the linear
coefficient at odd $m$.

For $M=2$ the inclusion or omission at $c=s-2$ affects only
total degrees $-1,0$ in the quotient by shear kernels. Indeed
the kernel has total degree $-1$ and the cokernel has degree
zero, with no higher line cohomology.
For $M=1$ the extra term at $c=s-1$ and $v=0$ has vertical degree
$m+1$, total degree $-1$ before line cohomology, and twist $-3$,
thus again affects only degree zero.
No higher differentials can occur after the vertical calculation
on sheaves since it uses at most two consecutive vertical degrees.
Upon taking cohomology of the line there are only two columns,
so this last calculation also has no differentials.

Consequently the quotient in
[(5) of the previous supplement](CapRestore.md#4-the-degree-zero-quotient)
agrees with $e_3B_3$ at all twists $\ge s$.
It maps by division at large twists onto the truncated module
$(e_3B_3)_{\ge s-1}$ after restricting to degrees $\ge s-1$.
Indeed multiplication on the $M=3$ part at $s-1$ is the full
usual multiplication into degree $s$ by the line calculation.
The other possible part at $s-1$ comes from line cohomology
degree one and maps to zero. Thus the map is onto and its kernel
is concentrated at $s-1$. The quotient has first Tor in degrees
$\le s$. To see this, apply the Tor long exact sequence first
to the truncation of $e_3B_3$ and then to the map just described,
using that any module supported through degree $l$ has its
$j$th Tor supported through degree $l+j$. The discarded degrees
below $s-1$ also satisfy this bound. Hence the generation
argument for $P_s$ and the extra subtraction (7) there are unchanged.

At $c\ge2$ the positive-degree part of the sections calculation
and the restoration from the exceptional row work as in §§2–3
there. For $v=0$ include also the contribution $M=s$, $J=0$
in positive twists
$$
                            B_{s,c}=U_{sc-3},                                \tag{3}
$$
with $e_s=1$. This follows directly from the all-singleton
kernel at positive-site count $s$. There is no twist-zero term.

## 5. The exceptional derivative at $c=1$

Here $M=s-1$ and the omitted term is the only possible initial
positive-site term of degree $R$ on $M$ sites. Its centered
projection vanishes, since in equation (3) of the previous
supplement the elementary factor for $v=0,1$ is affine in $z_i$.
Thus $e_{s-1}=0$. On the affine section row the initial kernel
copy is absent, but an extra cokernel appears. We verify its
cancellation directly on the product of lines.

On the sections row at $c=1$ all sites are singletons, so the
only term uses shear degree $m$. Before taking the transverse
type it is
$$
            \operatorname{Sym}^s T\otimes\bigwedge^m(U^*\otimes T)
$$
for transverse letters $T$. By Cauchy and Pieri, in type $\nu$
it gives $U_{m-2}$, together with $U_m$ only at $v=0$.
Indeed the remaining transverse shapes of size $m$ have
width at most two. Interlacing leaves $(2,1^{m-2})$ in both
cases and $(1^m)$ only when $\nu_1=s+1$.
On the exceptional row the only term uses degree $m-2$ in
shears, one site of degree three, and all other sites singletons.
It has character $U_{m-2}$ by the Koszul calculation on the
second line, as $U_{c-2}=0$ there.

The two-step differential between these rows is nonzero.
Use $T=X\oplus Y$ and the determinant extraction on $m$ letters
of $Y$ as in [the restored coefficient](CapRestore.md#3-detecting-the-restored-copy).
A highest upper-row representative has $m-2$ shear duals with
$y^*$ on $Y$, one singleton in $Y$, the exceptional site in
$Y\otimes\operatorname{Sym}^2 X$, and $s-2$ singletons in $X$.
The exceptional coefficient is $1/(xy)$. All these terms
belong to the full type $\nu$ after taking the determinant and
the residual $\rho$ component, since the height bound used there
still holds.

The first shear of that coefficient has terms $1/y$ and $1/x$.
Use the primitive on the $x$ chart involving $1/x$ and a $y^*$
shear dual, and the primitive on the $y$ chart involving $1/y$
and an $x^*$ shear dual, with opposite signs. Applying the shear
again gives, up to sign, the coproduct from the cubic to a
singleton and two symmetric letters carrying $x^*$ and $y^*$.
Indeed on the $x$ chart the second $y$ term wedges to zero by
symmetry, and the $x$ term cancels the denominator.

Select the output with $m-1$ shear duals on $Y$ carrying $y^*$
and one on $X$ carrying $x^*$. The exceptional $Y$ must then
enter the shear list, so its exterior addition is nonzero.
The residual map on $X$ is up to a nonzero scalar
$$
 \operatorname{Sym}^{s-2}X\otimes\operatorname{Sym}^2 X
                 \longrightarrow\operatorname{Sym}^{s-1}X\otimes X ,
$$
moving one letter from the quadratic into the symmetric singleton
factor. This is nonzero on both types by the two-site strings.
Therefore the differential removes exactly $U_{m-2}$.

The remaining $U_m$ at $v=0$ is precisely the $M=s$ term
of the sections calculation. It persists with its usual action,
which can also be read on the horizontal-first projection in §1.
Thus at all positive twists we have exactly the positive-degree
modules of the previous supplement, allowing now (3).
The previous supplement's reserve (8) still holds, since the
row $(4)$ combines with $\operatorname{Sym}^{m-1}X$ by Pieri
also for $v=0,1$, and the three-cycle bound applies unchanged.

## 6. The initial twist of (3)

For the rest of the second-count argument use the same base-point-free
Koszul proof as before. Only (3) needs separate attention, at $v=0$.
It occurs at height $s-3=m$, with the binary Veronese module
starting at twist one rather than zero. Repeating the
[repeated-root Tor calculation](../mean-two/GeneralRow.md#5-why-the-relations-separate)
on the binary line with initial twist $s-3$ and multiplication
by degree $s$ gives
$$
\begin{array}{c|c}
 \text{internal degree of }\operatorname{Tor}_i&\text{character}\\ \hline
      i+1 & E_i^s[\max(0,s-2-i)]\\
      i+2 & E_{i+1}^s[\max(0,i+3-s)] .
\end{array}
$$
In fact the evaluation kernel is $U_{s-1}\mathcal O(-1)$.
At a fixed internal degree $s-h$ the two terms have total
degrees $h-2,h-1$ respectively. Every lower repeated-root term
has total degree $h-3$ or $h-2$. Thus no differential is possible
from (3) to another such row. A differential into the finite
first cohomology would require a twist at least $1+s-3=s-2$,
greater than its last possible twist $m-1$. No other positive
row lies above (3) below height $s$.

The Tor indices $i\ge s-2$ contribute to the bottom row as
before. This gives $[s]$ in degree $s$ as a generator and
$[2]$ in degree $s+1$ as a relation. In particular generation
through $s$ still holds. Their contribution to the comparison
is $[s]D_0-[2]D_{-1}=[2]C(a,b,s)$, genuine by the
[hook sign theorem](../hook-classification/Proof.md#2-the-criterion-at-every-gap).

## 7. The final pair endpoint

At occupied count $s=m+1+r>R$, $r\ge3$, the line calculation
applies unchanged. The only additional case of the consecutive
comparison is $M=R$, $B=r-1$. Use
[the three-box pairing parameters](ThreePair.md), writing
$k$ for the positive bracket length in this section.
The product signs and the cancellation for $K\ge r-1$ are
unchanged. Otherwise $k\ge1$ and $B\ge h$ for each pair.

For $r\ge4$ the long-length proof still works, since
$k+B=M-(h-2)B+1\le S$ and
$e-t\ge(h-1)B-i-\epsilon>0$ as in that argument.
For $r=3$ we have $B=2$, $h=2$, $i=d=1$, $k=R-1$,
$n=R-1$, $S=R$. After removing $E_i^M$ our pair is
$$
                   [S-1]^2 F-[S+1]V .
$$
Use the same Pascal matching of the weight $\mu$ to
$\mu-\operatorname{sgn}(\mu)S$, splitting zero between $\pm S$.
Here the largest absolute input is $S$ itself, giving two requests
at weight zero. In $[S-1]^2$ retain the two odd lengths
$S+1,S+3$ for even $S$, or $S,S+2$ for odd $S$.

Their weights cover all the requests with shifts at most $S+2$
and the weight-two condition of the matching rule is satisfied
by $[S+1]$. Every leftover weight pair of these two lengths works
by the shift theorem on $F$, and the unselected irreducibles
work directly.

For the shorter lengths, $h\ge3$ as before. At $k\ge d$ the
one-step proof still applies. Indeed $h\ge6$, $B\ge h$ imply
$(h-3)B-3h+3\ge3$, and for $h=5,4,3$ the earlier lower bounds
on $B$ using $R\ge51$ suffice.
At $k<d$ we have $h=r-1=B$, and
$R=h^2+k-r\le h^2-3$ forces $h\ge8$. Choose $u=2,3$ by
parity since $K=B-k\ge i+1$. Then
$$
                  q_2\ge h^2-7h+7 ,
$$
enough for $h\ge12$ since $2q_2\ge h(h-1)$. All remaining
conditions follow as in the earlier two-step proof.

For $8\le h\le11$ the [finite check](ends.py) uses the same
[certificate routine](../all-occupied/ranges.py) and
[fixed-parameter Pascal test](../all-occupied/Proof.md#8-the-160-fixed-parameters)
as in [the two-box supplement](../two-above-mean/TwoPair.md#3-the-finite-certificates).
Only two tuples remain after the one-step and two-step criteria.
They are listed with the starting value of $P$ for the Pascal test:
$$
\begin{array}{c|c}
 (r,B,h,i,d,k,n,S)&P_0\\ \hline
 (9,8,8,1,7,6,60,67)&27\\
 (10,9,9,1,8,7,77,85)&30
\end{array}
$$

Of the 130 parameter tuples, 128 pass the two-step test.
For the two displayed tuples use the Pascal test at $P=D+h\ge P_0$.
For odd $3\le D<P_0-h$, $1\le x<D/2$, the script directly
checks the full pair, the available top term and the exterior
factor $Z_i$ by symmetry and weak increase to the center.
There are $36+45=81$ such products. All coefficients are exact
integers. Packed products use nonnegative arrays and radix
strictly greater than the sum of the first times the maximum
of the second. Reproduce the [output](ends.txt) from this directory
with `python3 -B ends.py | diff -u ends.txt -`.

This exhausts the additional cases. Apply §1 for the correction,
§§2–3 at the first count, §§4–6 at the second, and the usual
line calculation with §7 thereafter. The remaining arguments
of [the main proof](PlusThree.md) and
[the restored-cap calculation](CapRestore.md) now give the claim.
