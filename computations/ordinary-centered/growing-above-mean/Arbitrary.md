# An unbounded excess above mean two

Work in characteristic zero. Write $\lambda=(A,B,\nu)\vdash ab$,
where $1\le a\le b$, and put
$$
  m=\ell(\nu),\quad q=\nu_1,\quad k=\nu'_2,\quad
  N=\sum_i(\nu_i-2)_+,\quad d=|\nu|-2m .
$$

**Theorem.** Take $d\ge3$. Put $D=d$ for odd $d$ and $D=d+2$ for
even $d$. Suppose
$$
 m\ge48,\qquad q\ge\max(4D,2D+8),\qquad k\ge4D,\qquad N\ge5D.
$$
Then
$$
                     [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a] .
$$
There is no restriction on $A,B$ besides the partition conditions.

Use the notation of [the comparison below mean two](../mean-two/GeneralRow.md)
throughout. The proof works count by count after the usual
correction. At a small count several successive twists of the first
cohomology can interact. We filter by the transverse degree of the
site carrying this cohomology. Each layer has a presentation on a
single binary line. In particular the length of the interaction
can grow with the parameters.

## 1. Assumptions for the character calculation

Except in the final comparison, use
$$
 d\ge2,\quad m\ge46,\quad q\ge\max(4d,2d+8),\quad
 k\ge4d,\quad N\ge5d.                                                     \tag{1}
$$
Put
$$
 \rho=\nu-(1^m),\qquad R=|\rho|=m+d,\qquad
 f=m-k=N-d,\qquad L=m+2 .
$$
Thus $\rho$ has length $k$, $q\le R-k+2\le m-3d+2$ and $f\ge4d$.
Use binary characters $U_i=\operatorname{Sym}^i\mathbb C^2$,
$[j]=U_{j-1}$ for $j>0$, $[-j]=-[j]$ and $[0]=0$.
Write $G(s,c)=\operatorname{Sym}^c U_s$, zero at negative indices,
and $E_i^M=G(i,M-i)$.
Fix $s=m+1+r$ with $1\le r<R$.

**Terminal cuts.** In the [occupied resolution](../mean-two/GeneralRow.md#2-a-single-shuffle-and-the-small-degrees)
every positive shuffle has final cut at the last transverse row.
We include a version for the residual partitions needed below.
Remove $z$ horizontal strips from $\nu$ of total size $T$, each
of size at least three, leaving $\eta$ of length $m'=m-e$.
Here $0\le z\le d-1$, including $z=T=0$. Write $q',k',N',d',f'$
for its parameters. Then
$$
 e\le z,\quad k'\ge k-z,\quad f'\ge f-z,\qquad
 d'=d-T+2e\le d-z .
$$
Indeed each column loses at most $z$ boxes, and $k'\le k$.
In particular $q'\ge2$ and $\eta_{m'}=1$.

