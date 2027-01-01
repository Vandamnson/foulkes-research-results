# Three cofactor derivatives in the adjacent Foulkes comparison

Research draft of 1 January 2027, developed with OpenAI Codex. Proposed proof in characteristic zero. Independent mathematical review and formal verification are pending.

## 1. Statement

For $n\ge5$ and $\lambda\vdash n(n+1)$ with exactly $n$ rows, we propose
$$
  \boxed{\quad \lambda_n\ge2\ \text{or}\ \lambda_{n-1}\ge4
   \quad\Longrightarrow\quad
       [s_\lambda]h_n[h_{n+1}]\le [s_\lambda]h_{n+1}[h_n].\quad}
$$
This is a comparison of ordinary multiplicities. The [two-full-column result](../four-slot-transfer/Four.md#1-statements)
already gives the first range. It is also stated in [Liu, Theorem C](https://hexagonmath.org/pdf/2612.05491v1#page=2).
Here we address the second range when $\lambda_n=1$.
For example the statement covers
$(n+4,(n+3)^{n-3},4,1)$ for every $n\ge5$, and allows an arbitrary distribution of the boxes above the two prescribed bottom rows.

The proof uses a different map from the canonical Foulkes–Howe map.
It leaves open the general comparison for the three bottom pairs
$(1,1),(2,1),(3,1)$, as well as the unrestricted problem at shorter
lengths and other gaps.

## 2. Removing the full column

Use $n$ old slots $x_i$ and one fresh slot $u$. Write
$E_{ij}=x_i\cdot\partial_{x_j}$, with $x_u=u$,
$D_{u,S}=\prod_{j\in S}E_{uj}$, and let $s_{ij}$ swap two slots.
Take $F$ alternating of degree $n$ at every old slot. Define
$$
                BF=D_{u,[n]}F+\sum_{i=1}^n s_{ui} D_{u,[n]-i}F.
$$

**Alternating theorem.** In $n-1$ letters, on every highest type
$\mu\vdash n^2$ with $q=\mu_{n-1}\ge3$, the map $B$ is injective.

Here is why the theorem suffices. A highest vector at
$\lambda_n=1$ in $n$ letters is a determinant times such an $F$,
of type $\mu=\lambda-(1^n)$. Its highest residual uses only $n-1$
letters. Put $V=\mathbb C^n$, $U=S^{n-1} V$, and
$$
 E=S^n V\otimes\bigwedge^n U,\qquad J=V\otimes\bigwedge^{n+1}U,\qquad
 jT=\langle u,T(u,x_1,\ldots,x_n)\rangle .
$$
The output $BF\in E$ is orthogonal to $jJ$.
Indeed its gradient in $u$ is
$$
           \sum_{i=1}^n(1+s_{ui})\partial_{x_i} D_{u,[n]-i}F,
$$
which has zero full alternation. Use the factorial inner product, in which
multiplication and differentiation are adjoint. Thus projection to
$E/jJ$ preserves $BF$. After restoring the determinant character,
this quotient embeds in the ordinary target by
[the alternating reduction, equation (11)](../alternating-recovery/Recovery.md#4-returning-to-the-ordinary-multiplicities).
This proves the required multiplicity comparison from the alternating theorem alone.

## 3. Proof of the alternating theorem

Work in $n-1$ letters. Write $p_i$ for the determinant of the
derivative columns on $[n]-i$, with sign $(-1)^{i-1}$ for increasing
order. Suppose $BF=0$.

1. **The square identity.** Fix $h$, put $H=p_h^2F$ and
   $T=D_{u,[n]-h}H$. Applying $p_h^2$ kills every swapped term
   except the one at $h$. Thus $E_{uh}T+s_{uh}T=0$.
   For odd $n$ this implies $T=0$. For even $n$ it implies
   $E_{hu}T=0$.
2. **Odd order.** [The square and path argument](MarkedSquare.md)
   excludes a nonzero $H$ by critical height and one more square of
   a different cofactor. If all squares vanish, a product of three
   distinct cofactors gives a determinant power with the wrong
   exchange sign. This proves the theorem for odd $n$.
3. **Even order, repeated factors.** First use
   [the two triangle identities](Triangle.md#1-three-columns), through
   equation (3) only. [The cubic argument](Cubic.md) retains the
   inhomogeneous term in (2) there. If $p_h^3 F\ne0$, one operator
   has eigenvalue $4m-2$ and an upper bound $2m+1$ on the proposed
   eigenvector, where $m=n-1$. The zero-vector case is eliminated
   separately. With the cubes gone, [the rest of the triangle calculation](Triangle.md#2-the-triangle)
   leaves only a standard representation on three slots.
   [One further omission](Double.md) uses the signed minor identity
   to exclude every $p_h^2p_p F$ with $p\ne h$.
   If $H\ne0$, its last letter part is $q-2\ge1$, so a further
   maximal minor derivative acts nontrivially on it. This follows
   from factorial adjunction and the initial-minor realization of
   highest vectors, as in [the path argument](MarkedSquare.md#2-a-path-with-three-edges).
   It contradicts the vanishing just proved. Thus every $p_h^2 F=0$.
4. **Even order, distinct factors.** If $F\ne0$, the same adjunction
   argument now gives three distinct nonzero successive omissions.
   The [path argument](MarkedSquare.md#2-a-path-with-three-edges)
   and [three distinct omissions](SquarefreeThree.md) give
   $(n-2)\|K\|^2\le(n-3)\|K\|^2$ for their nonzero product $K$
   applied to $F$. This is impossible.

This completes the proof. $\square$

An [alternative four-omission calculation](Squarefree.md) gives the final step directly at $q\ge4$ without the last norm comparison. The [checks](README.md) are supplementary. No finite case enumeration enters the proof.
