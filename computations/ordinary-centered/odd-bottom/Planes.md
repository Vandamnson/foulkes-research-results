# One missing core letter shared among several coordinates

Companion to [the ordinary comparison](Proof.md). Fix $d\ge5$, $p=d-1$ and $F=\mathbb C^d$. Put $D_j=\binom{2j-2}{j-1}$. We need highest vectors in the rectangular Schur spaces on $P=\operatorname{Sym}^p F$.

## 1. The assertion

Let $1\le h\le D_{d-1}$, $1\le t\le d-2$, $m=d-t$. There are positive integers $w,A$ and a nonnegative integer $B$ for which
$$
       \mathbb S_{(w^h)}P\quad\text{contains the core type}\quad
                             (A^m,B^t),\qquad
                \frac{A-B}{hw}\ge\frac1t .                        \tag{1}
$$
The inequality is strict for $t\ge2$. Thus a row difference of size $A-B$ in the bottom partition at index $t$ can be paired with this highest vector using $hw$ linear sites. The number used is strictly less than $t(A-B)$ for $t\ge2$.

We will use the [balanced-plane criterion](../exterior-rectangle/Comparison.md#6-balanced-planes-of-forms) also for a product of special linear groups. A plane is called balanced when every traceless Hermitian infinitesimal action of each group has zero compressed trace there. At its unit exterior product this is precisely zero expectation. The minimum criterion and separation from zero give an invariant of some positive degree nonzero on that exterior product. Pulling back to matrices of $h$ vectors gives a polynomial of determinant weight in their $h$ columns. By matrix Cauchy this supplies an invariant in the corresponding rectangular Schur space, using dual planes. For a product the same argument uses the compact product and its direct sum of traceless Hermitian Lie algebras.

## 2. Balanced planes in symmetric powers

For $v\ge2$, $u\ge2$, put $L=\operatorname{Sym}^u\mathbb C^v$, $N=\binom{u+v-1}{v-1}$. We use the following two facts.
* $L$ has balanced subspaces of every dimension from zero to $N$.
* For $0\le a<N/2$ there is a balanced $a$-space and a balanced unit vector orthogonal to it.

Use the $v$ orthonormal Fourier combinations of the pure powers, each balanced since no single letter replacement connects two distinct pure powers. In the other monomials use full cyclic orbits as entire subspaces. Their traces have equal diagonal entries and zero off-diagonal entries. We need $\lfloor a/v\rfloor$ full mixed orbits and $a\bmod v$ Fourier vectors, with a further Fourier vector available. For $a=N/2$ only the plane is needed. Larger spaces follow by orthogonal complementation.

Here is the count. If $u=2$, the mixed monomials are unordered pairs. For odd $v$ all orbits are full. For even $v$ only the $v/2$ opposite pairs have short orbits. There are $\lfloor(v-1)/2\rfloor$ full mixed orbits, at least $\lfloor N/(2v)\rfloor$ including $v=2$ where both counts are zero. For $v=2,u\ge3$ at most one monomial has short period and direct counting gives $\lfloor N/4\rfloor$ available full mixed orbits or more. For $v=3,u\ge3$ at most one monomial has short period and $N\ge10$. For $v\ge4,u\ge3$ the number of short-period monomials is bounded by
$$
        C=\lfloor v/2\rfloor
          \binom{\lfloor u/2\rfloor+\lfloor v/2\rfloor-1}
                      {\lfloor v/2\rfloor-1}
$$
by summing over possible proper periods. We need $N-C-v\ge v\lfloor N/(2v)\rfloor$. At $u=3$ only period $v/3$ is possible and then there are $v/3$ such monomials, so the inequality holds with that actual count. At $u\ge4$ splitting the letters and degree into halves gives $C\le N/3$ whenever $\binom{\lceil u/2\rceil+\lceil v/2\rceil-1}{\lceil v/2\rceil-1}\ge 3v/2$. For a smaller complementary binomial we have $4\le v\le8$ and $4\le u\le9$. For fixed $v$ the ratio $C/N$ is largest at $u=4$ on $u\ge4$. Indeed increasing an even $u=2l$ by two multiplies $C$ by $(l+\lfloor v/2\rfloor)/(l+1)$ and multiplies $N$ by the strictly larger $(2l+v)(2l+v+1)/((2l+1)(2l+2))$. At odd $u$ only the denominator has grown since the previous even degree. At $u=4$ the pairs $(C,N)$ for $v=4,\ldots,8$ are $(6,35),(6,70),(18,126),(18,210),(40,330)$. Thus $C\le N/3$. Since $N\ge6v$ at $v,u\ge4$, this suffices.

## 3. A boundary layer

The space
$$
             X\otimes Y=\operatorname{Sym}^{p-j}\mathbb C^m
                         \otimes\operatorname{Sym}^j\mathbb C^t,
                 \qquad 0\le j\le t-1                             \tag{2}
$$
admits balanced subspaces of every dimension for the two groups. Here $p-j\ge m\ge2$. It suffices to take dimensions $b$ at most half the total, by orthogonal complements. At $j=0$ use Section 2. At $j\ge2$ write $b=a\dim X+c$ with $0\le c<\dim X$. Take $X\otimes Y_a$ and add $X_c\otimes L$ where $X_c,Y_a$ are balanced spaces of the indicated dimensions and $L$ a balanced line orthogonal to $Y_a$. For $c=0$ the last line is unnecessary. Tensor products and orthogonal sums give the required traces.

For $j=1$, $Y=\mathbb C^t$, $X=\operatorname{Sym}^{m+t-2}\mathbb C^m$, $N=\dim X$. Now $t\ge2$. If $m=2$, $N=t+1$. Take the orthogonal complement of one pure-power Fourier vector in $X$, a balanced $t$-space with orthonormal basis $x_i$, $0\le i<t$. For an orthonormal basis $y_i$ of $Y$ and a primitive $t$th root $\zeta$, the $t^2$ unit vectors
$$
                 t^{-1/2}\sum_{i=0}^{t-1}\zeta^{li}
                               x_{i+k}\otimes y_i,
                       \qquad 0\le k,l<t
$$
with cyclic indices are mutually orthogonal and individually balanced. The two compressed expectations are the average traces on the two $t$-spaces. This suffices since $Nt/2\le t^2$.

For $m\ge3$ write $b=a t+c$, $0\le c<t$ and $a=um+v$, $0\le v<m$. Choose $u$ full mixed cyclic orbits in $X$ and tensor their span with $Y$. This accounts for $umt$ dimensions. There remain $vt+c$.

* If $t\le m$, take the first $t$ Fourier vectors on the $m$ pure powers as $x_i$ in the displayed construction. Use $c$ of its vectors with $k=0$. For each $i$ tensor $y_i$ with any $v$ distinct pure-power Fourier vectors other than $x_i$. These products are orthogonal to the previous choices and their span is balanced by the identical counts on $Y$ and the individual balance on $X$.
* If $t>m$, form a disjoint balanced $t$-space using $\lfloor(t-1)/m\rfloor$ further full mixed orbits and the remaining one to $m$ dimensions from Fourier vectors. Use any $vt+c\le t^2$ of the displayed orthonormal vectors.

To check availability in this last construction, $N=\binom{2m+t-3}{m-1}$. We need full mixed orbits covering at most
$$
               m\left(\lfloor N/(2m)\rfloor+\lfloor(t-1)/m\rfloor\right).
$$
For $m=3$ there is at most one short-period monomial, and $N=(t+3)(t+2)/2$ gives $N/2\ge 1+3+t$ at $t\ge3$. At $t=2$, $N=10$ and six mixed monomials are in full orbits. For $m\ge4$ use the short-period bound $N/3$ of Section 2. At $m=4,t=2$ the requested orbit count is four and $N=35$ suffices. Otherwise $N/6\ge m+t$ by the binomial formula, starting at $(m,t)=(4,3),(5,2)$ and increasing either parameter. This proves (2).

## 4. Assembling a highest weight

Decompose $P$ by the degree $j$ in the last $t$ letters, with layers (2). The number of monomials with $j\le t-1$ is exactly $D_d/2$. Indeed a monomial is a word of $d-1$ stars and $d-1$ bars. Order the last $t$ letters first for this count. The $t$th bar appears by position $2t-1$ exactly when $j\le t-1$. Interchanging stars and bars exchanges the two complementary events. Since $D_{d-1}<D_d/2$, the first $h$ monomials by increasing $j$ lie within these layers.

Take full layers up to the last needed layer and the required dimension of that layer. In the top exterior power of the selected $h$ positions this means taking the tensor product of the determinant lines of the full earlier layers and the appropriate exterior power of the last one. This embeds into $\bigwedge^h P$. Replacements from the last $t$ letters into the first $m$ kill it since lower layers are full. By Section 3 there is a decomposable dual exterior vector of this pattern balanced for the two groups. Use the criterion of Section 1 on this pattern, taking a power $w$. The resulting invariant maps nontrivially to $\mathbb S_{(w^h)}P$ since its evaluation on the chosen decomposable exterior vector is nonzero. More explicitly multiply the $w$ exterior columns in the matrix Cauchy algebra. This operation is equivariant, so the replacements still vanish and both special linear groups still act trivially.

Let $\bar j$ be the mean layer index weighted by the chosen dimensions. The full weight has
$$
                     \frac A{hw}=\frac{p-\bar j}m,\qquad
                     \frac B{hw}=\frac{\bar j}t .
$$
Since $\bar j\le t-1$, the first ratio is at least one and the second at most $1-1/t$. For $t\ge2$ the mean is strictly less than $t-1$ since layer zero contributes. This proves (1). $\square$
