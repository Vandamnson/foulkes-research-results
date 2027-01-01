# One repeated omission and one further omission

Use the notation of [the square calculation](MarkedSquare.md) and the
signed derivatives $p_i$ of [the cubic calculation](Cubic.md).
Take $n\ge6$ even. We prove that if $BF=0$, then
$$
                        p_h^2 p_p F=0\qquad(h\ne p).
$$
In $K_{hp}=p_h^2 p_p F$, $h$ is the repeated omission.
Since each permutation acts by its sign on $F$ and contributes
the third power of that sign on the list of cofactor products,
$\sigma K_{hp}=K_{\sigma h,\sigma p}$.

## 1. Two ways to leave a slot free

Fix $h,p$, put $K=K_{hp}$, $M=[n]-\{h,p\}$, and $d=n-3$.
Thus $|M|=d+1$, $d$ is odd, and the degrees on $K$ are $d+2$
at $h$, $d+1$ at $p$, and $d$ throughout $M$.
By [Cubic](Cubic.md) all cubes vanish, so [Triangle §§2–3](Triangle.md#2-the-triangle)
gives, for $W=D_{u,M}K$,
$$
                  E_{hp}K=0,\qquad E_{up} W=E_{hu}W=0 .               \tag{1}
$$
Indeed $W$ is the $h$-vector of a standard representation on
$u,h,p$, up to a determinant twist and a common sign.

For $a\in M$ set
$$
 R=D_{u,M-a} K,\quad S=E_{hu} R,\quad Y=E_{up} R,\qquad
 X=E_{up} S=E_{hu} Y.
$$
The final equality uses $E_{hp}R=0$.
We claim that $X$ is symmetric in $p,a$.

Apply the derivative determinant for $p_p$ with the $a$ column
replaced by $\partial_u$ to the square identity
$E_{hu}D_{u,[n]-h} p_h^2 F=0$. This determinant commutes with
$E_{hu}$ since it uses both columns. Its $u$ column must hit
the coefficient of a transfer from $a$ or $p$, giving $p_p$
or $-p_a$, respectively. Thus
$$
 E_{hu}\left(E_{up}D_{u,M-a}K_{hp}
             -E_{ua}D_{u,M-a}K_{ha}\right)=0 .
$$
This is $X-s_{pa}X=0$.

We will use
$$
             E_{ha} R=-E_{ua} S,\qquad E_{ha} S=0.                     \tag{2}
$$
The first is $E_{hu}W=0$ after commutation. For the second, $E_{hp}X=0$
by (1) and commutation, hence $E_{ha}X=0$ by symmetry.
Since $E_{up}$ is strict on $E_{ha} S$ at degrees $d-1,d+1$
on $u,p$, we can cancel it. In particular $E_{ha}^2R=0$.

## 2. Three equal degrees

We prove the sharper vanishing
$$
                             E_{pa}E_{ha} R=0.                          \tag{3}
$$
Since $E_{ua}Y=E_{up}W=0$, commuting $E_{ua}^2$ past $E_{hu}$
shows $E_{ua}^2 X=0$. By symmetry also $E_{up}^2 X=0$.
The degrees on $X$ at $u,p,a$ all equal $d$. On $S$ the first
two are $d-1,d+1$, and $E_{up}^3 S=0$. Thus the $u,p$ string
has type $(d+1,d-1)$, and
$$
                     S=\tfrac12 E_{pu} X,\qquad s_{up}X=X
$$
because $d-1$ is even. In particular $X$ is symmetric in all
three slots, and every pair has this same type.

Twist the three slots by $\det^{-d}$ and use their weight zero.
For the quadratic Casimir $\sum_{i,j}E_{ij}E_{ji}$, each unordered
pair contributes four on $X$, by its string of type $(1,-1)$.
Diagonal squares give zero. On type $(l,k-l,-k)$ the eigenvalue is
$l(l+2)+(k-l)^2+k(k+2)$, obtained by commuting the raises on
a highest vector. For this to equal twelve, $l,k$ must be one and
two in either order. Thus only the types
$$
                         (1,1,-2),\qquad(2,-1,-1)
$$
occur. In the first, $E_{ua} S$ already has maximal degree one
at $p$ in the twisted convention. In the second, use a symmetric
cube with twist $\det^{-1}$. The vectors $X,S,E_{ua}S$ are
multiples of $X_u X_p X_a,X_p^2 X_a,X_p^2 X_u$, respectively,
in standard coordinates. So $E_{pa}E_{ua}S=0$ in both cases.
This proves (3) by (2).

All $d$ transfers defining $R$ are strict, from donors of degree
$d$, and commute with the group on $h,p,a$. Thus
$$
                 E_{hp}K=E_{ha}^2 K=E_{pa}E_{ha}K=0 .                 \tag{4}
$$

## 3. The signed minor identity

Contract $\sum_j\partial_j p_j=0$ with $x_p$ after applying it
to $p_h^2 F$. The term at $h$ vanishes by the cubic calculation.
We obtain
$$
                (d+1)K=-\sum_{a\in M} E_{pa}s_{pa}K .                 \tag{5}
$$
We show for each $a$ that the pairing of $E_{pa}s_{pa}K$ with
$K$ in the factorial inner product is at least $-\|K\|^2$,
with equality only if $E_{ha}K=0$.

On $h,p,a$ twist by $\det^{-(d+1)}$, which leaves swaps unchanged.
Now $K$ has weight $(1,0,-1)$, highest of type $(1,0)$
on $h,p$. By interlacing the three-slot type is
$(l,t,-l-t)$ with $t=0,1$, $l\ge1$. If $E_{ha}K=0$
on such a component then $l=1$ by the first-slot rule. Otherwise
$E_{ha}K$ is killed by all raises into $h$ and by $E_{pa}$
by (4). It is a highest vector of weight $(2,0,-2)$. This excludes
in particular the type $(2,1,-3)$, where a sign estimate would fail.

In the [three-slot model](../critical-factor/Pair.md#1-one-receiver)
let $T_i=X_i Y_i$, $\sum T_i=0$. On each remaining type the
indicated $h,p$-highest space is a line by branching. The last
column gives the scalar of $E_{pa}s_{pa}$ followed by orthogonal
projection onto that line.

| Type | Generator | Scalar |
| --- | --- | --- |
| $(1,0,-1)$ | $X_hY_a$ | $-1$ |
| $(1,1,-2)$ | $Y_pY_a^2$ with twist $\det$ | $2$ |
| $(2,0,-2)$ | $X_hY_a T_a$ | $2/3$ |

The first two entries follow by swapping and differentiating, including
the minus sign in the second swap. In the last row the result before
projection is $-2X_hY_a T_p$. In the $h,p$ coordinates the projection
of $X_h T_p$ to the standard summand is $X_h(T_h+T_p)/3$:
the trace $\partial_{X_h}\partial_{Y_h}+\partial_{X_p}\partial_{Y_p}$
gives $X_h$ and $3X_h$ on the two numerators, and its kernel is
the other irreducible summand. The projection therefore gives the
stated scalar on passing to the quotient. The irreducible summands
can be taken orthogonal by unitary invariance. This proves the
pairing estimate and its equality condition.

There are exactly $d+1$ terms in (5). Equality must hold for every
$a$. Consequently all transfers into $h$ on the old slots kill
$K$. A nonzero $K$ would force $\mu_1-3=d+2$ by the first-slot
rule and matrix Cauchy, or $\mu_1=n+2$.

This width is impossible. In the slot representation on $n$ old
slots, dualize and twist by $\det^{n+2}$. The weight $(n^n)$
becomes $(2^n)$, still containing the alternating character since
$n$ is even. The new type has first part $n+2$ because
$\mu_n=0$. By matrix Cauchy it must occur in
$\bigwedge^n\operatorname{Sym}^2$ of an $n$-dimensional letter
space. But in a wedge of $n$ distinct quadratic monomials at most
one uses the first letter twice. Thus no first weight can exceed
$n+1$. This proves $K=0$. $\square$
