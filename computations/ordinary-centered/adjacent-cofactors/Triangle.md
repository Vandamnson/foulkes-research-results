# A repeated cofactor and a triangle

Continue [MarkedSquare](MarkedSquare.md) for even $n\ge6$. Keep
$BF=0$ and put $D=n-2$, $M=[n]-h$, $H=p_h^2F$, $T=D_{u,M}H$.
Equation (1) there gives
$$
                              E_{hu}T=0 .                              \tag{1}
$$
Indeed the only surviving two-slot type on $u,h$ has second part $D+1$,
and the degree $D+2$ at $h$ is its largest part.

## 1. Three columns

For $p\in M$ set $Z=M-p$ and $R_i=\det(\partial_i,\partial_Z)$
with a fixed order on $Z$ and a possible common sign. Define
$$
     C=R_p^3 F,\qquad A=R_p^2R_h F,\qquad W=D_{u,Z} A.
$$
Applying $R_h$ to (1) and using $[R_h,E_{hu}]=R_u$ gives
$$
                 E_{hu} E_{up} W=-D_{u,Z} C .                         \tag{2}
$$
The $u$ column in $R_u T$ can only differentiate the transfer
from $p$, since every other donor is already a column.

## 2. The triangle

Apply the three-edge differential $R_h R_p R_u$ to $BF=0$.
On the initial term the $u$ column must hit the transfer from either
$p$ or $h$, giving
$E_{uh} W - s_{hp} E_{uh} W$. Here $R_p R_h^2 F=-s_{hp} A$.
Swapping $u$ with $h$ first, only the transfer from $p$ supplies
the column at $h$, giving $s_{uh}W$. The term swapping $u,p$ gives
$-s_{hp}s_{uh}W$ by the same rule. A swap with $i\in Z$ requires three
different donors to supply the three $i$ columns. The initial slot $u$
is not a donor, and among the available slots only $h,p$ are not already
used in each determinant after omitting $i$. Hence
$$
                        (1-s_{hp})(E_{uh}+s_{uh})W=0.                 \tag{3}
$$

Equations (2) and (3) are used in [the cubic argument](Cubic.md).
From here on use its conclusion $C=0$ for every omitted index.
Twist the three slots $u,h,p$ by $\det^{-D}$. This preserves swaps
since $D$ is even. Their weights on $W$ are $0,1,0$. We claim that
(2) and (3) force only the standard type $(1,0,0)$.

Project to one irreducible summand. On a nonzero projection there are
two possibilities. If $E_{up} W=0$ then $u,p$ have type $(0,0)$ by
equal degrees, giving $(l+1,0,-l)$ for some $l\ge0$ by interlacing.
If $E_{up} W\ne0$, it has type $(1,1)$ on $u,h$ by (2) at equal
degrees, giving $(t+1,1,-t-1)$ for some $t\ge0$.

Use the model of [the two-donor lemma](../critical-factor/Pair.md#1-one-receiver)
with variables $X_i,Y_i$ and $T_i=X_i Y_i$ modulo $\sum T_i=0$,
and $E_{ij}=X_i\partial_{X_j}-Y_j\partial_{Y_i}$. The two independent
$T_i$'s are free, and this ring is a domain. In the first case $W$
has bidegree $(l+1,l)$ and is proportional to $X_h T_h^l$: invariance
on $u,p$ means its polynomial in $T_u,T_p$ depends only on their sum.
For $l\ge1$, $(E_{uh}+s_{uh})W$ is proportional to
$$
                 X_u\big((l+1)T_h^l-lT_u T_h^{l-1}+T_u^l\big).
$$
This is not symmetric in $h,p$, by setting $T_h=1,T_p=0,T_u=-1$ and
comparing with their swap. Thus only $l=0$ remains.

In the second case use an additional determinant twist by one, so
that swaps act by minus permutation in the model, with underlying
bidegree $(t,t+2)$. Write $W=Y_uY_p f(T_u,T_p)$, $f$ homogeneous
of degree $t$. Then
$$
              E_{up} W=Y_p^2(\partial_{T_p}-\partial_{T_u})(T_u f).
$$
The factor after $Y_p^2$ must be proportional to $T_p^t$ by invariance
on $u,h$ in the model. Thus up to scaling
$$
                    f=(T_p^{t+1}-(T_p+T_u)^{t+1})/T_u .
$$
Indeed this solves the differential equation, and the undetermined
function of $T_u+T_p$ in $T_u f$ is fixed by vanishing at $T_u=0$.
Now $(E_{uh}+s_{uh})W$ is
$$
              Y_h Y_p\big(-\partial_{T_u}(T_u f)-f(T_h,T_p)\big).
$$
By (3) the parenthesis must be antisymmetric in $h,p$. But setting
$T_h=T_p=1$, $T_u=-2$ gives $(t+1)(-1)^t-1+2^{t+1}>0$.
This proves the claim.

## 3. Consequences for cofactor profiles

The standard type at weight $(0,1,0)$ gives $E_{hp} W=0$. This
commutes through the transfers on $Z$, which cancel on $E_{hp} A$
by [critical injectivity in odd degree](../four-slot-transfer/Four.md#1-statements).
Indeed the $D$ donors have degree $D-1$ and are symmetric, since
three determinants and $F$ give an even number of sign changes. Thus
$$
                         E_{hp}A=0 .                                   \tag{4}
$$
