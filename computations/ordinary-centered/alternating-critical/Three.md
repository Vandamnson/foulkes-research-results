# Three receivers and two omitted alternating slots

Let $d\ge3$ be odd. Write $A$ for a polynomial alternating on $d+1$ slots, of degree $d$ in each. Suppose $D_{z,[d+1]}A=0$ for a fresh $z$, where $D_{z,J}=\prod_{i\in J}E_{zi}$, $E_{zi}=z\cdot\partial_{x_i}$. Delete two slots $x,y$ and let $I$ be the other $d-1$ slots.

**Lemma.** For three fresh receivers $u,v,w$,
$$
                  D_{w,I}D_{v,I}D_{u,I} E_{xy} A=0 .                 \tag{1}
$$
This is an assertion about the derivative. The same claim for the original polynomial would fail on the determinant power.

## 1. A local problem

Put $Y=D_{w,I}D_{v,I}D_{u,I}A$. For each receiver $i$ we have $E_{ix}E_{iy}Y=0$, by performing the common transfer to $i$ first. Twist the five slots by $\det^{-d}$. In this convention $Y$ has weights
$$
                (0,0,-1,-1,-1)
$$
and is symmetric in $x,y$ and alternating in $u,v,w$. Both characters are important. Before twisting the three receivers are symmetric because the products commute.

Suppose $P>0$ is maximal such that $L=E_{xy}^P Y\ne0$. By the [one-receiver calculation](../critical-factor/Pair.md#1-one-receiver), $P$ is even. For every receiver $i$ the type on $x,y,i$ of $L$ is $(P,0,-P-1)$. Indeed the highest possible power on each nonzero projection of $Y$ is the first part of its three-slot type, and the corresponding power is nonzero on that projection. Each projection commutes with the pair operation. This argument in rational representations follows from the same traceless model, or by a common even determinant twist.

The slot $x$ is now at the largest weight on each triple. All raises into $x$ therefore kill $L$, including the raise from $y$. By branching at $x$ the types on the remaining four slots have largest part at most $P$, and
$$
                    (y,i)\quad\text{has type}\quad(0,-P-1).          \tag{2}
$$
We recall that in an irreducible representation the space killed by all raises to the first slot has that slot at the largest part and has the remaining type obtained by deleting that part. A highest vector for the remaining slots in this space is globally highest.

## 2. A constraint on successive rows

Use $C_B=\sum_{i,j\in B}E_{ij}E_{ji}$, the quadratic Casimir for the slots in $B$. We use the [conditional Casimir argument](../three-donors/Overlap.md#1-a-conditional-casimir-test) in the following form. Suppose the types on a block $B$ and on $B+i+j$ are fixed. Suppose also that on $B+i$ and $B+j$ the vector is supported on a single specified type in each case. Then the row on $B+i$ is the only interlacing row of its size between the two fixed types.

Indeed $C_{B+i+j}-C_{B+i}-C_{B+j}+C_B$ acts by a scalar on the vector. This operator equals $E_{ij}E_{ji}+E_{ji}E_{ij}$. In the Gelfand–Tsetlin basis in the order $B,i,j$, a legal one-box move in the middle row gives a nonzero off-diagonal coefficient. To see this, first lower the decreasing entry, then raise the increasing entry. Each move is legal by the independent interlacing intervals for the entries, and its coefficient is nonzero by [Molev, Theorem 2.3](https://arxiv.org/pdf/math/0211289#page=11). The two products differ only by a diagonal operator. Prefixes inside $B$ do not mix. A second interlacing row of the prescribed sum would allow such a move, contradicting the scalar action.

First take $B=\{y\}$ and any two receivers $i,j$. Project to a fixed three-slot type. The two pair labels (2) are preserved. Write the top row as
$$
                 (a,-h,-P-1-b),\qquad h+b=a+1,
                 \qquad a,b\ge0,\quad 0\le h\le P+1 .
$$
If $1\le h\le P$, the row $(-1,-P)$ would also interlace. If $a,b>0$, the row $(1,-P-2)$ would do so. This leaves
$$
                      (0,0,-P-2),\qquad(P,-P-1,-P-1).
$$
On the first type, the dual symmetric power of degree $P+2$, the indicated weight is represented by $Y_y^P Y_iY_j$ in dual coordinates. It is symmetric in $i,j$, so it cannot occur. Thus every triple $y,i,j$ has the second type.

Next take $B=\{y,u\}$, $i=v$, $j=w$, and project to a fixed four-slot type. By interlacing with $(P,-P-1,-P-1)$, the width bound of Section 1 and the weight sum, this type is
$$
                      (P,z,-P-1,-P-2-z),\qquad -1\le z\le P .
$$
The required middle row $(P,-P-1,-P-1)$ is never unique. If $z<P$, replace it by $(P-1,-P,-P-1)$. At $z=P$, replace it by $(P,-P,-P-2)$. Both replacements interlace with the fixed pair $(0,-P-1)$ and the respective top row, since $P\ge2$. This is the contradiction. Hence $E_{xy}Y=0$, and (1) follows by commutation. $\square$
