# The first site relation at every height

Use the power-sum presentation of [Moments](Moments.md), in characteristic zero. Write $V_j=\operatorname{Sym}^j V$, let $3\le a<b$, and let $\rho\vdash d$ have height $h\ge2$. The ordinary label is $(ab-d,\rho)$ when dominant.

**Theorem.** If $d\le b+h$, then for every order $k$,

$$
 [\mathbf S_\rho V:\operatorname{gr}^k A(a,b)]\ \le\
 [\mathbf S_\rho V:\operatorname{gr}^k A(b,a)].                       \tag{1}
$$

Here brackets count copies. Order means number of power sums, with the associated graded taken for the decreasing filtration. The result at height one through $b+2$ is in [Moments, Section 3](Moments.md). We may assume $h\le a-1$ in (1). At greater height the source vanishes by Pieri, including on its associated graded.

The extra information in (1) is the comparison **at each order**. The total inequality on much of this region follows from previous work. This approach does not settle the unrestricted conjecture.

## 1. The unique possible type

Use the centered power-sum ring $R$ without a degree cap. For $n\ge h$, the site relation ideal $I_n$ has no constituent of height $h$ below transverse degree $n+h$. In degree $n+h$ its entire height-$h$ part is one copy of

$$
                          (n-h+2,2^{h-1}).                           \tag{2}
$$

First we show the upper bound. An orbit relation $M$ from [Moments, (2)](Moments.md) uses $l\ge n+1$ positive arguments. At most $d-l$ are nonlinear. All linear arguments together are symmetric, contributing one horizontal strip. The other arguments contribute at most one strip apiece, so the height is at most $1+d-l$. Equality at $h$ when $d=n+h$ requires $h-1$ quadratic arguments and $r=n-h+2$ linear ones.

Thus only the domain $\operatorname{Sym}^{h-1}(V_2)\otimes V_r$ matters. In $\operatorname{Sym}^{h-1}(V_2)$ the only summand of height $h-1$ is $(2^{h-1})$, once. For a short proof, realize its elements by $h-1$ auxiliary vector sites of degree two. In dimension $h-1$ a highest vector of full height is divisible by the determinant, by the determinant twist in the matrix Cauchy formula. The quotient is multilinear and alternating in the sites, hence proportional to that determinant. The determinant square indeed occurs. Now Pieri leaves just (2) and $(r+1,2^{h-2},1)$, each at most once.

To remove the latter type write $q_{ij}=q_{ji}$ for a formal quadratic argument and $x_i$ for a linear argument in the symmetric algebra of these two kinds of slots. The variables transform as $e_i e_j\in V_2$ and $e_i\in V$. A highest vector of the latter type is

$$
                  x_1^{r-1}\det[\,q_{\cdot 1},\dots,
                                    q_{\cdot\,h-1},x\,],            \tag{3}
$$

with rows $1,\dots,h$. This nonzero polynomial is highest by alternation of rows and of the first $h-1$ columns. For instance its term with $x_h$ has the leading principal minor of size $h-1$ as a factor. Let $D_j=\sum_i q_{ji}\partial_{x_i}$. Applying the distinct-site map to the span of $D_j$ on inputs of bidegree $(h-2,r+1)$ produces no height-$h$ component. Indeed multiply the corresponding distinct-site expression by $p(e_j)=0$. The collision recursion leaves the new-argument expression and the terms combining $e_j$ with an old quadratic argument, in addition to the sum combining it with a linear one. The latter sum is the image of $D_j$. In each other term the nonlinear arguments number at most $h-2$ and the linear arguments remain symmetric.

The polynomial (3) belongs to that span. Expand in the rows $j,s$ used by the first and last columns. Modulo the span, for every remaining minor $C$ in the $q$ variables one has

$$
                 C q_{j1} x_1^{r-1} x_s
                        \equiv -C q_{js} x_1^r/r ,
$$

by applying $D_j$ to $C x_1^r x_s$. The expression on the right is symmetric in $j,s$ with the same complementary minor, so the alternating sum is zero. This proves the upper bound.

## 2. A determinant giving the relation

Use letters $x=x_1,x_2,\ldots,x_h$ and write formal series

