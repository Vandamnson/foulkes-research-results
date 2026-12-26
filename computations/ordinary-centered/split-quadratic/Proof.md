# Splitting a quadratic at even consecutive powers

Research draft of 26 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending, including for the project inputs used here. Work over $\mathbb C$.

## 1. A one-sided comparison

Let $a\ge11$ be odd, $b=a+1$, and $\lambda\vdash ab$. Pad by zeros through row $a$. Write
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
 r=\#\{i<a:\lambda_i>a\},\qquad N=a-r .
$$

**Theorem.** Suppose
$$
   \boxed{\qquad \lambda_{a-1}\ge a,\qquad
          \bigl(N\ge a/2\ \text{ or }\ N\ge256\lceil a/N\rceil\bigr) .\qquad}       \tag{1}
$$
Then $S\le T$.

In particular, for sufficiently large $a$ the second condition holds whenever $N\ge17\sqrt a$. Indeed $N^2\ge256(a+N)$ follows for large $a$ in this range, by monotonicity of $N^2-256N$. There is no upper cutoff on any row. The unrestricted ordinary comparison remains open here.

The [linear coefficient](../linear-output/Proof.md) used the number of high degrees in a signed tensor. Here we return to the [matrix quotient](../one-deficit/Comparison.md#2-the-two-multiplicities-on-matrices). On the boundary with last row zero, a projection kills an entire exterior power of quadratics. We construct a second image in the target exactly as large as this possible loss, with a distinct restriction to a coordinate subspace.

## 2. Using width a

By Pieri we can assume $\ell(\lambda)\le a$. Put $\delta=\lambda_a$. For $\delta\ge3$ use [disjoint transfer](../disjoint-transfer/Surplus.md). Hence take $0\le\delta\le2$ and set
$$
              \alpha=(\lambda_i-a)_{1\le i\le r},\qquad |\alpha|=2a-\delta .
$$
In particular $r\ge1$. Use an $r$ by $n$ array $Z$ with columns $z_i$. The polynomials are in the entries of the columns, with the row variables transforming as letters. Write $V$ for the $r$-dimensional space of these letters, so the numerical columns belong to $V^*$.

Apply the [rational Cauchy quotient calculation](../one-deficit/Comparison.md#2-the-two-multiplicities-on-matrices) at width $a$, dualizing on the sites. The two spaces below count $S,T$ respectively on taking the multiplicity of row label $\alpha$. Both require the alternating character on the sites since $a$ is odd.

* On $n=a$ sites use the quotient by $ZX^{\mathsf T}=0$ with one row $X$. Take degree $a-\delta$ in $X$ and require degree in $z_i$ equal to degree in $X_i$ plus one at each site.
* On $n=a+1$ sites use the quotient by $ZX^{\mathsf T}=ZY^{\mathsf T}=0$. Take the highest space of binary type $(a,a-\delta)$ in $Y,X$ in that order. Require degree in $z_i$ equal to total degree in $Y_i,X_i$ at each site.

Indeed the first $a-1$ rows have no deficit at width $a$. The single deficit $a-\delta$ is joined by $a$ on appending a zero on the target. The two site differences are $b-a=1$ and $a-a=0$. The length conditions $r+1\le a$ and $r+2\le a+1$ hold. We use the whole row modules until the last step. The quotient ideals are reduced, as in the cited calculation.

## 3. Restricting the first map

For a source polynomial $f$ form the alternating sum on $a+1$ sites obtained by omitting one column $j$ and inserting
$$
                     \left(\prod_{i\ne j}Y_i\right)
                             f(Z_{\widehat j},X_{\widehat j}).
$$
Here is a subtlety about the quotient. Omitting a column need not respect the equations on the larger array. **Choose representatives** by taking a row-equivariant linear section of the source quotient in the indicated degrees and alternating character, available by complete reducibility. Apply the displayed operation to these representatives, then project to binary type $(a,a-\delta)$ and take the target class. The indicated weight in this type is highest. Call this map $A$.

Set the last $z$ column equal to zero in the target, leaving the two equations on the other $a$ sites. This restriction commutes with the binary projection. Only the summand omitting the last column survives, by the positive $z$-degree at every old site. Choose its sign positive. On fixing a general remaining numerical array $Z$, the rows $Y,X$ independently range over $L=\ker Z$. In $U=L^*$ the coordinate restrictions $\ell_1,\ldots,\ell_a$ are general linear forms up to change of basis, since every rank-$N$ quotient of the coordinate space is obtainable this way. Write $D=\prod_i\ell_i$ and let $f_Z$ be the restriction of $f$ to $L$ in $X$. The resulting value is precisely the binary projection of
$$
                              D(Y) f_Z(X).                              \tag{2}
$$
This value is independent of the section. Denote the restriction of $A$ by $R A$.

By the [odd-degree projection theorem](Projection.md), vanishing in (2) forces $f_Z=0$ for $\delta>0$. General fibers detect the source quotient. Indeed the incidence variety $ZX^{\mathsf T}=0$ is irreducible on the full-rank locus by the vector bundle description. Every point is a limit of full-rank points by varying the rows of $Z$ in the annihilator of fixed $X$, of dimension at least $a-1\ge r$. Reducedness now gives the assertion. Thus $R A$ is injective when $\delta>0$.

## 4. The exact loss

For $\delta=0$ equation (2) vanishes precisely when, over general $Z$,
$$
                   f_Z=c(Z)D+\sum_{i=1}^a c_i(Z)\ell_i^a .               \tag{3}
$$
The coefficients are unique and polynomial. To see this, restrict to matrices retaining rank $r$ after any three columns are deleted. Every triple of forms is then independent. The powers in (3) are independent by interpolation. On restricting to $\ell_j=0$, the other $a-1$ forms are still pairwise nonproportional, so their powers remain independent. Indeed one can separate any one power by multiplying one linear functional for each other form, then completing to degree $a$. This also proves independence from $D$.

On this open set use local coordinates on $\ker Z$ and solve an invertible coefficient minor for (3). The coefficients are rational and regular throughout the set, since the identity on general matrices persists on these charts. The excluded set has codimension at least $a-3-r+1=N-2\ge2$ by the rank condition. A denominator in lowest terms would give a divisor of poles. Thus all coefficients are polynomials.

Scale one column $z_j$ by $t$ and the corresponding $X_j$ by $t^{-1}$. The left side scales by $t$. Uniqueness gives degree two in every column for $c$, and degree one in every column except $i$ for $c_i$, with degree $a+1$ there. Also $c_i$ alternates in the $a-1$ columns other than $i$. As $r<a-1$, it is zero. The polynomial $c$ alternates in all columns. Conversely every such $c$ gives a source class $c(Z)\prod_i X_i$ with zero restricted image because $a$ is odd. Distinct $c$ give distinct classes by general fibers. Consequently
$$
                       \ker(R A)\ \simeq\
                    \bigwedge^a(\operatorname{Sym}^2 V).                 \tag{4}
$$

## 5. Supplying the missing space

Use the [splitting lemma](Split.md) for $a=2k+1$, where $k\ge5$. It constructs a row-equivariant injection
$$
            B:\bigwedge^a(\operatorname{Sym}^2 V)
                  \longrightarrow \text{target of Section 2}
                 \qquad(\delta=0)
$$
whose entire image vanishes under $R$. Here $r\le a-6$ by (1). For a row-stable complement to (4), $A$ is injective even after $R$. Thus its image on that complement and the image of $B$ form a direct sum in the target, with total character that of the source. Taking multiplicity of $\alpha$ proves the theorem. $\square$

## 6. An example where the second space occurs

For every $a=2k+1$ with $k\ge5$, take $\delta=0$ and
$$
              \alpha=(k+1,k+1,5,3,2^{k-4}),\qquad
              \lambda=(a+\alpha_1,\ldots,a+\alpha_k,a^{a-1-k},0).
$$
Here $|\alpha|=2a$ and $r=k$. The shifted diagram of strict parts $(k,k-1,2)$ in the [splitting lemma](Split.md) gives this very row label in (4). Hence $T\ge S\ge1$.

The numerical criterion in [the linear coefficient theorem](../linear-output/Proof.md#1-result) cannot apply. It needs $m\ge1$, while the first two rows alone contribute at least $2(k-K)$ to its $H$. Thus $C+H+K(T_0-1)\ge 1+2(k-K)+4K>a\ge b-m$ for every $K\ge1$.
