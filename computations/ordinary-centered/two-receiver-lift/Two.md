# Four or five full columns in the Foulkes comparison at gap two

Research draft of 22 December 2026. Independent review and formal verification are pending.

## 1. The comparison

**Theorem.** Let $b=a+2$ and $\lambda\vdash ab$. Write $t=4$ for even $a$ and $t=5$ for odd $a$. In characteristic zero,
$$
       \boxed{\qquad
        \lambda_a\ge t\quad\Longrightarrow\quad
        [S^a(S^b V)]_\lambda\le [S^b(S^a V)]_\lambda .
       \qquad}                                                        \tag{1}
$$
Here brackets mean stable Schur multiplicities. Partitions with more than $a$ rows have zero source by Pieri. Thus the substantive case has exactly $a$ rows with at least $t$ boxes in each.

The [December 14 argument](../disjoint-transfer/README.md) gives six full columns at this gap. We use the same method of recovering transfers after averaging by taking a coefficient in a matrix of variables. The change is in how the two receivers interact. For even $a$, leaving a single unused donor after the first transfer gives an equation at odd degree for the second transfer. An exchange between the unused slot and a donor then forces invariance under all determinant-one changes of the old slots. For odd $a$, two unused donors suffice by using a commutator with a donor of smaller degree.

## 2. Two independently chosen sets of donors

Use $a$ letters, sufficient by stability. Denote the old covector slots by $x_1,\ldots,x_a$, the receivers by $u,w$, and the old determinant by $\Delta=\det(x_1,\ldots,x_a)$. Set
$$
             d=b-t,\qquad s=t-3,\qquad m=d+1=a-s .
$$
Thus $d$ is even, and $s$ is respectively one or two. The cases $d=0$ are covered in Section 5. For $d>0$, multiplication by $\Delta^t$ identifies the residual type $\mu=\lambda-(t^a)$ in old degree $d$ per slot with the type $\lambda$ in old degree $b$, up to determinant twist. This follows by shifting both Schur labels in the matrix Cauchy decomposition. A symmetric input of the specified type therefore has the form $\Delta^t F$ where
$$
              \sigma F=\operatorname{sgn}(\sigma)^t F
                      \qquad(\sigma\in\mathfrak S_a).
$$

For slots $v,z$ set $E_{vz}=v\cdot\partial_z$, using indices for the corresponding old slots. Write $D_{v,A}=\prod_{i\in A}E_{vi}$ on a subset of donors, and put
$$
      G_{AB}=D_{w,B}D_{u,A},\qquad |A|=|B|=m .
$$
All factors in $G_{AB}$ commute. We will use the following common kernel calculation.
$$
 \begin{aligned}
      \text{If }G_{AB}F=0\text{ for every such } A,B,
        \quad
       F&\in\mathbb C\Delta^d &&(a\text{ even}),\\
       F&=0 &&(a\text{ odd}).
 \end{aligned}                                                         \tag{2}
$$
First we show why these independent tests can all be used in **one** target copy.

Let $\Delta_i(v)$ replace column $i$ of $\Delta$ by $v$ in place. For each ordered pair $A,B$ set
$$
  P_{AB}=\Delta^{t-2s}
                  \prod_{i\notin A}\Delta_i(u)
                  \prod_{j\notin B}\Delta_j(w).
$$
The exponent $t-2s$ is nonnegative. With normalized permutation averages, use the map
$$
     \mathcal T(\Delta^t F)=\sum_{A,B}
              \operatorname{Av}_{\mathfrak S_b}\big(P_{AB}\,G_{AB}F\big).
                                                                         \tag{3}
$$
At each old slot $i$ the combined degree is
$d-\mathbf1_{i\in A}-\mathbf1_{i\in B}+t-\mathbf1_{i\notin A}-\mathbf1_{i\notin B}=a$.
At each new slot it is $m+s=a$. The $t$ determinants restore the required twist, so (3) is equivariant with values in the ordinary target.

**Recovery.** Substitute $u=\sum_i p_i x_i,\ w=\sum_i q_i x_i$ with independent variables $p_i,q_i$. Divide by $\Delta^t$ and take the coefficient of $\prod_i p_i q_i$ of old multidegree $(d^a)$. Call this procedure $R$ on the image of (3). After substitution each permuted determinant is $\Delta$ times a polynomial in $p,q$ alone by matrix multiplication, so the division is polynomial. A term sending a receiver role of $G_{AB}F$ to any old position has degree at least $m>d$ there even after the division. It contributes zero.

On the term with no permutation the determinant quotient is exactly
$\prod_{i\notin A}p_i\prod_{j\notin B}q_j$. Taylor expansion sends one letter from $u$ back to each $i\in A$ and one from $w$ to each $j\in B$. These are the adjoint transfers in the Fischer product, where squared monomial norms are products of exponent factorials. Each selected exponent is one, so there is no additional factorial. The result is $G_{AB}^*G_{AB}F$.

Exchanging $u,w$ just exchanges the two rows of auxiliary variables. An old permutation contributes its sign to power $t$ from the determinant and permutes the recovered slots. In the inner product with $F$ the signs cancel by its prescribed symmetry. Exactly $2a!$ permutations preserve the two groups of slots. Consequently
$$
       \left\langle F,R\mathcal T(\Delta^t F)\right\rangle
                   =\binom b2^{-1}\sum_{A,B}\|G_{AB}F\|^2 .          \tag{4}
$$
Thus it suffices to prove (2) and treat the one possible rectangle separately.


## 3. One unused slot for even $a$

For any pair of slots,
$$
      E_{vz}^*=E_{zv},\qquad
      \|E_{vz}H\|^2-\|E_{zv}H\|^2
                          =(\deg_z-\deg_v)\|H\|^2 .                  \tag{5}
