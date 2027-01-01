# One full column and three cofactor slots

Work over $\mathbb C$ at adjacent orders $a=n,b=n+1$. Use
the [determinant reduction](../alternating-recovery/Recovery.md#3-two-maps-with-a-common-obstruction)
for $\lambda_n=1$. Write $\mu=\lambda-(1^n)$, $q=\mu_{n-1}$, and
choose the letter space of dimension $n-1$. Let $F$ be a highest polynomial
of type $\mu$, alternating on the $n$ slots of degree $n$.
For $E_{ij}=X_i\cdot\partial_{X_j}$ put
$D_{u,M}=\prod_{j\in M}E_{uj}$ where $u$ is a fresh slot.
Write $s_i$ for interchanging $u,i$ and set
$$
             B F=D_{u,[n]}F+\sum_i s_i D_{u,[n]-i}F .
$$

For odd $n\ge5$ and $q\ge3$ we prove $F=0$ under $BF=0$.
In even order Section 1 gives the square identity used throughout the
[proof](Proof.md), and Section 2 gives the three-slot relation used
[for distinct omissions](SquarefreeThree.md).

## 1. A repeated cofactor

Assume $BF=0$. Write $[i,j]$ for the determinant of derivatives on
the output slots other than $i,j$, in any fixed order. Thus $[u,h]=p_h$
up to sign. Apply $[u,h]^2$ to $BF$. At any swapped term indexed by
$i\ne h$ the two columns of derivatives at $i$ must hit coefficients
of distinct transfers from old slots into $i$, since the initial
polynomial there omits $i$. Each hit replaces its determinant column
by derivatives on the donor. All donors except $h$ already occur in
that determinant, since $u$ is not a donor. Thus the term vanishes.

Put $D=n-2$, $M=[n]-h$, $H=p_h^2 F$ and $T=D_{u,M} H$.
The determinants commute with all transfers in the two surviving
terms, and with $s_h$. Hence
$$
                          E_{uh}T+s_h T=0 .                            \tag{1}
$$
Here $T$ has degrees $D+1,D+2$ at $u,h$. On $s_h T$ the operator
$E_{uh}s_h$ has eigenvalues $(-1)^j(D+2-j)$, $0\le j\le D+1$,
by the two-slot strings. Thus for odd $n$ equation (1) gives $T=0$.

The letter type of $H$ is $\mu-(2^{n-1})$ by determinant covariance.
If $q\ge3$ it has length $n-1=D+1$. Holding the slot $h$ apart, each
letter type of the $D+1$ remaining slots has at least $D$ rows by
Pieri. These slots have common degree $D$. When $D$ is odd, $T=0$
excludes height $D$ by the [critical height theorem](../critical-height/Height.md#1-what-the-transfer-detects).
By [full-height descent](../critical-factor/Descent.md) the only remaining
type is $(D^{D+1})$. In our $m=n-1$ letters this forces
$$
                      H=c\,x_{h1}^n \det(X_M)^D ,
$$
where $X_M$ has the variables of $M$ as columns. Indeed the
determinant power realizes the entire remaining type on $M$,
and highest weight forces a pure first power in the slot $h$.

Suppose $c\ne0$ and choose $j\in M$. Then $p_j^2 H\ne0$.
To see this, put $Z=M-j$, and write $\Delta$ for the determinant
on $Z$ in letter coordinates $2,\ldots,m$. In $H$ the coefficient
of $x_{j1}^D$ is $\pm c\,x_{h1}^n\Delta^D$.
Both derivatives at $h$ must use the first letter. Thus on this
coefficient the other derivatives give
$\det(\partial_{Z,2\ldots m})^2 \Delta^D$, which is nonzero by
factorial pairing with $\Delta^{D-2}$.

However $p_j^2 H=p_j^2 p_h^2 F$ is alternating on $h,j$.
It uses only the first letter at $h$ and hence also only the first
letter at $j$, with the same degree $n-2$. This is impossible.
Consequently $p_h^2 F=0$ for every $h$ in the odd case.

## 2. A path with three edges

Now suppose $n$ has either parity, $q\ge3$, and $p_i^2 F=0$ for all
$i$. If $F\ne0$ some $H=p_p p_h p_t F$ is nonzero for three distinct
slots $S=\{p,h,t\}$. Indeed while the last letter weight is positive
the highest polynomial belongs to the ideal of maximal minors, by the
initial-minor realization of highest vectors. Some adjoint minor then acts
nontrivially by the factorial inner product. The result is still highest
by covariance, so this works for three steps, and repeats are excluded.
From now on put $D=n-3$, $M=[n]-S$ and $Z=D_{u,M}H$. The $D$ donors in
$M$ have degree $D$, so $Z\ne0$ by strict transfers.

Apply $[u,p][u,h][h,t]$ to $BF$. On every swapped term indexed by
$i$ the first two determinants both become the old cofactor omitting
$u$ in the initial polynomial on the slots other than $i$. Indeed a
determinant not using $i$ already has this form. One using $i$ must
take that column from the only possible donor absent in the determinant,
exactly as in Section 1. All derivatives at other slots commute with
the transfers into $i$. Thus all swapped terms vanish. On the unswapped
term only $[h,t]$ needs a column from a donor, either $h$ or $t$.
Taking $t$ gives a repeated cofactor omitting $h$, and taking $h$ gives
the cofactor omitting $t$. We conclude that
$$
                      E_{up} E_{ut} Z=0 .
$$
This holds for every distinct pair $p,t\in S$ by choosing the middle
slot $h$ as needed.

In $E_{up}Z$ the degrees at $u$ and at each of $h,t$ equal $D+1$.
Both transfers into $u$ kill this polynomial, so their opposites
kill it too by the factorial inner product. Commuting gives
$E_{ht} E_{up}Z=0$. As $E_{ht}$ commutes with the transfers defining
$E_{up} Z$, and the final transfer from $p$ is strict as well, we obtain
$$
                          E_{ht}H=0\qquad (h\ne t\in S).
$$
Thus $H$ transforms by $\det^{D+1}$ on $S$. It is symmetric on $S$ since
$F$ alternates and three cofactors contribute the cubic power of the
permutation sign (use signed omissions to see this). For odd $n$ the
exponent $D+1=n-2$ is odd, giving a contradiction. This proves the
odd case.
