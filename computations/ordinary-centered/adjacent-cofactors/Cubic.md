# Excluding three equal cofactors

Use the notation of [the square calculation](MarkedSquare.md). We prove
that if $n\ge6$ is even and $BF=0$, then
$$
                         p_h^3 F=0\qquad(h\in[n]).
$$
Here $F$ has highest letter weight $\mu$ in $m=n-1$ letters.
Choose signed omissions $p_i=(-1)^{i-1}\det(\partial_{[n]-i})$
in increasing order. Write $D=n-2=m-1$. All swaps below are permutations
of slots, acting on the actual polynomials.

## 1. Keeping the cubic term

Fix $h$, and suppose $C=p_h^3F\ne0$. Put $M=[n]-h$,
$H=p_h^2 F$, $T=D_{u,M}H$. The square calculation gives
$E_{uh}T+s_{uh}T=0$. Only the pair type $(D+2,D+1)$ is possible,
so $E_{hu} T=0$.

For each $p\in M$, put $Z=M-p$ and take
$R_i=\pm\det(\partial_i,\partial_Z)$ for $i=p,h,u$ with the same
sign and order, normalized by $R_p=p_h$. Then $R_h=-p_p$. Define
$$
 A_p=R_p^2R_hF,\quad W_p=D_{u,Z}A_p,\quad B_p=E_{hp}W_p,\quad
 U_p=D_{u,Z} C,\quad V=D_{u,M} C=E_{up} U_p .
