# Three boxes above mean two

Work in characteristic zero. Let $1\le a\le b$ and
$\lambda=(A,B,\nu)\vdash ab$. Write
$$
     m=\ell(\nu),\quad q=\nu_1,\quad N=\sum_i(\nu_i-2)_+,\qquad
     \rho=\nu-(1^m),\quad k=\ell(\rho).
$$

**Theorem.** If
$$
             |\nu|=2m+3,\qquad m\ge48,\qquad 15\le N\le m-2 ,
$$
then
$$
                   [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$
The hypotheses impose no bound on either of the two leading rows
beyond the partition conditions. The key change from
[the preceding calculation](../two-above-mean/PlusTwo.md) is that multiplication
between two degrees of the first cohomology is allowed to be nonzero.
A contraction at one site accounts for its image.

Put $R=|\rho|=m+3$, $L=m+2$ and $\delta=m-R=-3$. Then
$k=R-N\ge5$ and the number of ones in $\nu$ is $f=N-3\ge12$.
Thus $q\le R-k+2\le m$. Use the
[width-four theorem](../four-threes/Proof.md) at $q\le4$,
and take $q\ge5$ from here on. We may assume $b>a\ge L$,
by equality on the diagonal and vanishing by length below $L$.

## 1. A terminal cut

Use [the occupied notation and shuffle description](../mean-two/GeneralRow.md#2-a-single-shuffle-and-the-small-degrees).
Every positive shuffle at every inner degree has final cut $t=m$.
To see this, put $C_*=N-q+2$. At $t<m$ deleting the first part
leaves a centered type of length $m+1$, with at least $h\ge f$
terminal ones, and size at most $2m+3+q-2$. Its excess over two
in rows after the first two is at most $C_*$, as in
[the earlier strip argument](../mean-two/Strip.md).

Indeed deleting the two largest entries minimizes the remaining
excess. We may instead discard the two inserted entries if the first
cut is positive, and otherwise the remaining first transverse entry
and the last inserted entry. A cut inside the final ones cannot occur
since its preceding transverse part would be reduced to zero.
As usual the site count zero cannot supply width $q$.

Thus the size minus $2(m+1)+h$ is at most $q-1-h\le4-C_*$.
The [strip restriction](../mean-two/Strip.md)
would imply
$$
           12\le h\le3+C_*+2(4-C_*)\le11 ,
$$
a contradiction. The same exclusion holds for every nonzero
increment in the
[correction criterion](../hook-classification/Proof.md#2-the-criterion-at-every-gap).
Since $q\le m$ and $\nu_m=1$, only its entry $(m,0)$ can
contribute. Thus in the notation of that criterion we have
$$
        K_{b,a}-K_{a,b}\succeq Y_{b,a}-Y_{a,b},\qquad
        Y_{n,c}=\sum_{s=L}^{\min(n,|\nu|)}G(c,n-s) P_{s,c}.
$$
Also $P_{L,c}=K_{L,c}$ at $c\ge L$ by the
[exact correction](../third-width-transfer/Proof.md#5-the-exact-formula),
since a starting count $M\ge2$ has $L-M\le m$.

## 2. Occupied counts

At $s>a$ only the target term remains. For $L\le s\le a$
put $x=a-s$, $y=b-s$. The required comparison at $s=L$ is
the [alternating calculation with nonzero multiplication](Fermion.md).

At $s=m+1+r\ge R$ we have $r\ge2$. For $s>R$ use
[the binary-line calculation](../two-above-mean/LineSlice.md), and at $s=R$ its
[boundary version](SecondSlice.md).
Thus the occupied character is given by
[(10)–(11) of the general calculation](../mean-two/GeneralRow.md#5-why-the-relations-separate)
with the additional summands (1) of the boundary version only at $s=R$.
We also have generation through degree $s$.
At $x=0$ multiplication gives the comparison, and at even gap
use the [quotient transfer](../even-gap-transfer/Proof.md#3-one-map-at-all-twists).

For $1\le x<y$ with $x+y$ odd, use the
[comparison for consecutive twists](ThreePair.md) on each relation
term (11). Indeed $e_M>0$ requires
$M\le R-\lceil (k-1)/2\rceil\le R-2$, as in (2) of the
boundary version, since $M$ positive sites of total degree $R$
would have at least $2M-R$ singletons.
The additional summands at $s=R$ compare by the
[second syzygy estimate](../two-above-mean/TwoFirst.md#3-the-shifted-syzygies-through-shift-three),
since the shifts $d$ satisfy $3\le d\le q-2\le s-5$.

Finally the genuine free terms work by the
[positive twists](../odd-exterior/Proof.md),
[first twist comparison](../occupied-splitting/Proof.md#5-the-first-positive-twist)
and [adjacent theorem](../adjacent-twists/Proof.md).
Any possible scalar loss at adjacent gap is excluded by odd parity
of $ab-|\nu|$. This proves the theorem. $\square$
