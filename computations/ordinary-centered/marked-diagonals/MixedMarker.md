# A mixed incidence map for one marked argument

Let $U_j=\operatorname{Sym}^j V$, using polynomial coefficient conventions. For $b\ge n\ge2$ consider
$$
 L_{n,b}: U_{b-1}\otimes \operatorname{Sym}^{n-1} U_b
     \longrightarrow U_{n-1}\otimes \operatorname{Sym}^{n} U_{b-1},
 \qquad P(F,Q)\longmapsto P(F,wF).
$$
The notation uses $F\in S^{b-1}V^*$, $Q\in S^b V^*$, and $w\in V^*$. Set $E_{w,j}=w\cdot\partial_{v_j}$ on vector slots $v_j$ and $D_{w,S}=\prod_{j\in S}E_{w,j}$. At $n=b$ this compares the two sides of the adjacent ordinary problem after tensoring by the same $U_{b-1}$. Positivity after tensoring need not give the untensored comparison.

**Proposition.** The map is injective on every label $\lambda$ with $\lambda_2\le b-1$. At $n=b$ this also gives all binary labels.

## 1. Centering and translation

Realize a highest source vector by a tuple $F_i$ on $n$ slots, permuted equivariantly with the marked position $i$. The marked degree is $b-1$, the others are $b$. Polarizing the output gives, up to a nonzero factor,
$$
                     \sum_i D_{w,\widehat i}F_i .
$$
Split slot $j$ into its first coordinate $x_j$ and remaining coordinates $Y_j$. Dehomogenize at $x_j=1$ to get polynomials $G_i$ in $Y_1,\ldots,Y_n$, invariant under simultaneous translation, by letter highest weight. Each degree in any one argument is at most $\lambda_2$ by the transverse label $(\lambda_2,\ldots)$. Set $N_j=Y_j\cdot\partial_{Y_j}$.

If the transfer vanishes, specialize $w$ to the first basis vector. We get
$$
                    \sum_i\left(\prod_{j\ne i}(b-N_j)\right)G_i=0.
$$
Under the width hypothesis all factors are invertible on these polynomials. Dividing the product gives $\sum_i H_i=0$ with
$$
          H_i=(b-N_i)^{-1}G_i=\int_0^1 u^{b-1}
                 G_i(Y_1,\ldots,Y_i/u,\ldots,Y_n)\,du .
$$

Let $r$ be the common maximal degree of $G_i$ in its marked argument. Translate all $Y_j$ by $t Z$. In the integral, by simultaneous translation invariance, the only change is replacing $Y_i/u$ by $Y_i/u+(1/u-1)tZ$. Hence the coefficient of $t^r$ is
$$
                 \left(\int_0^1 u^{b-1-r}(1-u)^r\,du\right)
                                 G_{i,r}(Z;Y_{\widehat i}),
$$
where $G_{i,r}$ is the top marked-degree part, and the scalar is nonzero. Equivariant tuples of polynomials each independent of the corresponding omitted variable inject under summation. Indeed for any monomial supported on the indices $S$, its coefficient in all summands with $i\notin S$ is the same by interchanging two missing indices. All other summands contribute zero. Thus $\sum H_i=0$ forces every $G_{i,r}=0$, a contradiction.

Without the width hypothesis each $(b-N_i)^{-1}G_i$ is still defined because the marked degree is at most $b-1$. The hypothesis was used only to ensure that $\sum_i H_i=0$ everywhere, instead of just in multidegrees with all site degrees at most $b-1$.

## 2. The directional extraction formulation

Injectivity of $L_{n,b}$ in all dimensions is equivalent to the following assertion in all dimensions. Fix a nonzero vector $x$, and let $X$ be symmetric in $n$ donors of individual degree $b$. Then
$$
           E_{x,w}D_{w,[n]}X=0\quad\Longrightarrow\quad E_{x,j}X=0
                       \quad(1\le j\le n).
$$
Indeed write the donors as $t_i x+Y_i$ in a fixed splitting. At total $t$ degree one, $X=\sum_i t_i F_i(Y)$ and the equation is exactly $\sum_i D_{w,\widehat i}F_i=0$ in the transverse coordinates. This proves one direction.

Conversely the equation respects total $t$ degree, counting the $x$ coordinate of $w$ as well. It is stable under common shears $t_i\mapsto t_i+\ell(Y_i)$, with receiver changed by the same shear. After harmlessly increasing the transverse dimension the general $Y_i$ are independent. Any nonzero homogeneous component of positive $t$ degree can therefore be translated by such a shear so that its linear term in $t$ is nonzero, since at the chosen independent $Y_i$ the translations are arbitrary. This contradicts the degree-one case.
