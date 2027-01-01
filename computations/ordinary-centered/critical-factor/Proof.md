# Equations of degree one above the form degree

Research draft of 1 January 2027, developed with OpenAI Codex. Independent mathematical review and formal verification are pending. All vector spaces are over $\mathbb C$.

For $d\ge1$ let
$$
 J_{d+1}(d;V)=\{F\in S^{d+1}((S^d V)^*):
     F(uR)=0\text{ for all }u\in V,\ R\in S^{d-1}V\}.
$$
We ask how early an equation can vanish on the forms having **one** linear factor. The elementary transfer argument excludes all nonzero equations through degree $d$.

**Theorem.** The following hold.

1. For odd $d$, $J_{d+1}(d;V)=0$ in every dimension.
2. For even $d$, the part of $J_{d+1}(d;V)$ with exactly $d+1$ rows is precisely $\mathbf S_{(d^{d+1})}V^*$, with multiplicity one when $\dim V\ge d+1$.
3. For even $d$ no part of the kernel has at most $\min(5,d)$ rows. In particular through five variables the only possible equations in this degree are the rectangle in part 2. By part 2, the classification is complete in every dimension for $d=2,4$.
4. The rectangle also gives the entire kernel in arbitrary dimension for $d=6,8$. This last step uses finite calculations over prime fields.

Here row counts refer to the partitions in the polynomial alphabet $V^*$. We use the usual matrix convention for the columns and the slot operators. The rectangle consists of the span of determinant powers in $d+1$ slots under changes of the letter coordinates. It is present because each term trying to extract a common letter from all $d+1$ slots must use the same determinant twice.

These conclusions concern a locus that includes the completely split forms. They do not establish the ordinary Foulkes inequality or injectivity on fully split forms.

## 1. Polarization

Write $f(x_0,\ldots,x_d)=\widetilde F(x_0^d,\ldots,x_d^d)$ using the multilinear polarization. This is a symmetric polynomial of degree $d$ in each labelled vector. Write $E_{u,x}=u\cdot\partial_x$. The equation condition is exactly
$$
                    \prod_{i=0}^d E_{u,x_i} f=0
$$
for a new vector $u$. Indeed the cofactor arguments can all be polarized independently and tested on pure powers. The same argument in degree at most $d$ gives injectivity since each new transfer moves a letter from a strictly larger degree to a smaller one, by the two-slot strings.

For $1\le r\le d$, put
$$
 Z_r(x;w_1,\ldots,w_r;z_1,\ldots,z_d)=
 \widetilde F(x^d,w_1\cdots w_r z_1^{d-r},\ldots,
                      w_1\cdots w_r z_d^{d-r}).
$$
This is the result, up to a nonzero scalar, of extracting $r$ common letters from the last $d$ donors. Each $E_{w_i,x}$ kills it because the polarization then has a common factor in every argument. At equal degrees the opposite transfer kills it too. By commutation all off-diagonal transfers among $x,w_1,\ldots,w_r$ kill it. Those slots therefore transform by the $d$th power of their determinant.

For odd $d\ge3$, take $r=2$. The interchange of $w_1,w_2$ both fixes and negates $Z_2$. Thus $Z_2=0$. The [two-factor theorem](../two-linear-factors/Proof.md) on the remaining $d$ donors of degree $d$, with $x$ as spectator, gives $f=0$. Every linear form already has a linear factor, settling $d=1$.

## 2. The rectangle and the rank bound

Suppose now $d$ is even. There are at most $d+1$ rows by Pieri. [Full-height descent](Descent.md) at $b=d,m=d+1$ proves part 2, even before imposing symmetry. In the symmetric space the rectangle occurs since its slot action is the even power of the determinant, and this weight has multiplicity one in the slot representation. A rectangular highest vector is the $d$th power of a maximal minor, which the extraction annihilates.

We next prove part 3. A label of length at most $n$ can be tested in dimension $n$, since its highest vectors use only those letters. For $d=2$ it suffices to use the fact that binary forms split over $\mathbb C$.

**Reduction to three factors.** For even $d\ge4$,
$$
                           Z_3=0\quad\Longrightarrow\quad f=0.     \tag{1}
$$
Indeed take the partial extraction with three receivers from just $d-1$ of the $d+1$ donors, leaving $x,y$ unchanged. Denote the result by $K$. Its receiver degrees are $d-1$ and each $E_{u,x}E_{u,y}$ kills it because every argument then shares $u$. The two free donors and the three receivers are separately symmetric. After taking an additional letter from $y$ into each receiver we obtain a nonzero constant times $Z_3$. By [the two-donor lemma](Pair.md), $K=0$. The [two-factor theorem with one degree of slack](../two-linear-factors/Proof.md) applies to the $d-1$ donors of degree $d$, since $d-(d-1)+2=3$. This proves (1).

The [endpoint obstruction](Endpoint.md) proves $Z_{n-1}=0$ in dimension $3\le n\le d$, together with $Z_{n-2}=0$ if $n$ is odd. This gives $Z_3=0$ in dimension four for all even $d\ge4$, and in dimension five for all even $d\ge6$. By (1) these are enough for part 3.

## 3. Four receivers

For even $4\le d\le 8$, leave three donors $x_1,x_2,x_3$ untouched. Extract four common letters $w_1,\ldots,w_4$ from the other $d-2$ donors, and call the result $K$. This operation is injective by the [two-factor theorem](../two-linear-factors/Proof.md) since $d-(d-2)+2=4$. Each $w_i$ has degree $d-2$. The two sets of slots are separately symmetric and
$$
                 E_{u,x_1}E_{u,x_2}E_{u,x_3}K=0
                       \qquad (u=w_1,\ldots,w_4).
$$
The old residual variables are spectators in these conditions.

The [four-receiver calculation](Four.md) proves that every supporting type of the seven slots has first part at most $d$. Since each $x_i$ has already reached this weight, all $E_{x_i,x_j}$ with $i\ne j$ kill $K$. These operators commute with the extraction, which can be cancelled since the degrees of the treated donors are unchanged. Hence $E_{x_i,x_j} f=0$. Every pair can be left untouched. Thus $f$ has the determinant character on its $d+1$ slots. By matrix Cauchy this proves part 4.

The finite calculation does not give a general argument at larger even degrees. In particular these results leave open the one-factor question for even $d\ge10$ in lengths $6,\ldots,d$.
