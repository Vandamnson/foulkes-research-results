# A path on two edges

Use $n\ge5$ slots of degree $n$, with the alternating polynomial $F$, the map $B=B_n$, and the signed determinant derivatives
$p_i=(-1)^{i-1}\det(\partial_{[n]-i})$ as in [the three-cofactor proof](../adjacent-cofactors/Proof.md) in $n-1$ letter coordinates. We work under $BF=0$.

Fix distinct $h,p$. Put
$$
 \begin{gathered}
       d=n-2,\quad L=[n]-\{h,p\},\quad M=[n]-h,\qquad
       H=p_h^2F,\quad K=p_h p_p F,\\
       S=D_{u,L}H,\qquad Z=D_{u,L}K,\qquad T=D_{u,M}H=E_{up}S .
 \end{gathered}
$$
On $L$ both $H$ and $K$ are alternating of degree $d$.
The map $B_d$ in the next formula uses the slots of $L$, with $h,p$ as spectators.

## 1. The identity

We have
$$
             E_{uh}S=(1+s_{uh})E_{up}Z+s_{up} B_d K.                  \tag{1}
$$
Apply $p_h [h,p]$ to $BF=0$, where $[h,p]$ denotes the differential $p_h$ with column $p$ replaced by $\partial_u$. Its $u$ column, when it hits a transfer coefficient, restores $p_h$ on choosing donor $p$, gives $-p_p$ on choosing donor $h$, and gives zero for any other donor. This gives $E_{uh}S-E_{up}Z$ on the initial term.

For the terms involving swaps, move each swap to the outside, interchanging the labels in the two determinants.

* At $h$, the pair of derivatives becomes $p_h,-p_p$. This gives $-s_{uh}E_{up}Z$.
* At $p$, it becomes $[h,p],p_h$. Only donor $h$ can supply the column, so this gives $-s_{up}Z$.
* At $i\in L$ both derivatives need a column from the transfers. In the first only donor $h$ is possible. The second must then take donor $p$. More explicitly, write the columns in the order of $p_h$. In its first copy the position $i$ is filled by $h$, giving $-p_i$. In the second copy the positions $i,p$ are filled by $p,i$, giving $-p_h$. Thus the result is
  $$
                 s_{ui}D_{u,L-i}(p_h p_i F)
                  =-s_{up}s_{ui}D_{u,L-i}K,
  $$
  by $p_h p_i F=-s_{pi}K$ and $s_{ui}s_{pi}=s_{up}s_{ui}$.

Summing proves (1). Since $s_{hp}K=-K$, the last term is alternating in $u,h$. Its complementary projection is symmetric. Thus
$$
 \begin{aligned}
  B_d K&=\tfrac12(1-s_{ph}) E_{ph}s_{up} S,\\
  (1+s_{uh})E_{up} Z&=\tfrac12(1+s_{uh})E_{uh} S .                    \tag{2}
 \end{aligned}
$$
The [square identity](../adjacent-cofactors/MarkedSquare.md#1-a-repeated-cofactor) says $E_{uh}T+s_{uh}T=0$, so $T=0$ for odd $n$. In this case the equal $u,p$ degrees of $S$ and $E_{up}S=0$ give the pair type $(d,d)$ if $S\ne0$. Hence $s_{up}S=-S$. In particular
$$
                 B_d K=-\tfrac12 D_{u,L}(1-s_{ph}) E_{ph} H
                                \qquad (n\text{ odd}).                \tag{3}
$$

## 2. Distinct omissions

Suppose $p_i^2 F=0$ for all $i$. The second identity in (2) gives
$$
                      (1+s_{uh}) W=0,\qquad W=E_{up}Z .
$$
But $p_h p_p BF=0$ gives $E_{uh} W=0$.
Indeed in the term with swap $s_{ui}$, each cofactor becomes
$\pm p_i$ after moving the swap outside and supplying any required column from a donor. If both require a column, they use different donors. This leaves a factor $p_i^2 F=0$.

On $u,h$ in $W$ the degrees are both $d+1$. Thus the opposite transfer also vanishes and $s_{uh}W=(-1)^{d+1} W$.
At odd $n$ we obtain $W=0$. Every transfer defining $W$ is strict, including the final transfer from degree $d+1$ into degree $d$. Therefore $K=0$. Both distinct and coincident pairs of maximal derivatives now kill $F$.
For a highest type with $\mu_{n-1}\ge2$ this proves $F=0$ by
[successive adjoint minors](../adjacent-cofactors/MarkedSquare.md#2-a-path-with-three-edges).
