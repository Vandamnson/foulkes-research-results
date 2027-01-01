# An independent symbolic verification of the six-slot obstruction

The [algebraic proof](ZPath.md) is used in the main argument. This file verifies the same obstruction by a separate calculation.

Work over $\mathbb C$, with the slot action twisted by $\det^{-d}$.
Let $q\ge1$ be odd, and $P=q(q+3)-1$. Consider the rows
$$
\begin{aligned}
 A&=(P,0,0,-P-2),\\
 X&=(P,q,0,-q-1,-P-3),\\
 Z&=(P,q,q,-q-1,-q-1,-P-4).
\end{aligned}
$$
Take a vector $G$ of weight $(P,-P,-1,-1,-2,-2)$ in the order
$x,y,u,v,z,z'$, with successive types $A,X,Z$ on the first
four, five and six slots.

**Lemma.** If $G$ lies in the image of $E_{v,z}E_{v,z'}$, then $G=0$.
This applies in particular to the image of all four transfers
$E_{u,z}E_{u,z'}E_{v,z}E_{v,z'}$. Projection to the full type $Z$
preserves the image. The hypotheses on $A,X$ need only hold for
the resulting vector, not for the preimage.

## 1. A three-slot obstruction

The $x$ weight is already the largest part $P$. The space of this
weight is killed by all raises into $x$. Its remaining type is
obtained by dropping that part. This follows by taking a highest
vector for all remaining slots. Likewise for the smaller prefixes.
Since the two transfers in the lemma preserve the $x$ weight,
we are reduced to the following Gelfand–Tsetlin pattern $g$
in the order $y,u,v,z,z'$.
$$
\begin{array}{l}
(-P)\\
(0,-P-1)\\
(0,0,-P-2)\\
(q,0,-q-1,-P-3)\\
(q,q,-q-1,-q-1,-P-4).
\end{array}                                                              \tag{1}
$$
The second row is forced by interlacing and the weights.
Multiplicity spaces are spectators.

On $v,z,z'$ twist further by $\det^2$, to weights $(1,0,0)$.
The two last slots of $g$ have spin one, namely
$$
                          E_{z',z}E_{z,z'}g=2g.                           \tag{2}
$$
This is included in the exact calculation below. We will show that
$g$ has nonzero projection to the following three-slot type in
the new convention.
$$
                         (q+1,0,-q).                                     \tag{3}
$$

This suffices. Indeed project to (3), which commutes with
$E_{v,z}E_{v,z'}$ and with the spin test.
In the dual type $(q,0,-q-1)$ use the traceless model
$X_i,Y_i$, $T_i=X_iY_i$ modulo $T_v+T_z+T_{z'}=0$ as in
[the one-receiver calculation](../critical-factor/Pair.md#1-one-receiver).
The annihilator of the image contains the dual vector
$$
  Y_v\,\frac{T_z^{q+1}-T_{z'}^{q+1}}{T_z+T_{z'}}
          = Y_v\sum_{i=0}^{q}(-1)^i T_z^{q-i}T_{z'}^i.
$$
Indeed it is killed by the same two transfers in the dual action,
since their transposes act with a minus sign and the transfers commute.

At $v$ weight $-1$ the dual is freely represented by $Y_v$ times
bidegree $(q,q)$ in the two remaining standard and dual variables.
This follows by eliminating every $X_vY_v$ with the relation.
The action on the last two slots gives one copy of each spin
from zero to $q$ by Clebsch–Gordan. The weight-zero line of spin
one has polynomial $(T_z-T_{z'})(T_z+T_{z'})^{q-1}$ after omitting
$Y_v$, by the traceless endomorphisms multiplied by an invariant.
The displayed annihilator has nonzero projection to this line.
In the invariant factorial inner product its pairing with the line
is a positive factor times
$$
                    \sum_{i=0}^q(-1)^i(q-2i)i!(q-i)! .
$$
Reflection doubles the first half, whose terms alternate with
strictly decreasing positive magnitudes. Thus the annihilator is
nonzero on the unique spin-one weight line in (3), proving the lemma
once (2) and the nonzero projection are verified.

## 2. The central operators

Use local indices $1,2,3$ for $v,z,z'$, respectively, with
the extra twist by $\det^2$. Let $D,S$ be the constant and
linear coefficients in the column determinant
$$
 \sum_{\sigma\in S_3}\operatorname{sgn}(\sigma)
 \prod_{j=1}^{3}\left(E_{\sigma(j),j}
                     +(a+2-j)\delta_{\sigma(j),j}\right)
$$
in $a$, with factors in increasing column order.
It is central. To see this introduce exterior variables $e_i$
commuting with the matrix units and put
$\eta_j=\sum_i e_i E_{ij}$, $\omega_j(t)=\eta_j+t e_j$.
The commutators give
$\eta_i\eta_j+\eta_j\eta_i=\eta_j e_i+\eta_i e_j$,
so
$$
         \omega_i(t+1)\omega_j(t)=-\omega_j(t+1)\omega_i(t).
$$
The product $\omega_1(a+1)\omega_2(a)\omega_3(a-1)$ is therefore
alternating in the three column labels. Under the commutator
action on the enveloping algebra together with the dual action on
the $e_i$, each $\omega_j(t)$ transforms as a dual basis element.
Thus the product has inverse determinant character, also the
character of $e_1e_2e_3$. Its coefficient, the column determinant,
is central as claimed.

On a highest weight $\alpha$ the determinant acts by
$\prod_i(a+\alpha_i+2-i)$, since the rightmost moved column
in each nonidentity term acts first among the off-diagonal
factors and is a raising operator. At weight $(1,0,0)$ it follows
that $D=0$, $S=-(q+1)(q+2)$ together characterize (3).
Indeed the sum of the three shifted entries is one and these
eigenvalues force the strictly decreasing triple $(q+2,0,-q-1)$.

Put
$$
 R=(D-S)(D+S+2)\big(S+q(q+1)\big)\big(S+(q+2)(q+3)\big).
$$
We use the exact identities
$$
\begin{aligned}
    DRg&=0,\qquad \big(S+(q+1)(q+2)\big)Rg=0,\\
    [g] Rg&=\frac{12q(q+1)^4(q+2)^4(q+3)}{(P+2)(P+5)(P+6)}>0,
\end{aligned}                                                            \tag{4}
$$
where $[g]$ denotes the coefficient of the original pattern.
The identities imply that $Rg$ is a nonzero vector of type (3).
As $R$ is central for the three slots, $g$ has a nonzero projection
to (3), as required.

## 3. Exact calculation of (2) and (4)

Here is a [symbolic certificate](z_projector.py), using
[Molev, Theorem 2.3, formulas (2.6)–(2.7)](https://arxiv.org/pdf/math/0211289#page=11).
These formulas extend to the negative labels in (1) by a common
determinant shift. In particular, in a row $\lambda_k$ of length $k$
put $l_{ki}=\lambda_{ki}-i+1$. The action changing that row by
$\epsilon=1$ or $-1$ at entry $i$ has coefficient
$$
                 -\epsilon
       \frac{\prod_{j=1}^{k+\epsilon}(l_{ki}-l_{k+\epsilon,j})}
            {\prod_{j\ne i}(l_{ki}-l_{kj})}.
$$
Keep only interlacing patterns. Use $k=3$ for the local
$E_{12},E_{21}$ and $k=4$ for $E_{23},E_{32}$, with positive
$\epsilon$ for raising. Use $E_{13}=[E_{12},E_{23}]$ and
$E_{31}=[E_{32},E_{21}]$.
The further twist of §2 changes none of these off-diagonal actions.
Expanding the two coefficients on the local weight $(1,0,0)$ gives
$$
\begin{aligned}
 S&=-2-E_{21}E_{12}-E_{31}E_{13}-E_{32}E_{23},\\
 D&=E_{21}E_{12}-2E_{32}E_{23}
                 +E_{21}E_{32}E_{13}+E_{31}E_{12}E_{23}.
\end{aligned}
$$
All these products preserve the specified weight.

The certificate checks (2), applies the four factors of $R$,
then verifies both zero vectors and the coefficient in (4).
At $q=1,3$ it constructs the two pattern systems separately to
include all boundary effects. The respective coefficients are
$864/5$ and $17280000/4807$. For $q\ge5$ it calculates over
$\mathbb Q(t)$ with $q=t+5$. Each interlacing comparison on this
branch is certified uniformly for $t\ge0$ by checking that its
difference has all coefficients nonnegative or all nonpositive
with strictly negative constant term. Denominators in the action
are products of differences of distinct shifted entries, so do
not vanish. In particular the identity on this branch is a rational
function calculation, requiring no sampling or extrapolation.
Reproduce the [output](z_projector.txt) with
`python3 -B z_projector.py | diff -u z_projector.txt -`
with SymPy installed. $\square$
