# Two exceptional binary sites at once

In [the expanded comparison](../growing-above-mean/Expanded.md) one may replace the
hypotheses by
$$
    d\ge3,\quad m\ge48,\quad q\ge2D+16,\quad k\ge2D,
      \quad N+C\ge5D,\quad m\ge5D-1,
$$
where $C=N-q+2$ and $D=d$ for odd $d$, $D=d+2$ for even $d$.
In particular this reaches widths strictly below $3D-1$
when $D$ is large.

The proof filters a complex by its largest individual site degree
and the number of sites attaining that degree. A group of two
exceptional sites can contribute independently or by a symmetric
or exterior square. We include the homological details because
in general the two cohomology rows need not split.

## 1. Counts and supports

For the character calculation allow $d\ge2,m\ge46$ with the
displayed hypotheses using $d$ for $D$, except that the
bound $m\ge5D-1$ is only needed in the final comparison
of consecutive pairs. The condition $N+C\ge5d$ gives
$N\ge(7d+14)/2$, $f\ge 5d/2+7$. Thus the terminal-cut,
residual-rank and shift arguments of
[the expanded proof §1](../growing-above-mean/Expanded.md#1-residual-heights-and-exceptional-sites)
apply unchanged. In particular $q\le m-d+2$, $N\le m$.

Take $s=m+1+r\le R=m+d$, with $r\ge1$.
Write $t=R-s$. Use §§1–2 of [the exceptional-site proof](../growing-above-mean/Exceptional.md),
including the sharper bound of the expanded calculation.
At positive twist $c$, filter a line cohomology row with $z>0$
exceptional sites by total degree on them. Its graded shear
cohomology is concentrated at shear degree zero. The other factor
is the occupied sections kernel on the $s-z$ ordinary sites.

We have
$$
          q\le 2c+2d-r-(z-1)(c-1).
$$
Thus $c\ge9$. If $z\ge3$ then $q\le2d-r+2$, impossible.
These estimates use symmetry only on the ordinary sites.
They hold also if some exceptional sites are distinguished
and their transverse degrees frozen, with their shears omitted.
Indeed the graded calculation already omits those shears.

Denote the graded complex on the product of lines, taking
derived sections, by $\mathcal K$. Concretely one can use
the product Čech complex with its ordinary site permutation
signs and the occupied shear differential. Its grading variable
is $c$ and its ring is $\mathcal R_s=\operatorname{Sym} U_s$.
The argument at zero in [the expanded proof](../growing-above-mean/Expanded.md)
still gives vanishing, and negative twists have heights at least
$s$. At positive twists the sections complex gives $P_s$ in
degree zero and the repeated-root modules
$e_M B_M$ in degrees $M-r-1\ge d+1$. A nonzero term with $z=2$
requires $c\le t$, hence $d\ge11$.
Therefore the exceptional rows cannot have differentials into
the positive sections terms. They give the cohomology at heights
one and two, supported through twist $q-2$.

Write $\mathcal U=\tau_{[1,2]}\mathcal K$, using cohomological
truncation. In particular this keeps both exceptional rows
and any extension between them.

## 2. Which Tor terms are needed

For a graded complex $V$ over $\mathcal R_s$, put
$$
   T^i V= H^i(V\otimes^{\mathbf L}_{\mathcal R_s}\mathbb C),\qquad
   B(V)=\sum_{i\ge0}(-1)^i T^i V ,
$$
recording internal degree by a variable $w$.
Equivalently tensor $V$ with the residue-field Koszul complex
in columns $-j$. The cohomology-first page has terms
$\operatorname{Tor}_j H^l(V)$ in total degree $l-j$.

In (6) of [the main proof](../growing-above-mean/Arbitrary.md#3-the-additional-cohomology)
replace (5) as a numerator by $B(\mathcal U)$. We justify this
rule including any possible differential between heights two
and one. As usual, $w^g$ as numerator means $G(s,c-g)$ at twist $c$.

The full $T^i\mathcal K$ vanish by the base-point-free Koszul
argument. Hence for $V=\tau_{\ge1}\mathcal K$ we have
$T^i V=T^{i+1}P_s$.
Use the triangle
$$
                \mathcal U\longrightarrow V
                       \longrightarrow W=\tau_{\ge3}\mathcal K .
$$
For $i<0$ the low rows of $W$ give the repeated-root terms
unchanged. In fact the strict sign test in
[the occupied calculation §5](../mean-two/GeneralRow.md#5-why-the-relations-separate)
precludes maps between them. Higher rows at heights $\ge s$
can contribute only in degrees $\ge-1$ and cannot hit
a repeated-root term of negative total degree.

At total degree $i$ the repeated-root terms have internal degrees
at least $m-i$, since $J+M-r-1=m$. In contrast $T^{i+1}\mathcal U$
is supported through $q-2+2-(i+1)=q-1-i$. Thus no connecting map
from a repeated-root term is possible.
Any surviving high-row contribution to $T^{-1}V$ is a genuine
remainder in generator degrees at most $s$ as before.
In particular even a map from such a row to $T^0\mathcal U$
would only decrease that remainder. The extra generators
from $T^{-1}\mathcal U$ have degrees at most $q+1\le s$.

Consequently the extra Hilbert numerator of $P_s$ is
$-\sum_{i<0}(-1)^i T^i\mathcal U$.
The full alternating sum, divided by the graded ring denominator,
equals the Euler character of $\mathcal U$, which vanishes at
$c\ge s$. This proves the asserted replacement by $B(\mathcal U)$.

We use a simple rule for filtrations. For a triangle
$A\to V\to C$ one has
$$
       B(V)=B(A)+B(C)-
                  \operatorname{im}(T^{-1}C\longrightarrow T^0 A).          \tag{1}
$$
In particular degree separation suffices for additivity.

## 3. Filtering by the largest site degree

Let $\mathcal K_{\le p}$ denote the same complex with transverse
degrees at most $p$ at all sites. This is a subcomplex, since the
shear differential decreases degrees and multilinear binary
multiplication preserves them. For $1\le c\le p-1$ its sections
row is unchanged from the full complex. The calculations in §1
of the line cohomology rows still apply in this range, since
only exceptional degrees can be removed by the cap. In particular
the low positive cohomology vanishes at $c=p-1$.

Use the complex
$$
         \mathcal U_p=\tau_{[1,2]}
              \big((\mathcal K_{\le p})_{1\le c\le p-2}\big).
$$
Here internal truncation means the submodule in degrees at
least one modulo degrees above the stated endpoint.
Then $\mathcal U_q$ represents $\mathcal U$, by Pieri and the
support in §1. The early $\mathcal U_p$ are zero.
There are triangles
$$
         \mathcal U_{p-1}\longrightarrow\mathcal U_p
              \longrightarrow \mathcal Q_p,\qquad
 \mathcal Q_p=\left(\mathcal K_{\le p}/\mathcal K_{\le p-1}
                                  \right)_{1\le c\le p-2}.                    \tag{2}
$$
Indeed use the same internal range on both caps. After truncation
to cohomology degrees one and two, dropping the last internal
degree $p-2$ on the smaller cap is a quasi-isomorphism.
On the common range the inclusion identifies cohomology at zero
and in degrees at least three, by §1. Its cone therefore agrees
with the cone on the displayed truncations, by the cohomology
exact sequence or the two truncation triangles.

Filter $\mathcal Q_p$ by increasing number $j$ of sites at
degree $p$. On the associated graded all $j$ are frozen and
exceptional. The layer has terms, up to taking the transverse
type and site invariants,
$$
         H^1(\mathcal O(c-p))^{\otimes j}
             \otimes(\operatorname{Sym}^p X)^{\otimes j}
             \otimes(\mathcal K'_{\le p-1})_c ,                             \tag{3}
$$
where the first two factors together sit in cohomology degree
$j$ and $\mathcal K'$ is the ordinary complex on $s-j$ sites.
The permutation action on the first factor includes the sign.
The identification uses the tensor product Čech complex,
since at the frozen sites only first cohomology occurs.
It is compatible with $\mathcal R_s$ by the pure-power action,
multiplying by $\xi$ at each frozen site and by $\xi^{s-j}$
on the remaining complex. By §1 the layers at $j\ge3$ are
acyclic, and only sheaf cohomology degrees zero through $2-j$
can contribute on the remaining sites.

In detail, for an ordinary transverse type compatible with the
frozen slots one may first hold them distinguished and use
Pieri, then take the required permutation character.
With any further exceptional sites, filter by their total
degree. The regular sections calculation in §1 applies to the
full set of frozen and exceptional sites. Its final ordinary
sites have unrestricted sections because their cap is at least
$c$. These arguments also apply to layers with frozen slots of
distinct degrees, whenever all their twists are at most $-2$.

## 4. The ordinary complex with one site frozen

Here $j=1$ in (3), and we write $V'$ for the remaining complex
at positive twists, with cap $p-1$, on a compatible transverse
type. Work through internal degree $p-2$ over $\mathcal R_{s-1}$.
In this range
$$
 H^0(V')=P',\qquad H^1(V')=C',\qquad
                   H^i(V')=0\quad(i\ne0,1)
$$
by §3. Further, $T^i V'=0$ at $i<0$.
Indeed extend to all twists with the cap unchanged.
The full complex has zero $T^i$ by base-point freeness, whereas
its quotient in nonpositive twists has cohomology in heights
at least $s-1$ and therefore $T^i$ only at $i\ge-1$.
The same argument applies with any number of ordinary sites,
using the corresponding ring.

Use a minimal graded free complex for $V'$ through degree $p-2$.
Only cochain degrees zero and one occur, with generators
$T^0V'$ and $T^1V'$.
For clarity, this operation is valid also with a finite internal
cutoff. Work with free shifts modulo the degrees past the cutoff.
One can construct a free complex mapping to the given one by
successively killing the cohomology of the cone in increasing
internal degree. At each degree choose cycle representatives of
a basis of the remaining cohomology of the cone. They prescribe
the new free generators, their differentials into earlier
generators and their images. This is a quasi-isomorphism after
the last step and the differentials have no constant entries.
The generator spaces are therefore obtained by tensoring with
the residue-field Koszul complex in the same range.

One may construct the free models equivariantly for the binary
diagonal torus, using the two coordinate charts. This suffices
for computing characters. The Tor groups of the original complexes
and maps between them carry the full binary action by functoriality
of cohomology, or by common refinements after coordinate change.
We specify below why any remainders are genuine for that action.

By the triangle from $P'$ to $V'$ with quotient $C'$ in
degree one, the alternating generator character is
$$
   T^0V'-T^1V'=F'
       +\operatorname{Tor}_1 C'-\operatorname{Tor}_0 C',                     \tag{4}
$$
where $F'$ is a quotient of the minimal generators of $P'$
by the image of the connecting map from $\operatorname{Tor}_2 C'$.
Thus it is genuine. Here and below the Tor groups involving $C'$
use the ordinary ring $\mathcal R_{s-1}$.

The last two terms of (4) are calculated by
[the exceptional-site presentation](../growing-above-mean/Exceptional.md#3-freeness-in-the-range-of-2).
In fact $C'$ is filtered by its one remaining exceptional degree
$p'<p$. After removing that site, the ordinary complex in
twists $1\le c\le p'-2$ has only its zeroth cohomology, since
a third exceptional site is impossible by §1. Its regular
sections kernel is therefore free in this range by the same
argument with $T^i$ at $i<0$. Consequently (4) is the sum
of free terms $F'_g w^g$ and terms
$$
           A_g\big([s-1+v']w^{g+1}-[v']w^g\big),
                  \qquad v'=p'-g-1\ge1,                                   \tag{5}
$$
with genuine factors. Indeed the ordinary single-site presentation
applies to each layer, and its Tor difference adds across the
filtration. No term of (5) exceeds internal degree $p'-1\le p-2$.

## 5. The contribution with a single site of largest degree

Apply (3) to the free model in §4. The substitution is exact on
internal components, hence preserves quasi-isomorphisms.
Each ordinary free summand at shift $g$ becomes the module
$M_v$ of the [one-line presentation](../growing-above-mean/Exceptional.md#4-a-presentation-on-the-exceptional-line)
at shift $g$ and $v=p-g-1$, raised one cohomological degree.
Its ordinary first and zeroth Tor over $\mathcal R_s$ thus give
the substitution in (4)
$$
            w^g\longmapsto [s+v]w^{g+1}-[v]w^g .                             \tag{6}
$$
Indeed cochains previously in degree zero enter degrees one and
zero for zeroth and first Tor respectively. Cochains previously
in degree one enter degrees two and one, with opposite signs.

The higher Tor of each summand begins in internal degree
$g+v+1=p$. Thus through degree $p-1$ the substitution gives
exactly $B$ of this layer. The total-degree minus one groups
vanish through degree $p-1$. At internal degrees $\ge p$ no
strictly positive total-degree group survives, since an ordinary
Tor index at least two is required. At degree zero in cohomology
the support ends at internal degree $p$: this follows directly
from (3) since its top height is two and it ends internally at
$p-2$. Thus the only possible addition to (6) is genuine in
degree $p$, being the actual $T^0$ there. These assertions follow
also by filtering the two-term model by its cochain degrees.

As a contribution to the Hilbert formula at $c\ge s$, (6)
sends an ordinary term $G(s-1,c-g)$ to
$$
                   [c-p+1]\,G(s-1,c-g).                                   \tag{7}
$$
This is the identity
$[s+v]G(s,n-1)-[v]G(s,n)=[n-v]G(s-1,n)$ with $n=c-g$.
In particular (5) gives
$$
                A_g[c-p+1][c-p'+1]G(s-2,c-g),\qquad p'<p .                 \tag{8}
$$
The order in (8) reflects the filtration by largest degree.
Every contributing $g$ is at least nine. For $F'_g$ use its
origin in $P'_g$ and adjoin the frozen site. For $A_g$ use
the ordinary sections at $g$ and adjoin both frozen sites.
The bound in §1 applies since the respective sites have
twist at most $-2$.

## 6. Two sites tied at the largest degree

Now $j=2$ in (3). The remaining complex again has no
cohomology except its sections kernel through degree $p-2$.
As above use free generators with genuine coefficients in
degrees $9\le g\le p-2$ and take the symmetric or alternating
part on the transverse data of the two frozen sites.
For each such summand set $v=p-g-1$ and $n=c-g$.
On $\mathbf P^1\times\mathbf P^1$ use the graded complex
$$
  R\Gamma\big(\mathcal O(n-v-1,n-v-1)\big)
                     \otimes G(s-2,n),\qquad n\ge0.                         \tag{9}
$$
Take the matching symmetric or alternating part under exchange
of the lines. The action includes the cohomological sign.
In heights two and zero (9) has its two nonzero ranges,
respectively $0\le n\le v-1$ and $n\ge v+1$.

The complex needed for (3) is (9) truncated to the first
internal range. For $v=1$ the symmetric choice there is
zero since the two first line cohomologies have dimension one
and acquire the sign on exchange. Discard this choice entirely.
In every other case the second range begins only at $n\ge3$,
since for $v=1,n=2$ the sections are symmetric.

Compute $T^i$ of the full (9) by applying Koszul first on
the surface. The ring acts by the surjective bundle map
$$
 U_s\mathcal O\longrightarrow U_{s-2}\mathcal O(1,1)
$$
of evaluation at both line quotients. It is the composition
of the maps for one site at a time from the one-line presentation.
Thus its kernel $K$ has a filtration with factors
$\mathcal O(-s,0)$ and $\mathcal O(1,1-s)$.
The sheaf Koszul homology is
$$
            \bigwedge^i K\otimes\mathcal O(-v-1,-v-1)
$$
at internal degree $n=i$ and column $-i$, $0\le i\le2$,
by locally splitting the map. Its sheaf cohomology is only
in degree two. Indeed in the filtration all twists are negative,
allowing $-1$ where there is no cohomology. Hence all $T$ groups
of (9) have nonnegative total degrees and are supported at
$n\le2$. This conclusion passes to each exchange character.

The discarded second range is concentrated in cohomology zero,
so has $T^i$ only at $i\le0$ and internal degrees $n\ge3$.
By its exact triangle with (9) and the first range, the $T^i$
of the first range for $i\ge0$ agree with those for (9).
Its $T^{-1}$ begins no earlier than $n=v+1$.

Thus $B$ of the first range is the full Koszul Euler numerator
of (9). Its contribution at $c\ge s$ is
$$
          G(s-2,c-g)\,\operatorname{Sym}^2 U_{c-p}
                \quad\text{or}\quad
          G(s-2,c-g)\,\bigwedge^2 U_{c-p} .                                 \tag{10}
$$
We have suppressed the genuine ordinary multiplicity factors.
At $v=1$ only the second alternative is retained.

## 7. Assembly

In $\mathcal Q_p$ the one-site layer is the subcomplex
and the tied layer is the quotient. By (1) the only loss is a
map from $T^{-1}$ of the tied layer to $T^0$ of the one-site
layer. Its internal degree must be at least $p$ by §6.
Thus it can consume only the extra genuine degree-$p$ term
in §5, leaving a genuine remainder there. In particular even
when (10) has a numerator term in degree $p$, that term is
retained. We have proved
$$
      T^{-1}\mathcal Q_p=0\text{ below internal degree }p,\qquad
      T^i\mathcal Q_p=0\text{ above degree }p\quad(i\ge0).
$$
In (2) additivity of $B$ now follows inductively by (1).
All possible extra free terms have degree at most $q<s-1$.
The same bound holds on the numerators (6) and (10), so
the first-twist argument in the main proof is unchanged.

To finish, first use the expanded theorem if $2D+16\ge3D-1$.
Otherwise $d\ge16$. Apply the preceding character calculation
also at the two shifts of $m$ needed for even $d$, where $d$
changes by two in the opposite direction. In the final comparison
at $m$ the consecutive-pair proof there applies since $R\ge6d-1$.
As in that proof use generation at $x=0$ and at even gaps.
Free terms compare by the same twist estimates.

At odd gap $1\le x<y$ the single contributions (7) compare by
[the single contraction](../three-above-mean/MarkedString.md), with $h=s-g$
and $v=p-g-1$. For (8) use
[the double contraction](TwoStrings.md) with
$a=s-p+1$, $b=s-p'+1$ in its notation, $h=s-g$.
For (10) use the same calculation with $a=s-p+1$ for
the symmetric square and $a=s-p$ for the exterior square.
Here all offsets are at least $s-q\ge d\ge5$, strictly below
$h$, and $h\le s-9$. This accounts for all extra terms and
proves the claim. $\square$
