# Two independent padding parameters for an encoded difference

Research draft of 31 December 2026, developed with OpenAI Codex.
Independent mathematical review and formal verification are pending.
We use the [minimum cost calculation](Proof.md) to extend the
[one-box embedding](../weight-faces/Embedding.md).

## 1. A fixed coefficient on arbitrarily long intervals of equality

Take the data
$$
 \begin{gathered}
 n\ge1,\qquad k\ge2,\qquad 0\le j\le\binom{n+k-1}{k},\\
 \kappa\vdash kj,\qquad\ell(\kappa)\le n,\qquad
 \kappa_1\le\binom{n+k-1}{n},\qquad
 e=[s_\kappa]e_j[h_k],\\
 M=2\binom{n+k}{n+1},\qquad E=2\binom{n+k}{n+2},
 \qquad V=2E+M/2 .
 \end{gathered}
$$
Pad $\kappa$ to length $n$. Introduce any integers $P,N\ge0$ and set
$$
   L=M+j+P,\qquad a=L+N,\qquad b>a.
$$
The two changes have different effects. The parameter $P$ appends
rows of length two. The parameter $N$ increases the smaller order
while keeping the height fixed.

For $0\le t\le N+1$ put
$$
 \begin{gathered}
  d_t=L-1+V+t+nE+kj+P,\\
  \lambda(t)=\left(ab-d_t,\ V+1+t,\ E+1+\kappa_1,\ldots,
             E+1+\kappa_n,\ 2^P,\ 1^{M+j-n-2}\right).
 \end{gathered}                                                  \tag{1}
$$
Write $S_t,T_t$ for the multiplicities of this shape in $h_a[h_b]$
and $h_b[h_a]$, respectively.

**Proposition (proposed).** For all these parameters,
$$
 \boxed{
 \begin{aligned}
 S_0=T_0&=e,\\
 T_t-S_t&=0 &&(0\le t\le N),\\
 T_{N+1}-S_{N+1}&=e.
 \end{aligned}}                                                  \tag{2}
$$
In particular, if $e>0$, moving a box at a time from the first row
to the second gives exactly $N+1$ initial shapes of equality starting
at $\lambda(0)$, then a strict difference of $e$. The **common**
multiplicity for $1\le t\le N$ need not equal $e$.

All the displayed multiplicities for a fixed $t,P,N$ are independent
of $b>a$. For fixed $t,P$, their common value in the range $N\ge t$
is independent of $N$ as well. In particular the last line of (2)
persists for every choice of both padding parameters, while the two
individual terms there may change.

For example, with $n=1,k=2,j=P=0$ and $b=a+1$, the pairs $(S_t,T_t)$
are $(1,1),(1,2)$ for $N=0$. For $N=2$ they are
$(1,1),(2,2),(5,5),(10,11)$. These examples use the same encoded
coefficient $e=1$ and appear in [the checks](padding.txt).

## 2. Proof

Use the variables $W=(v,U,Z)$ of [Proof.md](Proof.md) with one
letter $v$ of cost one, $n$ letters $U$ of cost two and $P$ letters
$Z$ of cost $2k-\tfrac12$. The residual shape is
$$
       \beta(t)=(V+t,\ E+\kappa_1,\ldots,E+\kappa_n,\ 1^P).
$$
By the binomial sums in the [embedding](../weight-faces/Embedding.md),
the monomials in $v,U$ of cost strictly below $2k$ number $M$ and
have product $v^V(\det U)^E$. Here $\det U$ means the product of
all letters in the block. Among monomials involving $Z$, precisely
the $P$ single letters have cost at most $2k$, all strictly below
it. Thus the first $L$ monomials include all $M+P$ of cost below
$2k$, then any $j$ of cost exactly $2k$. The latter have the form
$v^h U^\alpha$ with $h+2|\alpha|=2k$.