$$
The identities follow by adjunction and commutation. A transfer is injective if the donor degree exceeds the receiving degree. At equal degrees vanishing in one direction implies vanishing in the other.

Assume the common vanishing in (2). Here $a=d+2$ and $F$ is symmetric. Fix distinct indices $j,i$, write $A=[a]\setminus\{j\}$, and put
$$
                 G=D_{u,A}F,\qquad I=A\setminus\{i\},\qquad
                 H=D_{w,I}G .
$$
The degrees at $w,j$ in $H$ are both $d$. Since either $j$ or $i$ can complete $I$ to a set $B$ of size $d+1$, we have
$$
          E_{wj}H=E_{wi}H=0 .
$$
By (5) we have $E_{jw}H=0$. The commutator $[E_{jw},E_{wi}]=E_{ji}$ therefore kills $H$. Neither $j$ nor $i$ is in $I$, giving
$$
                        D_{w,I} E_{ji}G=0 .                           \tag{6}
$$

The $d$ slots of $I$ are symmetric of degree $d-1$ each in $E_{ji}G$. The [odd-degree transfer theorem](../four-slot-transfer/Four.md#1-statements) says that transfer from all $c+1$ symmetric donors of odd degree $c$ to one empty receiver is injective. Use it with $c=d-1$, treating all other variables as coefficients. For $c=1$ this is polarization of a symmetric bilinear form. This step gives
$$
                              E_{ji}G=0 .                            \tag{7}
$$

Now $j,i$ have degrees $d,d-1$ in $G$. The two-slot highest subspace killed by $E_{ji}$ is the type $(d,d-1)$. On it
$$
                          E_{ij}G=(-1)^{d-1}s_{ij}G=-s_{ij}G .       \tag{8}
$$
Indeed the polynomials $[x_j,x_i]_{12}^r x_{j,1}^{d-r}x_{i,1}^{d-1-r}$ are highest for the multiplicity-free two-row decomposition, with the bracket the first two-coordinate minor. Only $r=d-1$ is killed by $E_{ji}$, and (8) follows on that polynomial by differentiation. The same equality holds on all its translates.

Put $A'=(A\setminus\{i\})\cup\{j\}$. Symmetry gives $s_{ij}G=D_{u,A'}F$. On the other hand $[E_{ij},E_{ui}]=-E_{uj}$ gives
$$
                  E_{ij}G=D_{u,A} E_{ij}F-D_{u,A'}F .
$$
Comparing with (8) yields $D_{u,A} E_{ij}F=0$. This time the transfer is strictly injective. First use the $d$ donors of $I$, each of degree $d$, and finish with $i$ of degree $d+1$. Thus $E_{ij}F=0$ for every $i\ne j$. The elementary shears generate $\mathrm{SL}_a$ on the columns, so $F$ is a multiple of $\Delta^d$, as is seen on invertible matrices by homogeneity. This proves the even case of (2).

## 4. Two unused slots for odd $a$

Here $a=d+3$ and $F$ is alternating. Fix $A$ of size $d+1$, write its complement as $\{j,k\}$ and again put $G=D_{u,A}F$. For $i\in A$ choose $I$ of size $d$ consisting of $k$ and $d-1$ members of $A$ other than $i$. As above $H=D_{w,I}G$ satisfies $E_{wj}H=E_{wi}H=0$ and $\deg_w H=\deg_j H=d$. The same commutator gives $D_{w,I}E_{ji}G=0$. This time $D_{w,I}$ is strictly injective by (5). Use the $d-1$ common donors of degree $d-1$ first, then $k$ of degree $d$. Thus $E_{ji}G=0$. Since $j$ is outside $A$, this says
$$
      D_{u,A} E_{ji}F=0\quad
       \text{for all } |A|=d+1,\quad j\notin A,\quad i\in A .        \tag{9}
$$

Fix distinct $i,j$ and choose two further distinct indices $p,q$. Let $L$ be all old indices except $j,p,q$, so $|L|=d$ and $i\in L$. In $K=D_{u,L} E_{ji}F$ the three degrees at $u,p,q$ are $d$. By (9), $E_{up}K=E_{uq}K=0$. As before this gives $E_{pq}K=0$. Move $E_{pq}$ past $D_{u,L}$ and cancel the latter by (5), starting at $i$ of degree $d-1>0$ and then using $d-1$ donors of degree $d$. We obtain
$$
                              E_{pq} E_{ji}F=0 .
$$
Since $p,q$ have equal degree $d$ in $E_{ji}F$, that polynomial transforms under changes of those two slots by the $d$th determinant power. Their swap therefore acts by $+1$ as $d$ is even. It also acts by $-1$ since $F$ is alternating and the indices are disjoint. Thus $E_{ji}F=0$ for all $i\ne j$. The only possibility is a multiple of $\Delta^d$, which is symmetric. Hence $F=0$.

## 5. The rectangle and the endpoints

The rectangular source at $(b^a)$ has multiplicity one for even $b$ and zero for odd $b$ by the determinant model. For even $b$, pair the $b$ slots into $b/2$ pairs. For each pair take the square of the determinant omitting the two slots in that pair. Multiply the squares and average over all permutations. Each slot has degree $2(b/2-1)=a$ and the determinant character has exponent $b$. The polynomial is nonzero because for generic real columns all the squared minors are positive. This gives the required copy.

When $d=0$ the hypothesis leaves only this rectangle. If $a=1$ the hypothesis is empty. Together with (2)–(4) this proves (1) at every $a$. The proof leaves open smaller last parts and does not assert injectivity of the canonical Foulkes–Howe map.
