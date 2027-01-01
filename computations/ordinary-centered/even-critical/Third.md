# Three receivers at even degree

Let $d$ be even. Let $A$ be alternating on $d+1$ slots of degree $d$, in the kernel of the common extraction
$D_{w,J}=\prod_{i\in J}E_{wi}$ from all the slots $J$, with $E_{wi}=w\cdot\partial_{x_i}$.
Set $I=J-\{x,y\}$. Let $P\ge3$ be maximal with $g=E_{xy}^P A\ne0$.
For distinct fresh receivers write
$$
      G_2=D_{v,I}D_{u,I}g,\qquad G_3=D_{w,I}G_2.
$$
On the receiver and omitted slots twist the representation by $\det^{-d}$, subtracting $d$ from each coordinate. This preserves all exchanges since $d$ is even.

**Lemma.** $G_2$ on $C=\{x,y,u,v\}$ has only the types
$$
     \mathsf A=(P,0,0,-P-2),\qquad
     \mathsf B=(P,P,-P-1,-P-1).
$$
The projection of $G_2$ to $\mathsf B$ is in the kernel of $D_{w,I}$.

## 1. Pair restrictions

Use either $G_2$ or $G_3$, assuming it is nonzero. Before applying $E_{xy}^P$ the triple $x,y,i$ for any receiver $i$ has weights $(0,0,-1)$ and is killed by $E_{ix}E_{iy}$. Indeed the transfers to that receiver can be performed first. By the [one-receiver calculation](../critical-factor/Pair.md#1-one-receiver), with the alternating sign, $P$ is odd and the resulting vector is supported in type $(P,0,-P-1)$ on each such triple. In detail, each triple isotypic projection commutes with $E_{xy}$. Its largest nonzero power equals the first part on that component, so every component surviving $P$ steps has that first part.

All raises from these slots into $x$ now vanish and the residual pair $y,i$ has type $(0,-P-1)$. Thus the remaining block of $y$ and the receivers has first part at most $P$. The [conditional Casimir test](../alternating-critical/Three.md#2-a-constraint-on-successive-rows) applied on $y,i,j$ with any two receivers gives only
$$
            A_0=(0,0,-P-2),\qquad B_0=(P,-P-1,-P-1).
$$
Here both exchange signs are positive, so the parity exclusion from the odd-degree argument is unavailable. Inserting the highest $x$ proves the first assertion. In particular on $\mathsf A$ the type of $u,v$ is $(0,-2)$, and on $\mathsf B$ it is $(P-1,-P-1)$. This follows respectively from the dual symmetric power and the determinant twist of a symmetric power.

## 2. The mixed case

Consider $G_3$ and project to a type $\gamma$ on $y,u,v,w$ with nonzero $B_0$ component on $y,u,v$. By interlacing, the width bound and the sum of the weights it must be
$$
                \gamma=(P,z,-P-1,-P-2-z),\qquad -1\le z\le P.
$$
If $A_0$ cannot interlace $\gamma$, then all triples consisting of $y$ and two receivers have type $B_0$. This is impossible by the last step of the [same conditional Casimir argument](../alternating-critical/Three.md#2-a-constraint-on-successive-rows). The alternative interlacing rows there require only $P\ge2$. Thus $A_0$ must interlace too, which forces $z=0$.

For a block $H$ use $C_H=\sum_{i,j\in H}E_{ij}E_{ji}$, with the diagonal matrix units in the twisted convention. On a highest weight $\theta$ of length padded to $l$ this acts by
$$
                   c(\theta)=\sum_{j=1}^l\theta_j(\theta_j+l+1-2j),
$$
by commuting the raises to the right. Each $y,i$ contributes $3P+1$ off the diagonal, since $c(0,-P-1)=(P+1)(P+2)$ and the diagonal squares sum to $P^2+1$. Hence on this projection
$$
           C_{uvw}=c(\gamma)-P^2-3(3P+1)=2P^2+4P+9 .
$$
Every receiver triple label must interlace $\gamma$ and have sum $-3$. Write it as
$$
           (P+h+e-2,-h,-P-1-e),\qquad
                 h\ge0,\quad e=0,1,\quad h+e\le2 .
$$
Subtracting the required scalar from its Casimir gives
$$
\begin{array}{c|rrrrr}
 (h,e)&(0,0)&(1,0)&(2,0)&(0,1)&(1,1)\\ \hline
 \text{difference}&-2(P+3)&-6&2(P-1)&2(P-1)&4P .
\end{array}
$$
None vanishes. Thus $G_3$ has zero $B_0$ projection on $y,u,v$. The last extraction commutes with all operators on $C$. Since $G_2$ on $\mathsf B$ has precisely this triple type, the second assertion follows. $\square$
