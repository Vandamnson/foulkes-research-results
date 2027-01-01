# Smaller widths, heights and excess counts

Use [the main theorem](Arbitrary.md), including its convention
$D=d$ for odd $d$ and $D=d+2$ for even $d$.
The same conclusion holds if
$$
 d\ge3,\quad m\ge48,\qquad q\ge\max(3D-1,2D+8),
       \qquad k\ge2D,\qquad N+C\ge5D,\quad C=N-q+2 .
$$
We give every change in the proof.

## 1. Residual heights and exceptional sites

For the character calculation use the same weaker inequalities
with $d$ for $D$, allowing $d\ge2$, $m\ge46$. We have
$$
 N\ge4d-1,\quad R\ge6d-1,\quad q\le m-d+2,\quad f\ge3d-1 .
$$
Indeed $2N\ge5d+q-2\ge8d-3$.
With the residual notation of §1 of the main proof,
$C'\ge C-T$, since no deletion of $T$ boxes can reduce
the excess after the first row by more than $T$. Thus
$$
 f'+C'-4d'\ge f+C-4d+3T-z-8e\ge0
$$
by $T\ge3z$, $e\le z$. This still contradicts the strip
inequality $h+C'\le4d'-1$ for $h\ge f'$.

For the residual calculation in §2 we have $s'-c-1>0$
for $z>0$ by $c\le q-2\le m-d$ and $z\le d-1$.
The inequality $k'\ge2d-z>t+2$ excludes every cap violation.
The displayed bound for $J'$ still gives
$$
          J'-c\ge(z-1)c-t+d-\lceil z/2\rceil>0 .
$$

At $z=0,s\le R$ one has $J\ge d-t=r+1$, $M\ge2d+1$,
so $Mc-d-J\ge0$ for $c\ge J$, and $M-r-1\ge d+1$.
Also $q-1<s-1$ and $N\le m$. Thus all Tor separation and
shift arguments apply as before. For the shift by two in
both directions note that $C$ is unchanged.

In [the exceptional-site proof](Exceptional.md) retain the
bound $w\le E-z(c-1)$ in §2. It gives
$$
              q\le2c+2d-r-(z-1)(c-1).
$$
This forces $c\ge5$ as before. If $z\ge2$ we would also have
$c\le t$ and $q\le c+2d-r+1\le3d-2r<3d-1$, impossible.
The calculation at zero works with $\rho_1\le m-d+1$.
Thus (2) there still describes the only extra layers.
We no longer claim that $g\ge d+1$. The needed inequality
is $g\ge5$.

For freeness in §3 of that proof fix the removed strip $T$
and its residual partition $\eta$. At any positive twist
$c\le T-2$ there is no contribution to the ordinary product's
cohomology from a positive number of exceptional sites.
Indeed adjoin the removed site as a distinguished exceptional
site of degree $T$. A nonzero shear-row cohomology for the
residual partition would then give nonzero cohomology for
$\nu$ in the complex with this site frozen. This is tensoring
with $H^1(\mathcal O(c-T))\otimes\operatorname{Sym}^T X$
and taking the $\nu$ part, nonzero by Pieri. Here the shear
differential acts only on the other sites.

Filter by total exceptional degree as in §1 there.
The calculation on the associated graded is unchanged,
since every exceptional-site derivative disappears at this step.
It used symmetry only among ordinary sites. In particular the
distinguished site need not be symmetrized with other exceptional
sites, even at equal degrees. The bounds just proved force
vanishing as there are now at least two exceptional sites,
a contradiction. At nonpositive twists the residual product
has height at least $s'$ as needed for the first Tor argument,
including at zero if it does not vanish.

## 2. Lengths in the consecutive-pair comparison

Follow [the growing-excess comparison](ArbitraryPair.md)
with $m\ge48$, $R=m+\alpha\ge6\alpha-1$, and $M\le R-\alpha$.
Thus $B\ge r+2$ and $k\ge4$ in the pairing range. The
cancellation, separate signs and index bounds for the Gaussian
shifts are unchanged.

For a long length use
$$
 \sigma=k+B-1-S=\alpha+i-2-(h-1)B .