At a nonterminal cut, delete the leading part of the shuffled
partition. By the [strip test](../mean-two/Strip.md)
and [the cut argument](../three-above-mean/PlusThree.md#1-a-terminal-cut), the remaining
centered type has length $m'+1$, at least $h\ge f'$ final ones,
size at most $2m'+d'+q'-2$, and excess over two below the first
two entries at most $C'=N'-q'+2$.
Indeed we can discard both inserted entries for a positive first cut,
and otherwise the first transverse entry and the final inserted one.
Deleting the two largest entries minimizes the remaining excess.

Thus the size minus $2(m'+1)+h$ is at most
$d'+q'-4-f'=2d'-2-C'$. The strip test gives
$$
       4d-z\le h\le 3+C'+2(2d'-2-C')\le4d-4z-1,
$$
a contradiction. The argument concerns a nonzero site count.
At zero sites the original type has width greater than two,
and for residual types we will only meet positive site counts.

For the original partition the same argument applies to every
nonzero increment in the
[correction criterion](../hook-classification/Proof.md#2-the-criterion-at-every-gap).
Since $q\le m+1$ and $\nu_m=1$, only its entry $(m,0)$ can
contribute. Thus for $b>a\ge L$ we have
$$
 K_{b,a}-K_{a,b}\succeq Y_{b,a}-Y_{a,b},\qquad
 Y_{n,c}=\sum_{s=L}^{\min(n,|\nu|)}G(c,n-s)P_{s,c}.                         \tag{2}
$$
Here $K$ records all the binary highest multiplicities, and $P_{s,c}$
is their image in the quotient with all $s$ sites occupied by
transverse letters.

## 2. The occupied sections complex

For $s>R$ the [binary-line argument](../two-above-mean/LineSlice.md) already gives
the repeated-root description. Consider now $s\le R$, so
$$
                   t=R-s=d-r-1,\qquad 0\le t\le d-2 .
$$
We use both $\nu$ and the partitions $\eta$ of §1.
For $\eta$, take $s'=s-z$, $\rho'=\eta-(1^{m'})$ and
$R'=|\rho'|=R-T+e$, so $R'-s'\le t-z$.
In this case with $z>0$, assume in addition
$$
          1\le c\le q-2,\qquad T\ge z(c+2).
$$
For the original partition allow all $c\ge1$.

Take the quotient by the shear kernels, project to the binary
line and take horizontal homology as in
[the line argument §§1–2](../two-above-mean/LineSlice.md#1-the-projection).
Those steps apply by §1, including for $\eta$ of width two.
In the latter use we have $s'-c-1>0$, so no zero-site column
arises.

At the horizontal homology with $M$ positive sites we have
$J'=s'-M\le c$. If a term in its uncapped complex has one
site of degree at least $c+1$, the remaining excess over
one on all other sites, plus the exterior degree, is at most
$R'-M-c\le t$. Singletons are symmetric and give at most one
row. Hence the type has at most $2+t$ rows by Pieri, excluding
$\rho'$ since $k'\ge4d-z$. The cap is therefore automatic.
For $M=0,1$ the only possible exceptional terms are columns,
excluded for the original partition and absent by $s'-c>1$
when $z>0$.

Let $e'_M$ be the centered increment on $\rho'$ at $M$ sites.
The same calculation as on the binary line leaves only these
multiplicities. Necessary conditions for $e'_M\ne0$ are
$$
          k'+1\le M\le R'-\lceil(k'-1)/2\rceil.                             \tag{3}
$$
The lower bound follows by centered rank. For the upper,
the kernel on positive sites has at least $2M-R'$ singletons
in each term, supplying a row of at least that length.
Use $\rho'_1\le R'-k'+1$.

If $z>0$ then
$$
 J'\ge T-e-z-t+\lceil(k'-1)/2\rceil
      \ge zc-t+\lceil(k-z-1)/2\rceil>c .
$$
Thus the entire quotient is acyclic. The occupied sections
complex then has just its degree-zero cohomology
$P'_{s',c}$, the image of the shear kernels. Indeed the removed
subcomplex is supported in nonpositive degrees and maps onto
the cohomology, which here is computed in nonnegative degrees.

For $z=0$ write $e_M=e'_M$ and $J=s-M$. By (3),
$J\ge2d-t\ge d+2$, $M\ge4d+1$, hence
$Mc-d-J\ge0$ for $c\ge J$. Thus the sections complex has cohomology
$$
 P_{s,c}\quad\text{in degree zero},\qquad
 e_M B_{M,c}=e_M G(J,c-J)U_{Mc-d-J}
             \quad\text{in degree }m-J=M-r-1,                               \tag{4}
$$
and no other terms. The second degrees are at least three.
As in the cited line argument these are the repeated-root modules,
with their full multiplication by $U_s$.

## 3. The additional cohomology

For $s\le R$ the [exceptional-site calculation](Exceptional.md)
proves the following for the occupied shear complex on the
product of lines, taking symmetric site invariants.
At positive twists the groups in (4) persist, with one additional
graded module $C$ in degree one. It is supported through degree
$q-2$. Over $\mathcal R=\operatorname{Sym}U_s$ its Tor difference is
$$
 \operatorname{Tor}_1 C-\operatorname{Tor}_0 C
       =\sum_{g,v} A_{g,v}\big([s+v]w^{g+1}-[v]w^g\big),                     \tag{5}
$$
using $w$ for internal degree and taking Tor with the residue field.
Here the characters $A_{g,v}$ are genuine and
$$
                      g\ge d+1,\quad g\ge5,\quad 1\le v\le q-1-g .
$$
At twists $c\le0$ all contributions have height at least $s$.
There is none at zero. At $s>R$ use $C=0$ throughout.

The [Koszul argument for the repeated-root modules](../mean-two/GeneralRow.md#5-why-the-relations-separate)
now applies. We record the details affected by (5).
First suppose $s\le R$. The Tor rows at heights $M-r-1$ do not
interact, by the same strict sign test at fixed internal degree.
Nor can any such row reach $C$. From column $-i$ its Tor has
internal degree $J+i$ or $J+i+1$. To reach height one the column
must increase by $M-r-1$, so that the required twist is at least
$J+M-r-1=m>q-2$. This excludes the map even on Koszul terms.
Thus $\operatorname{Tor}_{j+2}C$ contributes to
$\operatorname{Tor}_jP_s$ for every $j\ge0$ by the same acyclicity
argument. These contributions begin in degree at least $d+3$ at
$j=0$ and end there by degree $q$.

At $s>R$ and $r\ge2$ the cited calculation applies directly.
The case $s>R$, $r=1$ does not occur at $d\ge2$.
If a quotient by $e_{r+1}B_{r+1}$ in degree zero occurs,
then $r\ge k$ by (3), so $rm-R>0$ as needed for the genuine
remainder. In all cases $P_s$ is generated through degree $s$.
Indeed a remaining generator from a high row travels at most $s+1$
columns from a negative twist. Also every generator has degree
at least two since the fully occupied sections kernel at one
cannot supply $\nu$.

Consequently [formulas (10)–(11)](../mean-two/GeneralRow.md#5-why-the-relations-separate)
hold at $c\ge s$ with the one extra term
$$
       \sum_{g,v} A_{g,v}
       \big([s+v]G(s,c-g-1)-[v]G(s,c-g)\big).                               \tag{6}
$$
Indeed the extra Tor indices start at two. Their Hilbert contribution
is $C$ plus (5) times the free Hilbert series, and $C_c=0$ here.

## 4. The first twist

Use [equations (12)–(15)](../mean-two/GeneralRow.md#6-the-first-positive-twist).
Write $W_r(m)$ for the genuine free coefficient at $G(s,c-s+1)$,
including at $r=1$ the top term of (11) in that reference.
In fact the latter is zero since $J-R=2-M-d<0$.
Write $V_r(m)$ for the same shifted coefficient of the occupied
Euler calculation at large twists. We still have
$$
 W_r(m)=V_r(m)+\mathbf1_{r=1}
          \sum_{M>1} e_M E_1^M[J-R].                                       \tag{7}
$$
To see this, include the groups $e_M B_M$ with their Euler signs
in the Hilbert expansion for $P_s$ at large twists. This cancels the
Tor indices from $M-r$ onwards. The earlier terms have internal
degree at most $s-r$, leaving exactly the displayed correction as
in the cited proof. The additional term (6) has shifts $g,g+1$
bounded by $q-1<s-1$. No coefficient at shift $s-1$ is changed.

For even $d$ in the theorem, shift $m$ by two in both directions
at fixed $\rho,r$. The hypotheses (1) hold at all three values,
since $d$ changes by two in the opposite direction and $N,q,k$
are fixed. Throughout $N=m+d-k\le m$. Thus the
[moving-pole calculation](../neighboring-tails/Proof.md#4-three-twists-and-the-shift-identity)
applies to the large-twist Euler coefficients $V_r$ just as in the
cited first-twist proof. It expresses $V_r$ as a linear combination
of $z^m,z^{-m}$ with coefficients independent of $m$, using $z$
for a binary torus coordinate. The same is true of the extra
summand in (7). Therefore
$$
                (U_2-U_0)W_r(m)=W_r(m-2)+W_r(m+2)\succeq0 .                \tag{8}
$$

## 5. Finishing the comparison

Now impose the theorem's hypotheses. The diagonal gives equality
and $a<L$ gives zero source by length. Use (2).
It suffices to compare at each $s\le a$, as larger counts give
only target terms. Put $x=a-s$, $y=b-s$. We need
$$
                 G(a,y)P_{s,a}\succeq G(b,x)P_{s,b}.
$$
For $x=0$ this follows by multiplication from generation through
degree $s$. For even gap use the
[quotient transfer](../even-gap-transfer/Proof.md#3-one-map-at-all-twists).

Take $1\le x<y$, $x+y$ odd and write
$$
              D_h=G(s+x,y)G(s,x+h)-G(s+y,x)G(s,y+h).
$$
Each summand of (6) compares by the
[contracting-factor estimate](../three-above-mean/MarkedString.md), since
$1\le v<s-g\le s-5$ and $s\ge50$. Each repeated-root
expression (11) at $r\ge2$ compares by the
[consecutive-pair estimate](ArbitraryPair.md), using (3).

At $h=0$ there is equality. For the free terms at $h\ge2$
use [positive twists](../odd-exterior/Proof.md) and
[adjacent twists](../adjacent-twists/Proof.md). For $W_r(m)D_1$
use the [first twist](../occupied-splitting/Proof.md#5-the-first-positive-twist)
away from the adjacent gap. At that gap the adjacent theorem gives
a genuine character plus a genuine multiple of $U_2-U_0$.
For even $d$ use (8). For odd $d$ any loss could only be scalar,
excluded since $a(a+1)-|\nu|$ is odd. This proves the theorem.
$\square$

## Supplementary checks

The [independent checks](arbitrary.py) compare the presentation
identity with Laurent weights, test the small-twist support bounds,
and verify the consecutive-pair criteria over a sample including the
parity boundaries. They are independent of the proofs.
Run `python3 -B arbitrary.py | diff -u arbitrary.txt -`
to reproduce the [recorded output](arbitrary.txt).