$$
Applying $R_p$ and $R_u$ separately to $E_{hu}T=0$ gives
$E_{hu}V=E_{hu}U_p=0$. Indeed $R_u T=U_p$, since the column at
$u$ must hit the coefficient of the transfer from $p$ as all other
donors already occur in the determinant. Commuting the transfers gives
$D_{u,Z} E_{hp}C=0$. In $Z$ the $D$ donors of $E_{hp}C$ have
degree $D-1$, and are symmetric by the three sign changes from the
determinants. By [critical injectivity in odd degree](../four-slot-transfer/Four.md#1-statements),
$E_{hp} C=0$.

Thus all transfers into $h$ kill $C$ on the old slots.
Its letter type is $\mu-(3^m)$. By matrix Cauchy the same is true
of its slot type. The first slot rule, with $h$ first, gives
$\mu_1-3=n$, since $C$ still has degree $n$ at $h$.
Here we use that a space killed by all raises into one slot is stable
under changes of the remaining slots, and a highest vector there is
globally highest.

Two identities from the [triangle calculation](Triangle.md#2-the-triangle)
now read
$$
 E_{hu}E_{up}W_p=-U_p,\qquad
 (1-s_{hp})(E_{uh}+s_{uh})W_p=0.                                  \tag{1}
$$
For the first, $[R_h,E_{hu}]=R_u$, $R_h T=E_{up} W_p$.
For the second, the calculation with $R_h R_p R_u$ uses only alternation
and $BF=0$. In particular it holds before making any assumption about
three equal cofactors.

Finally the signed maximal minors satisfy $\sum_{j=1}^n \partial_j p_j=0$,
a vector identity by repeated rows. Apply $x_h\cdot\sum_j \partial_j p_j$
to $H$. The term at $h$ is $nC$ while the other terms have the
opposite sign in our convention. Consequently
$$
             \sum_{p\in M} E_{hp} A_p=n C,\qquad
             \sum_{p\in M} E_{up} B_p=n V.                            \tag{2}
$$
The latter follows by applying $D_{u,M}$ to the former.

## 2. A three-slot identity

For each $p\in M$ we claim
$$
             E_{up}B_p=\left(\frac92-\frac12 E_{up}E_{pu}\right)V.     \tag{3}
$$
Restrict the slot representation to $u,h,p$ and twist by $\det^{-D}$.
Since $D$ is even this leaves swaps unchanged. The weights of $W_p$
and $U_p,B_p$ become respectively $(0,1,0)$ and $(0,2,-1)$.
The largest part on this triple is at most $n-D=2$, by the common
letter type $\mu-(3^m)$ and interlacing. Work in each irreducible
summand. If its largest part is less than two then $U_p=B_p=0$.
Otherwise the type is
$$
                  (2,t,-1-t),\qquad t=0,1,2 .
$$
On the slice of $h$-degree two the $u,p$ type is $(t,-1-t)$
by the first slot rule.

Use the [three-slot polynomial model](../critical-factor/Pair.md#1-one-receiver)
in bidegree $(2-t,1+2t)$, with determinant twist $t$. Thus
$T_i=X_iY_i$, $\sum T_i=0$, $E_{ij}=X_i\partial_{X_j}-Y_j\partial_{Y_i}$
and a swap acts by $(-1)^t$ times permutation. Abbreviate $W=W_p$
on this summand.

* For $t=0$ write $W=X_h(aT_h+bT_p)$.
  Then $(E_{uh}+s_{uh})W=X_u(a T_h+(2b-a)T_p)$.
  Symmetry in $h,p$ forces $a=b$, giving $W=-aX_h T_u$
  and $B_p=0$.
* For $t=1$ write $W=Y_uY_p(aT_u+bT_p)$.
  Here $(E_{uh}+s_{uh})W=Y_hY_p(a T_h+(2a-2b)T_p)$.
  Antisymmetry of the displayed polynomial in $h,p$ forces $3a=2b$.
  We get $E_{up}W=Y_p^2((b-2a)T_u-bT_p)$, hence by (1)
  $$
          U_p=(2a-b) X_hY_uY_p^2,\qquad B_p=b X_hY_uY_p^2=3 U_p.
  $$
* For $t=2$ take the generator $W=Y_u^2 Y_hY_p^2$.
  Then $U_p=-2Y_u^2Y_p^3$, $B_p=-Y_u^2Y_p^3=\tfrac12 U_p$.

On $U_p$ the two-slot string gives $E_{pu}E_{up}$ eigenvalue
$t(t+2)$. Thus the $t=0$ part of $V$ vanishes. The other two
eigenvalues of $E_{up}E_{pu}$ on $V$ are $3,8$, giving exactly
the multipliers $3,\tfrac12$ in (3).

## 3. Incompatible bounds

Sum (3) and use (2). Since $n=m+1$, we obtain
$$
 \sum_{p\in M}E_{up}E_{pu} V=(7m-2)V,\qquad
 \sum_{p\in M}E_{pu}E_{up} V=(4m-2)V.                                 \tag{4}
$$
For the second equality use the degrees $m,m-3$ at $u,p$ on $V$.

Set $V_p=E_{up} V$. Its $u$-degree is $m+1=n$, so $E_{uj}V_p=0$
for every $j\in M$ by the width bound on the letter type.
Applying $E_{up}$ to the second equality in (4) and commuting gives
$$
                 (4m-2)V_p=(m+1)V_p-\sum_{j\in M} E_{jp} V_j .
$$
Take the factorial inner product with $V_p$ and sum. In the $m$
letter coordinates $x_{j\ell}$,
$$
 \sum_{p,j\in M}\langle V_p,E_{jp}V_j\rangle
     =\sum_{\ell=1}^{m}\left\|\sum_{j\in M}x_{j\ell}V_j\right\|^2
        -m\sum_{p\in M}\|V_p\|^2 .
$$
Indeed $E_{jp}=\sum_\ell\partial_{p\ell} x_{j\ell}-m\delta_{jp}$,
where the products denote composition. A nonzero tuple would force
$4m-2\le2m+1$, impossible. Thus $V_p=0$ for all $p$, and (4)
gives $V=0$.

Now $E_{up} U_p=0$ leaves only $t=0$ on the slice in Section 2.
All three cases give $B_p=0$. Since $B_p=D_{u,Z} E_{hp} A_p$,
critical injectivity for the symmetric donors in $Z$ again gives
$E_{hp} A_p=0$. Equation (2) implies $n C=0$, the desired
contradiction. $\square$
