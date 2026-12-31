# The ordinary comparison for first part at most $a+3$

Research draft of 31 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending. Work over $\mathbb C$.

**Theorem (proposed).** Let $1\le a\le b$ and $\lambda\vdash ab$. If $\lambda_1\le a+3$, then
$$
                    [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
$$
This is a first-row bound with no asymptotic onset. We use [the adjacent transfer calculation](Proof.md) and [the positive cubic constructions](Cubics.md). The unrestricted inequality remains open.

## 1. Complement the whole partition

The cases $a=1$ or $a=b$ are immediate. For $\ell(\lambda)>a$ the source vanishes by Pieri. Hence take $2\le a<b$ and pad $\lambda$ to $a$ parts. Set
$$
 q=\lambda_1=a+s,\qquad g=b-a,\qquad
 \sigma=(q-\lambda_a,\ldots,q-\lambda_1),\qquad \theta=(q^g,\sigma).
$$
Then $1\le g\le s\le3$, since $a q\ge ab$. Also $\ell(\sigma)\le a-1$ and $|\sigma|=a(s-g)$. Let $P_q^n$ be the symmetric power if $q$ is even and exterior power if $q$ is odd. In ordinary letters the source and target multiplicities are respectively
$$
        [P_q^a(\operatorname{Sym}^{s-g})]_\sigma,\qquad
        [P_q^b(\operatorname{Sym}^s)]_\theta.                      \tag{1}
$$

Indeed, on $N$ labelled sites of common degree $c$ the type-$\lambda$ multiplicity space before site permutations is the weight $(c^N)$ in $\mathbf S_\lambda\mathbb C^N$ by Cauchy. The original multiplicity selects invariants under the permutation matrices. Dualizing and twisting by $\det^q$ takes the shape to its complement in the $N$ by $q$ rectangle, the weight to $((q-c)^N)$ and the required character to $\operatorname{sgn}^q$. The same Cauchy decomposition in reverse gives (1) at $(N,c)=(a,b),(b,a)$.

We recall the elementary fact that $\operatorname{Sym}^m(\operatorname{Sym}^2)$ has exactly the partitions of $2m$ with even row lengths, each once. In the polynomial algebra on the symmetric matrix of generators $x_{ij}=e_i e_j$, the upper triangular group acts by congruence $x\mapsto g^t x g$. On the dense open set with all leading minors nonzero, unit upper triangular elimination diagonalizes $x$. Thus restriction of a highest vector to diagonal matrices is injective, and its diagonal torus weight gives at most one monomial there, with all weights even. Products of leading minors realize all the required dominant even weights.

## 2. The small degrees and the larger gaps

Assume throughout that the source is positive.

* For $s=1$, $g=1$ the source in (1) is on scalars, forcing even $q$ since $a>1$. The label $(q)$ has multiplicity one on the target.
* For $s=2$, $g=1$ the source requires $\sigma=(a)$ at even $q$ or $\sigma=(1^a)$ at odd $q$. The latter contradicts $\ell(\sigma)<a$. In the former case $\theta=(a+2,a)$ has even parts. For $s=g=2$ the scalar source again forces even $q$ and $\theta=(q,q)$ has even parts. The quadratic calculation proves both cases.
* For $s=3$, $g=2,3$ the same linear and scalar source tests force even $q$ and give source multiplicity one. At $g=2$, writing $m=b=a+2$, we need $(m+1,m+1,m-2)$ in $\operatorname{Sym}^m(\operatorname{Sym}^3)$ for odd $m$. At $g=3$ we need $(m,m,m)$ at even $m=b=a+3$.

Here are the four ternary cubic base computations. Each list gives the contributions on the right of
$$
 m h_m[h_3]=\sum_{r=1}^m p_r[h_3]\,h_{m-r}[h_3]
$$
at the indicated label, in increasing order of $r$. In three variables, for each smaller Schur label add the staircase $(2,1,0)$, then add $r$ times each of the ten weak compositions of $3$. Discard repeated entries and sort in decreasing order with sign, then subtract the staircase. This computes the product by the Weyl alternant because $p_r[h_3]$ is the sum of the ten corresponding monomials. Starting with the empty shape gives the following short calculation, reproduced in [characters.py](characters.py).

| Label | Contributions | Multiplicity |
|---|---|---|
| $(4,4,1)$ | $1,1,1$ | $1$ |
| $(6,6,3)$ | $2,2,1,0,0$ | $1$ |
| $(4,4,4)$ | $1,1,1,1$ | $1$ |
| $(6,6,6)$ | $1,2,3,-1,0,1$ | $1$ |

Multiplying repeatedly by the nonzero highest vector of weight $(4,4,4)$ adds four to all three parts and to the outer degree. Products stay nonzero in the polynomial ring on the space of cubics. This covers all the required odd and even degrees.

## 3. The remaining adjacent pair

Take $s=3$, $g=1$, so $|\sigma|=2a$ and $q=a+3$. The kernel test (3) of [the projective calculation](Proof.md) requires
$$
       \lambda'_{v+2}=a-v
       \quad\Longrightarrow\quad
       \#\{i:\lambda_i\le v+1\}=v,\qquad
       \sigma_v\ge a+2-v                                            \tag{2}
$$
for some $1\le v\le a$. In fact $v=a$ is impossible since $\lambda_1=a+3$. Thus $v(a+2-v)\le 2a$ implies $(v-2)(a-v)\le0$. There are only two possibilities.
$$
            v=2,\quad \sigma=(a,a)
      \qquad\text{or}\qquad
            v=1,\quad \sigma_1\ge a+1 .
$$
We need only prove the comparison in these situations, since elsewhere the transfer is injective.

**Even $a$.** Here $q$ is odd and the source uses $\Lambda^a(\operatorname{Sym}^2)$. For $v=2$ we can evaluate in dimension two, where there are only three independent quadratics. But $a>v$ is even, so $a\ge4$ and this exterior power vanishes. For $v=1$ evaluate in dimension $H=\ell(\sigma)\le a-1$. The first letter occurs at most $H+1$ times in any product of distinct quadratic monomials, counting twice in its square. This gives $\sigma_1\le a$, again impossible. The transfer therefore works on every required type for even $a$.

**Odd $a$.** The source has even row lengths by (1) and the quadratic calculation. In particular $v=2$ is impossible and the source multiplicity is one. For $v=1$, since $\sigma_1$ is even and at most $q$, we have $\sigma_1=a+3$ or $a+1$. Set $m=a+1$ and write the remaining rows of $\sigma$ as $2\tau$.

* If $\sigma_1=a+3$ then $\theta=(m+2,m+2,2\tau)$ and $|\tau|=(m-4)/2$.
* If $\sigma_1=a+1$ then $\theta=(m+2,m,2\tau)$ and $|\tau|=(m-2)/2$.

The [cubic highest vectors](Cubics.md) give positive target multiplicity in both cases. This proves the theorem. $\square$

The last step supplies copies in the target. It makes no assertion about the rank of the specific transfer on these two families.
