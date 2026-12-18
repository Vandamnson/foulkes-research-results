# Two long rows with a small common lower row

Research draft, 15 December 2026. Assume $b=a+q$ for fixed $q\ge1$, $r=2$, $l=0$ in [Finite, (1)](Finite.md) and $c=o(a)$. We prove the ordinary comparison $T\ge S$ for sufficiently large $a$, requiring both proportions $\alpha_i/|\alpha|$ bounded below by a positive constant for even $c>0$. The odd case is in [Exterior](Exterior.md). Write $d=a-c$ and $Z=\alpha_1-\alpha_2$. On $SL_2$ write $U_f=\operatorname{Sym}^f\mathbb C^2$ and use $[U_z]$ to count copies. Total binary degree fixes the determinant twist, so using $SL_2$ is sufficient. At $c=0$ the two binary characters agree by the symmetry of the Gaussian polynomial for partitions inside the $a$ by $b$ rectangle.

For even $c>0$, use [Mixed](../mixed-center/Mixed.md) and [Algebra](Algebra.md). The source is $[U_Z]\operatorname{Sym}^a U_{d+q}$. The target is $[U_Z]$ in the deficit highest space of weight $(c^q)$ in the symmetric quotient by the equations $\sum_i x_i y_i^\top=0$, with the two-component and $q$-component column vectors $x_i,y_i$ at each site. The site degree difference is $d$. Set $P=qc$.

## 1. Binary estimate

Suppose $0\le m\le P$, $n=b-m$, and write $G_m=\operatorname{Sym}^n U_d$. For any fixed $K$ and every $w\ge0$ with $w\equiv nd\bmod2$ and $|w-Z|\le Kac$, one has
\[
 e^{-O(c)}\frac{w+1}{Z+1}\, S
     \ \le\ [U_w]G_m\ \le\
 e^{O(c)}\frac{w+1}{Z+1}\,S .                                    \tag{1}
\]
Here $S>0$ eventually. All the weights used have normalized second part bounded away from zero.

We give the details needed for uniformity close to the middle of a binary character. For $N/a,f/a\to1$ let $\lambda=((Nf+w)/2,(Nf-w)/2)$ and assume its proportions stay in a compact subset of the open simplex. Use the binary version of [Extraction](Extraction.md) with no deficit alphabet and site variable one. Define
\[
 F_f(v)=\sum_{k=0}^f -\log(1-\exp(v_1 k/f+v_2(1-k/f))),
                    \qquad v_1,v_2<0 .
\]
At $v$ satisfying $\nabla F_f(v)=(\lambda+\rho^{(2)})/f$ we have
\[
 [U_w]\operatorname{Sym}^N U_f
 \asymp \exp\!\left\{F_f(v)-v\cdot(\lambda+\rho^{(2)})/f\right\}
                \frac1{f^2 a}\,\frac{w+1}{a f}.                   \tag{2}
\]
To check existence, $F_f/a$ tends with derivatives to the integral of the summand over $[0,1]$. Its linear perturbation by the limiting proportions is coercive at infinity. It extends continuously to finite boundary points other than $(0,0)$ by integrability of the logarithm and diverges at $(0,0)$. When just one coordinate tends up to zero its derivative in that coordinate tends to positive infinity by the integral of the reciprocal distance at the endpoint. Thus no boundary point minimizes the perturbation. Strict convexity and compactness put the finite critical points in a common compact interior set for large $a$. This argument applies on any subsequence with convergent data.

For (2), in the proof of Extraction discard all $Y$ terms, use $z=1$ and $d=f$. The modes with $t=0$ alone give the exterior estimate in the two angular variables since $f\asymp a$ and the real monomials are bounded away from zero and one. The measure contributes $f^{-1}$, the normalization of the alternant $f^{-1}$, and the two-dimensional Gaussian integral $a^{-1}$. The scaled alternant is comparable to $v_1-v_2\asymp(w+1)/(af)$ by transposition of the finite gradient equations. Analytic division by the difference gives a relative error even at $w=0$. This proves (2).

Apply (2) to $(N,f,w)=(a,d+q,Z)$ and $(b-m,d,w)$. The minimizing exponents differ by $O(c)$. Indeed on the common compact set the sums $F_f$ differ by $O(1)$ by the bounded derivative Riemann estimate and fixed $q$. The arguments of the linear terms differ by $O(c)$ since $|w-Z|\le Kac$ and $|N-a|=O(c)$. Evaluate each objective at both minimizers. The other factors in (2) give (1).

