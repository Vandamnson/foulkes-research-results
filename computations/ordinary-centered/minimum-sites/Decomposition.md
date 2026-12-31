# A positive splitting for translation invariants with a minimum degree

Research draft developed with OpenAI Codex, for review, over $\mathbb C$. Let $V$ be a finite alphabet,
$V_k=\operatorname{Sym}^k V$, $H_k=\bigoplus_{d\ge k}V_d$,
$P_k=\bigoplus_{1\le d\le k}V_d$, and $K=\sum_{s\ge0}(-1)^s e_s(V)$.
All sums are finite in each bidegree, counting sites and total polynomial
degree. On $H_k$ one differentiates as usual, setting derivatives of
degree-$k$ sites to zero. Extend by the product rule to symmetric powers.
Write $H^0$ for the joint kernel, and write $H^s$ for the cohomology of
the complex with differential $\sum_a D_a\epsilon_a$ where $\epsilon_a$
wedges with the corresponding letter. Exterior letters count towards
polynomial degree.

## 1. Statement

Let $i,k\ge1$. Define $W_{i,k}$ to be the image of
$$
 H^0(\operatorname{Sym}^i H_0)\longrightarrow
 H^0(\operatorname{Sym}^i H_k).
$$
This amounts to deleting every monomial having any site below degree $k$.
Use $W_{0,k}=0$. The same symbol denotes a representation or its
character. For a partition $\lambda$ of length at most $i$ write
$\lambda+(1^i)$ with zeros padded. Put
$$
 E_{i,k}=\sum_\lambda [s_\lambda] e_i[h_{k-1}]
               \sum_{s\ge0}(-1)^s s_{(\lambda+(1^i),1^s)},
 \qquad E_{0,k}=K .
$$

**Theorem.** The space $W_{i,k}$ consists of all types of length strictly
less than $i$ in $H^0(\operatorname{Sym}^i H_k)$. One has
$$
 K h_i[H_k]=W_{i,k}+E_{i,k}.                                      \tag{1}
$$
The characters
$$
 D_{i,k}=W_{i,k}-\sum_{q=1}^i h_{i-q}[h_k] W_{q,k+1}
                                                                    \tag{2}
$$
are Schur-positive. They are supported in degrees $ik+t$ with
$0\le t<i$, in lengths from $t$ to $i-1$. More precisely their
component $D_{i,k,t}$ of degree $ik+t$ satisfies
$$
 0\preceq D_{i,k,t}\preceq
 h_{i-t}[h_k]\!
 \sum_\lambda [s_\lambda] e_t[h_k]\,s_{\lambda+(1^t)}.             \tag{3}
$$
The order here is coefficientwise on Schur functions. In degree $ik$,
$D_{i,k,0}$ is exactly the part of $h_i[h_k]$ of length less than $i$.

It follows for $j\ge2$ that
$$
 \boxed{\displaystyle
 K h_j[H_1]=\sum_{k\ge1}\sum_{i=2}^j h_{j-i}[P_{k-1}] D_{i,k}.}     \tag{4}
$$
Each term allows $j-i$ unconstrained positive sites of degrees below $k$
and one factor supported in the narrow range of (3). Neither the theorem
nor (4) asserts the ordinary Foulkes comparison.

## 2. Computing the exceptional summands

The one-site space $H_0$ of polynomial functions has derivative-stable
subspace $N=\bigoplus_{d<k} V_d$, which after homogenization is
$\operatorname{Sym}^{k-1}(\mathbb C\oplus V)$. Its quotient is $H_k$.
Resolve the symmetric power of the quotient by the polynomial Koszul
complex for the generators in $N$:
$$
 0\to\Lambda^i N\to\cdots\to
 \Lambda^r N\otimes\operatorname{Sym}^{i-r}H_0
 \to\cdots\to\operatorname{Sym}^i H_0
 \to\operatorname{Sym}^i H_k\to0.
$$
All maps commute with derivatives. This complex is exact, as is seen
after splitting $H_0=N\oplus H_k$ as vector spaces and taking the
ordinary Koszul complex on $N$ in each fixed symmetric degree of $H_k$.

Each term with $r<i$ has zero cohomology in positive degrees. Indeed on
$i-r$ unrestricted sites split off the mean coordinate. Taking
permutation invariants leaves its polynomial algebra tensored with
functions of the centered coordinates. The common derivatives act
on the mean alone. The polynomial de Rham complex is exact in positive
degrees by its Euler homotopy. For the additional tensor factor
$\Lambda^r N$, filter by its polynomial degree so that derivatives act
trivially on its associated grades and use the long exact sequences.
The invariant space on $i$ unrestricted sites has types of length
at most $i-1$ because centered coordinates use only $i-1$ vector
variables. Dimension shifting in this resolution now gives
$$
 H^0(\operatorname{Sym}^i H_k)/W_{i,k}\simeq H^i(\Lambda^i N),\qquad
 H^s(\operatorname{Sym}^i H_k)\simeq H^{i+s}(\Lambda^i N)
 \quad(s\ge1).                                                     \tag{5}
$$

Here is an elementary computation of the right sides. For any
$\mathrm{GL}(\mathbb C\oplus V)$ polynomial representation $A$ whose
labels have length at most $i$, and any $r\ge i$, one has
$$
 H^r(A)=\bigoplus_{\lambda} [A]_\lambda
                        S_{\lambda+(1^r)}V .                     \tag{6}
$$
The derivatives are the operators $E_{0a}$ into the initial coordinate.
Terms too long for $V$ are zero. We give the argument when
$r\le\dim V$, since otherwise both sides vanish.