$$
When $\sigma<0$ the overlap inequality in §1 there gives
$e-t\ge1-\sigma-\epsilon>0$ and the same argument works.
When $\sigma\ge0$, we have $B\le\alpha-1$ by $i\le h-1$,
hence $M=m+2+r-B>\alpha$. The two translated strings
now overlap through radius $\sigma$, since
$$
             e-1-t-\sigma=M+(h-2)(B-2)-\epsilon-\alpha\ge0 .
$$

Here $\sigma<\alpha$, so the required shortening from $k$ to
$k_0=B+2d-2+\epsilon$ in the
[long-length argument](../mean-two/GeneralPair.md#3-the-large-lengths-and-the-third-site)
is still valid by $k+k_0\le2S$. Indeed $S=m+1+r-i$
and $d=h-i\le r-1-i$, while $\sigma\ge0$ implies
$r+2\le B\le\alpha-1$.
The [Pascal matching rule](../folded-products/Proof.md#51-matching-weights)
allows the requested radius $S+\sigma<2S$.
Only assigned exponents in $[-\sigma,\sigma]$ can have two
requests, and the overlap gives both copies. This proves
the comparison also here.
In the $r=3$ endpoint we have $R=3B-4$, so $B>\alpha$
and the endpoint calculation is unchanged.

## 3. Shorter lengths

Here $h\ge3$ and the bound $k\le B+2d-3$ gives
$$
      R=hB+k-r\le (h+1)B+h-6,\qquad
      6\alpha\le(h+1)B+h-5 .
$$
For $k\ge d$ and $h\ge5$ the same choices $u=1,2$ work.
Indeed $(h-3)B\ge3h-5+\alpha$ suffices.
This follows from $(5h-19)B\ge19h-35$, immediate for $h\ge6$
by $B\ge h+3$ and for $h=5$, $B\ge10$. At $h=5$, $B\le9$
we must have $6B\ge R+1\ge51$, hence $B=9$, and
$\alpha\le53-48=5$, sufficient.

At $h=3,4$ necessarily $r=h+1$, since otherwise
$k\ge3B-r+2$. At $h=3$, the old proof needs only
$B\ge\alpha+6$. This follows by
$4B\ge R+3\ge\max(51+\alpha,6\alpha+2)$,
using the first bound at $\alpha\le9$ and the second at
$\alpha\ge10$, with integrality.

At $h=4$ we have $5B\ge R+2\ge\max(50+\alpha,6\alpha+1)$.
Thus $B\ge11$, $4B\ge2\alpha+21$, and $k\ge B-3\ge8$.
Use $u=\max(3,2d)$ or that number plus one, according to parity.
Then $d+u-1\le k$ since $d\le3$, including $k=8$ by parity.
Also $e\ge u$ and $L>0$. In the one-step test
$$
                 q_0\ge3B-\alpha-8,\qquad S-1-m_*\ge3B-\alpha-5,
                 \qquad m_*\le2B+3 .
$$
Use $q=3B-\alpha-9$ or $3B-\alpha-8$, since $u/d\ge2$
and $2q\ge2B+3$. In all shorter cases $k\le S$ follows from
$S-k=hB-i+1-\alpha$ and the displayed bound on $6\alpha$.

When $k<d$ we have $h=r-1\ge6$ and $K=B-k\ge i+4$.
Take $u=4,5$ by parity. The two-step expression satisfies
$$
 6q_2\ge (5h-19)B-25h+71\ge5h^2-29h+14 .
$$
Thus $u q_2\ge h(h-1)$ for $h\ge8$.
At $h=7$, $B\ge11$ the first bound gives $6q_2\ge72$,
sufficient. At $h=7$, $B=10$, $i=1$, $k=4$, parity gives
$u=4$, improving that first bound by six. If $i\ge2$ or $k\ge5$
the same improvement holds. Hence $6q_2\ge62$ in all these
cases, giving $q_2\ge11$ by integrality.
At $h=6$ one must have $B=9$, $k=4$, $i=1$, $R=51$,
so $\alpha\le3$, $u=5$ and $q_2=14-\alpha\ge11$.
The remaining conditions on $q_1,e,A,J,K$ follow as before.
In particular $S-1-m_*=(h-1)B-2i+1-\alpha\ge0$
by the bound on $6\alpha$.
This completes the proof. $\square$

The [supplementary checks](expanded.py) use the adjusted
parameters, including overlap and the two new choices of $u$.
Reproduce the [output](expanded.txt) with
`python3 -B expanded.py | diff -u expanded.txt -`.
