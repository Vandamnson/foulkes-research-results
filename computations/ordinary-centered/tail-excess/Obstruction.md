# Where the one-site coefficient loses information

Use the notation of the [main comparison](Proof.md) at $T=S$ and $R=a-1$. We have $l=s+1$ and $\gamma_1\le s$. This note concerns the coefficient projection in CC, Sections 3–4, applied outside its stated range. All examples below satisfy the ordinary comparison by the two-site argument in the main draft.

## 1. The exact kernel of the one-site adjoint

In the ordinary adjoint of [CC, Section 3](../centered-coefficients/Proof.md#3-a-joint-coefficient-map), put $z_i=y_i/x_i$ for $0\le i\le j$ and combine the marker components with the normalizations there into $f$. Write
$$
                G(z)=f(z_1-z_0,\ldots,z_j-z_0).
$$
This is translation invariant and has character $\epsilon$ on the last $j$ labels. Before averaging, the adjoint is
$$
                 \left(\prod_{i=0}^j x_i^s\right)x_0 G(z).
$$
After character projection its factor following the common product is proportional to
$$
                 \sum_{m=0}^j x_m\epsilon((0\,m))G((0\,m)z),
$$
using the identity at $m=0$. On the hyperplane $\sum_i x_i=0$ the $z_i$ vary independently on a dense open set by taking $y_i=x_i z_i$. The sum therefore vanishes there exactly when all its linear coefficients coincide, meaning that $G$ already transforms by $\epsilon$ under all site permutations.

Every adjoint killed by projection to centered first part $q$ vanishes on this hyperplane. Conversely, if $G$ has the full character the average is proportional to $(\sum x_i)P$ with
$$
                       P=\left(\prod x_i^s\right)G(y_i/x_i).
$$

All individual degrees of $G$ are at most $H$ since that holds for the old positions and now the positions permute transitively. Thus $P$ is polynomial. It is highest of type $(q-1,\gamma)$ by translation invariance and the highest condition on $f$, using $s(j+1)-|\gamma|=q-1$. Every centered label in $P$ has first part at most $q-1$ by Pieri, and multiplication by the mean leaves the centered labels unchanged. Hence the condition is also sufficient for the adjoint to be killed by projection.

## 2. A family realized in the source

Take any $j\ge4$ and put
$$
 \begin{gathered}
       a=2j,\quad b=2j+2,\quad h=1,\quad q=2j+3,\quad H=2,\quad s=3,\\
       \lambda=(8j-3,\;2j+3,\;(2j+2)^{j-2},\;2j,\;(2j-4)^{j-1}).
 \end{gathered}
$$
This partition has $a$ parts and size $ab$. We have $S=T=j$, $e=6j-6\ge ag+H$ and
$$
       \rho=(7^{j-1},3,1^{j-2}),\qquad
       \nu=(7^{j-1}),\qquad\gamma=(3,1^{j-2}).
$$
Use $k=j$, $D=j-1$, $R=2j-1$ and $l=4=s+1$. The site character is alternating.

As marker take the determinant on $j$ columns with rows $y_1,\ldots,y_{j-1},y_1^2$. This is highest of type $\gamma$ and every term has one quadratic site and $j-1$ singleton sites. Its simultaneous derivatives at threshold one vanish. Derivatives on singleton sites are discarded, and the derivative of the quadratic row gives a repeated row.

The translated polynomial $G$ is the determinant on $j+1$ columns with rows $1,z_1,\ldots,z_{j-1},z_1^2$. Subtract the zeroth column from the rest, then eliminate the linear correction in the quadratic row. Thus $G$ is fully alternating and the marker is in the adjoint kernel.

For the active part take the seventh power of the determinant with rows $1$ and $j-1$ independent linear letters on $j$ columns. This is alternating, translation invariant and highest of type $\nu$. Its projection to degrees at least three at every site is nonzero. Expansion in the constant row gives $j$ signed maximal minors of a generic $(j-1)\times j$ matrix. These are algebraically independent since any nonzero vector is a volume-scaled normal vector of a basis of its perpendicular hyperplane. In the seventh power, distinct counts of omitted labels give distinct site degrees. Distribute seven omissions over the $j$ sites with no count exceeding four.

Project this active polynomial first to threshold one and alternate its product with the marker on disjoint labels. The projected derivatives satisfy the product rule on disjoint sites, so the product lies in the source joint kernel. Every term has at least $j$ low sites. In the component with exactly $j$ low sites the active factor is its threshold-three projection. Fixing which labels are low recovers the tensor product of the marker with the projected active copy up to a nonzero scalar. This leading multiplication is therefore injective on the tensor product of the two irreducible copies. In particular type $\rho$ occurs by vertical concatenation of $\nu$ and $\gamma$, equivalently the highest-weight sum after transposition. Its length is $a-2<a$, so this is a genuine leading contribution of the source.

## 3. Two bottom parts equal to one

For $j\ge6$ keep the same low-site marker. Change the active type and the full label to
$$
 \begin{split}
 \nu&=((2j+2)^2,(2j-3)^{j-3}),\\
 \lambda&=(2j^2-4j+17,\;2j+3,\;(2j+2)^{j-2},\;2j,\;6^{j-3},\;1,1).
 \end{split}
$$
Again $\rho$ is the concatenation of $\nu$ and $\gamma$. We have $e=2j^2-6j+14$, $e-ag-H=2(j-2)(j-3)$ and $S=T=j$.

Let $x,y$ be the first two of the $j-1$ active letter rows. Write $[ik]$ for the two-row determinant at columns $i,k$ after centering both rows. The polynomial
$$
      C=\sum_k\left(\sum_i[ik]^2\right)\left(\sum_i[ik]^3\right)
$$
is symmetric in the sites, translation invariant and highest of weight $(5,5)$. Its coefficient of $x_1^5$ is nonzero. Set $x_1=1$, all other $x$ entries zero and $y_1=0$. Let five other $y$ entries be the fifth roots of unity, the rest zero. Multiply the centered $x$ row by $j$, obtaining $n=j-1$ followed by entries $-1$. Then the summand at $k=1$ vanishes. At $k>1$ the two sums are $njy_k^2$ and $n(n-1)jy_k^3$, by vanishing of the first three power sums. Thus the scaled value is $5n^2(n-1)j^2\ne0$.

Let $\Delta$ denote the affine determinant with first row ones and the $j-1$ active letters below it. Take $\Delta^N C$, $N=2j-3$. This is alternating, translation invariant and highest of type $\nu$. Its threshold-three projection is nonzero. In the coefficient of $x_1^{N+5}$ every copy of $\Delta$ has used $x_1$, leaving the $N$th power of the affine determinant on labels $2,\ldots,j$ with the $x$ row removed, multiplied up to sign by the nonzero coefficient of $x_1^5$ in $C$. If $d$ is the largest $y_2$ exponent in that coefficient, extract $y_2^{N+d}$ next. This forces $y_2$ in every remaining determinant. The result is a nonzero polynomial in $y$ times the $N$th power of the affine determinant on the remaining $j-2$ columns with the $x,y$ rows removed.

Choose omission counts summing to $N$ with each at most $N-3$ on these labels, possible for $j\ge6$. As above, the corresponding component is nonzero and has degree at least three on each remaining site. These degrees are measured in the lower rows alone, so multiplication by the separate $y$ polynomial cannot remove the component. Projecting to threshold one and multiplying by the marker now gives a genuine leading source contribution just as in Section 2. The one-site adjoint still kills the marker.