Use a unitary metric, with $E_{0a}^*=E_{a0}$. On $r$-cochains the
Laplacian is
$$
 \sum_a E_{a0}E_{0a}+ r E_{00}-\sum_{a,b} E_{ba}\epsilon_a\iota_b .
$$
On the $\mathrm{GL}(V)$ type $\nu$ of the polynomial part the final
sum before the minus sign is at most $|\nu|$, attaining equality
precisely for the constituent $\nu+(1^r)$. Indeed exterior Pieri
and the quadratic Casimir give eigenvalue
$\sum_{a\text{ selected}}(\nu_a+1-a)+\binom r2$ when the strip uses
the indicated rows. These summands strictly decrease with the row
index, and $\ell(\nu)\le i\le r$. This is the calculation in
[Adding sites, §3](../polarized-quotient/Comparison.md#3-lifting-the-equations).

Write $u$ for the eigenvalue of $E_{00}$. The first sum commutes with
$\mathrm{GL}(V)$, so its lower bound may be checked on highest vectors.
Keep the first $i$ indices only and commute the two factors. This gives
$$
 \sum_a E_{a0}E_{0a}\ \ge\ |\nu|-iu.
$$
If $u>0$ the inequality is strict. An equality vector would be killed
by all $E_{a0}$ for $1\le a\le i$. As its weights beyond $i$ are zero,
it belongs to the restriction on the first $i$ coordinates and the
initial coordinate, with no others used. Ordering the initial coordinate
last makes it a highest vector of weight
$(\nu_1,\ldots,\nu_i,u)$. This contradicts the length bound on $A$,
including when the displayed sequence is not dominant. Thus the
Laplacian is positive definite at $u>0$. At $u=0$, the operators
$E_{a0}$ kill every vector, the first sum equals $|\nu|$, and
$\nu$ is the original label. The Laplacian kernel gives exactly (6).

Apply (6) to $A=\Lambda^i N$. Its labels have length at most $i$ by
horizontal Pieri, and multiplicities $[s_\lambda]e_i[h_{k-1}]$.
Consequently the quotient in (5) has exactly length $i$, concentrated
in degree $ik$, and the higher cohomology contributes the successive
terms of $E_{i,k}$. The Euler character gives (1). This also proves
the asserted description of $W_{i,k}$.

## 3. Separating the minimum sites

Filter $\operatorname{Sym}^i H_k$ by increasing bounds on the number
$q$ of sites strictly above $k$. Derivatives preserve this filtration.
The leading part of an invariant at level $q$ belongs to
$$
  \operatorname{Sym}^{i-q}V_k\otimes H^0(\operatorname{Sym}^q H_{k+1}).
                                                                    \tag{7}
$$
Inside the associated grade of $W_{i,k}$ one always has the entire
product $\operatorname{Sym}^{i-q}V_k\otimes W_{q,k+1}$. To see this,
lift the second factor to invariants on $q$ unrestricted sites, project
to minimum $k$, then multiply by the degree-$k$ sites. This is invariant
and has the desired leading part. Its types have length at most
$i-q+q-1=i-1$ by Pieri, using an equivariant linear section for the
lift. It therefore belongs to $W_{i,k}$ by Section 2.

The only possible excess in (7) is the quotient of length $q$
from (5), in residual degree $q(k+1)$. For $q=0$ the possible excess
is simply $\operatorname{Sym}^i V_k$. Thus the excess at level $q$
has total degree $ik+q$. At $q=i$ no excess is possible since
its length would be $i$. This proves (2) and (3). At degree $ik$
all polynomials with all sites of degree $k$ are invariant, giving
the description of $D_{i,k,0}$.

For $j\ge2$, $E_{j,1}=0$ since $e_j[1]=0$. Also $W_{1,k}=0$.
Iterating (2) on $W_{j,1}$, collecting independent symmetric factors
of degrees $1,\ldots,k-1$, proves (4). All residual terms at
sufficiently large $k$ vanish in any fixed total degree.

## 4. Computing the pieces

Subtract the identity $K h_i[H_k]=\sum_q h_{i-q}[h_k]K h_q[H_{k+1}]$
using (1). Equivalently,
$$
 D_{i,k}=\sum_{q=0}^i h_{i-q}[h_k] E_{q,k+1}-E_{i,k}.
$$
For $0\le t<i$ this gives the finite formula
$$
 D_{i,k,t}=\sum_{q=0}^t(-1)^{t-q} h_{i-q}[h_k]
 \sum_\lambda [s_\lambda] e_q[h_k]\,s_{\lambda+(1^t)}
  -(-1)^t\sum_\lambda[s_\lambda]e_i[h_{k-1}]\,
                         s_{\lambda+(1^{i+t})}.                 \tag{8}
$$
Every column addition in (8) pads with zeros first.

For instance, when $k=1$ and $i\ge2$ the second sum vanishes. In the
first sum $e_q[h_1]=e_q$, and dual Jacobi–Trudi gives
$s_{(2^q,1^{t-q})}=e_t e_q-e_{t+1}e_{q-1}$. Thus the first sum is
$$
 e_t s_{(i-t,1^t)}-e_{t+1}s_{(i-t,1^{t-1})},
$$
omitting the second term for $t=0$. Vertical Pieri cancels all terms
except $s_{(i-t,2^t)}$ for $t\le i-2$ and gives zero for $t=i-1$.
In particular (2) yields
$$
 K h_j[H_1]=\sum_{q=2}^j h_{j-q}W_{q,2}
                        +\sum_{q=0}^{j-2}s_{(j-q,2^q)},\qquad j\ge2.
$$