Consequently $p\cdot\beta(t)=\Omega_L+t$ and
$1<s=\Omega_L-\Omega_{L-1}\le2k<L-1$. For the last strict
inequality use $M\ge k(k+1)$ and $k\ge2$. If $j=0$ the minimum
selection is unique and the strict lower bound on $s$ follows
already from $v^{2k-1}$. The rows are in decreasing order since
$V-E\ge M/2\ge\kappa_1$. We have $M\ge2(n+2)$, so the height is
as claimed. The first-row check in Section 4 of Proof.md applies
since $|\beta(t)|\le\Omega_L+N+1$. Thus (1) gives partitions.

At $t=0$, the individual coefficient in (4) of Proof.md has
cost exactly $\Omega_L$. Only $i=0$ and the minimum selection of
marked monomials can contribute. All unmarked slots use only the
first variable. The $v$-exponent is required to be $V$, so the
$j$ further monomials all have $h=0$. Only equal-cost Weyl factors
survive. The resulting character before their extraction is
$$
          v^V(\det U)^E(\det Z)\, e_j[h_k(U)] .
$$
Its block coefficient is $e$.

For $0\le t\le N$, the difference vanishes by the strict bound
$p\cdot\beta(t)<A$ of Proof.md. At $t=N+1$ use (3) there.
The minimum marked selection is multiplied by the character
$v^{N+1}$ of the extra unmarked letters. This again forces $h=0$
on all $j$ ties, proving the last equality in (2).

Finally all these costs lie below $B$, so degree cutoffs can be
dropped throughout (4) of Proof.md. In term $i$ the marked
monomials alone cost at least $\Omega_L+i$, leaving at most $t-i$
nonconstant unmarked slots. The target always permits this number
since $b-L\ge N+1\ge t$. The same is true of the source when
$N\ge t$. For $t=N+1$ the number of source slots remains fixed
as $b$ varies. This proves all the independence assertions.

## 3. Tail sizes

At the last shape write $d=d_{N+1}$ and $L_0=M+j$. Then
$$
    a=L_0+P+N,\qquad d=a+V+nE+kj+P .
$$
Thus one may enlarge $a$ at fixed $d-a$ and fixed height by
increasing $N$. Increasing $P$ at fixed $N$ keeps $d-2a$ fixed
and increases the height at the same rate as $a$. Both changes
are exact and allow $b=a+1$ throughout. They preserve a single
nonnegative plethysm coefficient as a difference. In particular
they do not transport a violation of the ordinary inequality.

## 4. Strictness at small excess or at full height

Both forms of padding apply to the
[hardness corollary](../weight-faces/Embedding.md) based on
[Fischer and Ikenmeyer, Theorems 3.1 and 3.2](https://arxiv.org/pdf/2002.00788#page=5).
For each fixed $0<\epsilon<1$, even for $b=a+1$ and
$\lambda_2\le a$, computing the difference is #P-hard, deciding
strictness is NP-hard and deciding equality is coNP-hard on each
of the following two nonnegative families of last shapes.

* $0\le d-a\le3a^\epsilon$, with height $\le a^\epsilon$ and
  $0\le a-\lambda_2\le a^\epsilon$.
* $0\le d-2a\le2a^\epsilon$, with height exactly $a$, at least
  $a-a^\epsilon$ parts equal to two, and $\lambda_2\le a^\epsilon$.

Indeed take $k=3$, $n=3j+4$, $j\ge1$ as in that corollary,
so $V+2\le L_0$, $V+nE+3j=(5L_0+j)/2$ and $j<L_0$.
For a fixed integer $u\ge1/\epsilon$ choose $a=L_0^u$
and use either $N=a-L_0,P=0$ or $N=0,P=a-L_0$. Then
$L_0\le a^\epsilon$, and (1) and (2) give the stated bounds
and the same exact reduction on unary inputs. In particular
the height and the second row can play very different roles
in these realizations of the same coefficient.