In particular for any $SL_2$ representation $V$ consisting of types $U_y$ with $y\le Kac$ and $y+nd\equiv Z\bmod2$,
\[
         [U_Z] (G_m\otimes V)
                          = e^{O(c)} S\,\dim V                    \tag{3}
\]
with two-sided bounds. For each $U_y$, sum (1) over $w=|Z-y|,|Z-y|+2,\ldots,Z+y$ by Clebsch–Gordan. The sum of the factors $w+1$ is $(Z+1)(y+1)$. In particular no dimension factor is lost when $Z=0$.

## 2. Fixed even $c$

In the full symmetric space before contractions, keep the part with $P$ sites of deficit one and $b-P$ of deficit zero. Its deficit highest space of weight $(c^q)$ is
\[
                         G_P\otimes \mathbf S_{(c^q)} U_{d+1}
\]
by ordinary Cauchy. The Schur factor has dimension at least $\binom{d+2}{P}$ by filling a fixed standard tableau with any increasing set of $P$ distinct indices. Thus (3) gives at least a positive constant times $a^P S$ copies.

We bound the loss on passage to the quotient. The ideal of the contractions is the image of the full space with total deficit $P-1$ tensored by the relation space $\mathbb C^2\otimes\mathbb C^q$. This holds after prescribing the site weights and symmetry by exactness, since each relation has site degree zero and is symmetric. Forget the deficit type for an upper bound. There are finitely many profiles of positive deficits summing to $P-1$. A profile occupying $m$ sites gives $G_m$ tensored with a representation of dimension $O(a^m)$, including the relation space, by using the full tensor product on its occupied sites. The latter has highest weights at most $m d+P$ and the correct parity. Thus (3) bounds all losses by $O(a^{P-1} S)$, proving the assertion.

## 3. Growing even $c$

For $c\to\infty$ we give a lower bound by restriction. This is the symmetric version of the separating exponents argument, included here with its size requirements. At the first $P$ sites impose the contraction equations and take symmetric polynomials with positive degree $d+1$ and deficit one at every site, highest of weight $(c^q)$ in the deficit letters. Write $V$ for their image as functions on these solutions. It is a binary representation. We claim
\[
                     \dim V\ge \binom{\lfloor(d+1)/3\rfloor+1}{P}. \tag{4}
\]

Choose one nonzero highest polynomial $H$ of this deficit type multilinear in the $P$ deficit columns, for instance a product of $c$ determinants on disjoint $q$-tuples. For each set of $P$ distinct exponents chosen from $0,3,\ldots,3\lfloor(d+1)/3\rfloor$, assign these in increasing order to the second binary coordinates. Complete each binary degree with the first coordinate. Multiply by $H$ and symmetrize in the sites. To see independence, normalize binary columns to $(1,t_i)^\top$ and solve
\[
                      \sum_i y_i=\sum_i t_i y_i=0
\]
for the last two deficit columns where $t_P\ne t_{P-1}$. After multiplication by $(t_P-t_{P-1})^2$, each permuted $H$ after substitution has degree at most two in each $t_i$, by multilinearity and the two linear numerators. It is nonzero. Indeed for a generic deficit array of rank $q$, the kernel in $\mathbb C^P$ has dimension $P-q\ge2$ and projects onto the last two coordinates, since the earlier columns span. It contains a vector with all entries nonzero and a second vector giving a nonzero last two by two minor with the first. Use these as the two rows of binary coordinates and rescale the columns to make the first row one, rescaling the corresponding deficit columns inversely. The kernel equations still hold and a nonzero permuted $H$ remains nonzero by multilinearity. The generic choices exist as intersections of nonempty open sets. The boxes of exponents for different ordered lists of multiples of three are disjoint. This proves (4).

Set the remaining $b-P$ deficit columns to zero on the full solution set. Symmetrizing any representative on the first $P$ sites times any symmetric binary form on the last sites now recovers that product, up to a nonzero scalar. A permutation changing the occupied set has zero restriction. Therefore the image of restriction from the full quotient contains $G_P\otimes V$ as a binary representation. It follows from semisimplicity and (3) that
\[
                 T\ge e^{-O(c)} S\binom{\lfloor(d+1)/3\rfloor+1}{P}.
\]
Since $P=qc=o(a)$ and $q$ is fixed, the logarithm of the binomial divided by $c$ tends to infinity. This proves the desired comparison.