$$
 E(t)=\exp\left(\sum_{j\ge2}\frac{(-1)^{j-1}}{j}p(x^j)t^j\right),
 \qquad
 Q_{ij}(t)=\sum_{j'\ge0}(-t)^{j'}p(x_i x_j x^{j'}).
$$

Consider

$$
                      W_{n,h}=[t^{n-h}]E(t)\det Q(t).                \tag{4}
$$

This has transverse degree $n+h$ and is highest of type (2). The determinant supplies two copies of every letter, and the remaining degree is in $x$. A raising operation on the extra letters replaces a row or column by an earlier row or column, giving zero.

To check the site relation, evaluate on $n$ centered sites, written as the columns of an $h$ by $n$ matrix $Z$. Put $x_s'=Z_{1s}$. Then

$$
 E(t)=\prod_{s=1}^n(1+t x_s'),\qquad
 Q(t)=Z\operatorname{diag}\big((1+t x_s')^{-1}\big) Z^{\mathsf T}.
$$

Cauchy–Binet cancels all denominators. The coefficient in (4) equals

$$
 \sum_{|I|=h}\det(Z_I)^2\prod_{s\notin I}x_s'
   =\left(\prod_s x_s'\right)
           \det\left(Z\operatorname{diag}(1/x_s')Z^{\mathsf T}\right).
$$

The matrix on the right kills the first coordinate vector, since $Z\mathbf1=0$. Calculation with nonzero first coordinates suffices by polynomial continuation. This proves $W_{n,h}\in I_n$.

**Order after imposing a cap.** Set $p(V_j)=0$ for $j>a$, where $a\ge3$. For any $n\ge h$ the resulting polynomial is nonzero and has order

$$
                  k=\max\{h,\lceil(n+h)/a\rceil\}.                   \tag{5}
$$

The two lower bounds follow by counting the determinant entries and by the total degree. For sharpness, specialize the *formal generators* $p(x^j)$ and $p(x_i^2 x^{j-2})$ for $2\le j\le a$, $2\le i\le h$, all to a single variable $u$. Set every other generator to zero. This calculation is in the polynomial ring before taking site relations. The matrix becomes diagonal with common entry $u\sum_{j=2}^a(-t)^{j-2}$. The exponential supplies the remaining $k-h$ factors. There exists a composition of $n+h$ into $k$ parts between two and $a$, since $2k\le n+h\le ak$. Each composition contributes to $[u^k t^{n-h}]$ with the same sign $(-1)^{n-h-(k-h)}$. This proves (5) and also finishes the nonvanishing assertion of Section 1.

## 3. Supplying the same type and order on the source side

Pass to $P=\operatorname{Sym}(\bigoplus_{j=2}^a V_j)$ as in [Moments, Section 3](Moments.md). Below degree $b+h$ there is no height-$h$ target relation, so (1) is immediate. At $d=b+h$ the target has exactly the one relation type (2) for $n=b$, at the order $k$ of (5). Indeed the image of $I_b$ in $P$ on that type is one irreducible by Sections 1 and 2, and the first nonzero order projection on an irreducible is injective.

If $k=h$, the leading determinant in (4) already supplies the source relation. It is in $I_a$ before taking leading terms since $b>a$. Its projection to low generators is still nonzero by (5), and the initial source ideal contains every high generator of degree $a+1,\ldots,b$.

If $k>h$, choose

$$
             d=d'+d_1+\cdots+d_{k-h},\qquad
               a+h\le d'\le ah,\qquad 2\le d_i\le a .              \tag{6}
$$

The allowed sums form an integer interval with upper endpoint $ka$ and lower endpoint $a+h+2(k-h)$. The latter is at most $(k-1)a+1$ since $k\ge h+1$, $h\ge2$ and $a\ge3$. Thus (6) is possible.

Let $n'=d'-h$. Use the leading order-$h$ term of $W_{n',h}$, projected to $P$. This lies in the initial source ideal modulo high generators, since $n'\ge a$, and it is nonzero by (5). Multiply it in $P$ by $\prod_i p(x^{d_i})$. The result is nonzero, has order $k$, and is highest of type $(b-h+2,2^{h-1})$. It supplies the required relation. This proves (1).

The argument does not require that the two leading polynomials coincide. At height two, [the root-of-unity test](Moments.md) gives an infinite family where they cannot. Beyond the boundary $b+h$, several nonlinear profiles can contribute to a single type. The argument would then need to prove independence of the replacements.
