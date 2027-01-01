# Internal review of the missing-scalar construction

A separate model reader checked the proof, including the spanning argument, Theorems 1 and 2, and (8). The review takes the stated results of [the preceding draft](../site-differentiation/Proof.md) and the endpoint comparisons as inputs and checks their use here. The reader found no mathematical gap. Independent external review and formal verification remain pending.

## Associated graded space and recovery

Fixing the raises into $X$ selects the first row exactly, by the
one-dimensional highest line of each irreducible and complete reducibility
for the remaining letters. Branching off $y$ is multiplicity free inside
each irreducible. A longest nonzero product of the commuting shear raises
lands in the common kernel. The latter is stable under the transverse group
and every transverse highest line there is a full highest line. Its $y$
weight is therefore $\rho_1$. Different summands cannot cancel at the last
nonzero order of raising, by taking an irreducible direct sum first.
This gives (5), including ties since $e\ge q$.

The marked minors originally contain $X,y,Z_1,\ldots,Z_{\tau'_i}$.
After the replacement they contain $X$ and the full initial segment
of transverse letters ending at $Z_{\tau'_i+1}$. Alternation proves
the required highest and centering equations. In top shear degree the
largest index choice in each marked column is unique. Consequently its
coefficient is the original product, with unchanged row order and sign.
The exponent sequence counts exactly $\nu-\tau$. Other choices strictly
decrease the indicated weighted sum. This triangularity persists under
site averaging. The distinguished site has no scalar in every individual
product, so its average is in the kernel of the symmetric recovery map
even though the omitted site can differ across summands. The projection
onto positive sites preserves the shear degree since it is by site degree.
Every term with an auxiliary vector after evaluation contains a pure
transverse linear bracket and disappears under the product of derivatives.

## Spanning

Ordered highest products at the required site degrees follow from Cauchy,
then projection to the given multidegree. In the remainder after removing
the unmarked tall columns one has $\eta_2\le k$ because all remaining tall
columns are marked. The numerical inequality is
$$
 |\eta|=(s-w)+(x+p+j)<s-w+k(s-w_j)\le (s-w)(k+1).
$$
It applies on all cochains of the desired total degree, since exterior
letters decrease the polynomial degree. Thus the inclusion complex is
exact by its simplex on the qualifying sites for each monomial. It stays
exact at a fixed type by complete reducibility. This use of exactness
only requires the selected total degree and type.

For $r$ lowered caps the successive obstructions are in $H^{r-1}$,
starting with $H^1$ of the kernel of the singleton sum. The Laplacian
sign and Casimir term in (6) check directly by exterior anticommutation.
On a polynomial highest vector, commuting the retained $t-1$ terms
of $\sum_iE_{i0}E_{0i}$ gives the asserted lower bound. The full sum
commutes with the letter action, so the bound extends over the type,
including multiplicities. Inserting $C=A_0-j+|\eta|-r(c-k)$ in (6)
gives exactly (7), with the final $+1$ as stated. At $r=2$ (7) is
$p+2x\le s(s-3)+k-1$. At $j>0$ the margin $kw\ge3k$ is sufficient at
all $r\ge3$. At $j=0$ and $r=s$, $\tau$ drops the first row of $\nu$,
so $\ell(\eta)=l\le s-2$. For $3\le r\le s-1$ the margin in the
displayed estimate on $A_0$ is $q-1$.

Restoring the missing $X$ factors guarantees at most $k$ nonsingleton
appearances of the distinguished site. If that site occurs in an unmarked
binary column, a marked column omits it. The Cramer identity preserves
all site counts. In each nonzero term the affected unmarked binary
column no longer contains the site, and only a marked column acquires
it. This strictly decreases the required count even for marked
columns of height two. The initially set aside columns never use this
site. This completes the spanning argument.

## Ordinary bound and (8)

The review checked the endpoint hypotheses for the adjacent and
three-row-sum comparisons. The revised paragraph for $x=0$ was checked separately.
In the exceptional rectangle the smaller centered multiplicity is the
invariant dimension of $\operatorname{sgn}^s$. In the affine determinant power, equal
site degrees $s-1$ force each cofactor of the first row once, giving $s!$
times their signed product. This survives positive projection and multiplication
by the remaining linear brackets. In the latter the height is $l+2$, so the
bound is indeed $a+2l$. The short-case table is reproduced independently
by missing_scalar_check.py, a direct power-sum weight recurrence with Weyl
extraction, importing no project routines. Exactly four of 29 labels fail
the hypothesis, with pairs $(6,12),(2,5),(2,10),(90,226)$.

For (8) one has $k=a+2-s\ge3$ and $q=k+j\ge4$.
Since $s>w_j\ge l+3j-1$, integrality gives $l\le s-3j$.
For $i\le j/2$ this implies $l\le s_i-3$. Also
$w_j-w_{j_i}\ge6i$, so $s_i-w_{j_i}\ge s-w_j+5i$.
The first test improves at each step. The second follows by
$p\le(s_i-3)q$ as in the manuscript, including $s_i=4$ where $x_i=0$.
Thus every step until $B$ satisfies either Theorem 2 or the preceding
draft. The proposed family has $x=3t,s=6t,j=t-1,k=2t+1$ and the stated
strict inequality has margin $4t^2+5$. The reviewer also checked the parameter
envelopes numerically for $4\le a<100$ as a cross-check.
