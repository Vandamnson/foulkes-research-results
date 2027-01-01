# A common receiver with arbitrary positive extraction orders

Research draft of 1 January 2027, developed with OpenAI Codex. Work over $\mathbb C$. Independent review and formal verification are pending.

Take $m$ labelled donors $v_i$ of common degree $b$ and a fresh variable $w$. Write $E_{w,i}=w\cdot\partial_{v_i}$. We allow any positive orders $r_i$, without requiring permutation symmetry in the donors.

**Theorem.** If $2\le m\le b$ and $\sum r_i=b+1$, then
$$
 \ker\left(\prod_{i=1}^m E_{w,i}^{r_i}:
       ((S^b V)^*)^{\otimes m}\longrightarrow
        (S^{b+1}V)^*\otimes\bigotimes_i (S^{b-r_i}V)^*\right)
                    = \mathbf S_{(b^m)} V^* .
$$
The right side has multiplicity one when $\dim V\ge m$, and is zero in smaller dimension. This includes every positive distribution, even with several orders greater than one.

The [centered cap identity](Caps.md) gives a separate method at higher total orders. It yields a [complete three-donor classification](Three.md) when each order covers the excess, [explicit alternating exceptions](Boundary.md), and a [determinant reduction](Descent.md) in general rank.

The [earlier marked theorem](../three-donors/Marked.md) has a single order above one. Here the main issue is cancellation between different interlacing rows when a second donor transfers several letters. A positive determinant rules it out.

## 1. Leave one donor untouched

Choose $x$ with $r_x=e+1\ge2$, possible since $b+1>m$. For $f$ in the kernel put
$$
             T=\prod_{i\ne x}E_{w,i}^{r_i} f.
$$
This intermediate map is injective. For a fresh receiver of current degree $d$, transferring $r$ letters from degree $b$ is injective if $d+r\le b$, by the two-position strings. The total transferred so far is $b-e$.

Use the slot action twisted by $\det^{-b}$ as in [the transfer paper](../three-donors/LinearFactor.pdf). On $x,w$ the weights of $T$ are $(0,-e)$. Since $E_{w,x}^{e+1}T=0$, these slots have only the type $(0,-e)$. Indeed a type $(i,-e-i)$ at this weight permits $e+i$ lowerings. Here $i\ge0$.

## 2. Another donor

Fix $y\ne x$, let $s=r_y$, $D=e+s$, and put $K=\prod_{i\ne x,y} E_{w,i}^{r_i} f$. In the order $x,w,y$,
$$
       \operatorname{wt} K=(0,-D,0),\qquad
       T=E_{w,y}^s K,\qquad \operatorname{wt} T=(0,-e,-s).
$$
Project onto one irreducible three-slot copy supporting $T$. Projections to copies commute with the transfers on these slots. Interlacing from $(0,-e)$ forces the full label to be
$$
                      (p,-q,-D-p+q),\qquad p\ge0,\quad 0\le q\le e.
$$

Suppose $q>0$. In the Gelfand–Tsetlin basis the bottom entry is zero. After $t$ transfers from $y$ into $w$ the middle row is of the form
$$
            (l,-D+t-l),\qquad
         0\le l\le\min(p,p-q+t),\qquad 0\le t\le s.                         \tag{1}
$$
Indeed $q-D+t\le0$ so the additional lower bound is redundant. At $t=0$ the projection of $K$ is nonzero. Hence $p\ge q$. Put $N=p-q$.

At each step $E_{w,y}=E_{23}$ raises one middle entry, taking $l$ to $l$ or $l+1$. Every admissible step has strictly positive real coefficient. In [Molev, Theorem 2.3, formula (2.6)](https://arxiv.org/pdf/math/0211289#page=11) use shifted entries $\alpha_i=\mu_i-i+1$ on the middle row and $\beta_j=\lambda_j-j+1$ on the top row. The coefficient for raising entry $i$ is
$$
               -\frac{\prod_{j=1}^3(\alpha_i-\beta_j)}
                       {\prod_{k\ne i}(\alpha_i-\alpha_k)}.
$$
There are $i$ negative factors above the fraction bar and $i-1$ below it. Admissibility gives $\mu_i<\lambda_i$, ruling out equality there. A common determinant twist leaves all differences unchanged.

Consider the submatrix of $E_{23}^s$ from input indices $0,\ldots,N$ to output indices $1,\ldots,N+1$. Its determinant is positive. To see this, use the directed graph (1), with edges weighted by the preceding coefficients. Matrix entries sum the products over paths. In the determinant expansion the intersecting families cancel by swapping suffixes at the first intersection, with ties resolved in a fixed order. This is the [Lindström–Gessel–Viennot lemma](https://gradmath.org/wp-content/uploads/2020/10/Prasad-GJM2019.pdf#page=13). Since the two possible increments are zero and one, a vertex-disjoint family preserves order and contributes positively. One such family sends every index $l$ to $l+1$ at the first step and then keeps it fixed. This is allowed by (1) because $q\ge1$.

Thus no nonzero vector in the initial weight space can map to a vector supported only at index zero. But $T$ has precisely that restriction on its middle row. This contradiction proves $q=0$.

## 3. All donors

On $x,w$ we have exactly one negative part, one zero and no positive part. On each $x,w,y$ we have just proved that there is only one negative part. The [overlap lemma](../three-donors/Overlap.md#4-an-overlap-lemma-for-one-positive-row), applied after reversing and negating the labels, propagates this to every larger block. In detail, on a common block of $c$ slots containing $x,w$ there are at most $c-2$ positive parts by interlacing. If that block and each of two extensions by one have one negative part, simultaneous projection to the full type and common type preserves the two intermediate restrictions. The dual overlap lemma then excludes two negative parts on the double extension.

On all $m+1$ slots the twisted sum is $-b$ and the last part is at least $-b$ by polynomiality before twisting. The single negative part therefore forces the type $(0^m,-b)$. Untwisting gives letter type $(b^m)$ by matrix Cauchy, and injectivity of the map into $T$ forces the same on $f$.

This type occurs once on the $m$ original slots since the slot representation is $\det^b$. It is killed because a slot of degree $b+1$ cannot occur in that type. This proves the theorem.

If some $r_i=0$, apply the theorem on the active slots and tensor its kernel with the spectator spaces. A lone active slot has zero transfer and its whole source is the one-row rectangle. For total order at most $b$ the elementary string test gives injectivity on all labelled inputs.
