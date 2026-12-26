# Leaving some of the deficit columns in the projection

Use the notation of [the main draft](Proof.md#1-a-comparison-from-the-penultimate-row), with $b$ even, $k<b$, $\delta=0,1$. One can choose how many sites to free. This can matter even when the first failure of stability is just one dimension.

## 1. A choice of cut

Choose $1\le u<s$, and set
$$
             K=b-u,\qquad L=K-r,\qquad
             \theta=(\gamma_i-u)_+,\qquad v=|\theta|,
$$
omitting zeros. Thus $\theta_1=s-u$ and $k=K-\theta_1$. Assume
$$
                m+o\le2K+1,\qquad L\ge\max(5,p+2).
$$
**Theorem.** The conclusion (2) of the main draft holds if $K$ is even and either of the following holds.
$$
 \begin{array}{ll}
    K\ge18,\quad L\ge K/2-1, &\theta=(1^t),\quad 1\le t\le3,\\
    K\ge21v+4,\quad L\ge K/2-\lfloor v/2\rfloor, &\theta\text{ arbitrary}.
 \end{array}
$$

Apply [the stability calculation](Proof.md#2-when-the-number-of-sites-no-longer-matters) down to $K$ sites. Free only $u$ sites in (5) of the main draft. In (6) first apply the differential minors for $1\le j\le u$ to the input $F$. For fixed ordinary sets this gives a polynomial $G$ highest of type $(K-\delta,\theta)$ in $Y,Z$. Indeed the first minor uses **every** currently nonempty row and its differential transforms by the inverse determinant in those rows. Remove rows of degree zero and repeat. Testing with the $u$ enlarged determinants and any highest test of type $(K,K-\delta,\theta)$ on the ordinary coordinates gives
$$
                       \operatorname{pr}_{(K,K-\delta,\theta)}
                                (D(A)G(Y,Z))=0
$$
for $D=\prod_{i=1}^K\ell_i$ on the ordinary $L$-dimensional space.

Use the [hook projection](../hook-projection/Proof.md#2-a-projection-for-the-deficit-hook) in the first case and the [arbitrary-tail projection](../square-increment/Projection.md) in the second. At $\delta=1$ every $G$ vanishes, hence so does $F$ by completing the differentiations. At $\delta=0$ each $G$ is a sum over $i$ of terms of column weight $K$ at the letter $\ell_i$, in coordinates beginning with that letter. This follows from the displayed kernel in either projection theorem.

Now apply the **remaining** $s-u$ differential minors of (6). Each uses at most one copy of the letter $\ell_i$ in each term, by alternation, also after a change of basis. The result from the $i$th summand has degree $K-(s-u)=k$ with at least $k$ copies of $\ell_i$. Therefore the full differential tensor satisfies
$$
                          H_{\mathbf I}=\sum_{i=1}^K c_{i,\mathbf I}\ell_i^k .
$$
We have $k-1\ge\lceil(K-1)/2\rceil$ under either hypothesis. Whenever any three forms are independent, both lists of powers of degree $k$ and $k-1$ are independent. To isolate a given form group the others into pairs with at most one singleton, take one functional killing each group but nonzero on the given form, multiply and pad the degree.

Equation (9) of the main draft again gives $\ell_i\wedge_j c_i=0$ in every slot. The [reconstruction and extension](Proof.md#4-the-remaining-powers-on-symmetric-sites) work with $K$ ordinary sites, $L$ in place of $N$ and deletion of any **three** columns for regularity of the decomposition. Failure on the bundle has codimension at least $L-2\ge2$. The deleted incidence rank bound is $L-p\ge2$ as before. The recovered power in (10) still has degree $k+s=b$. If a coefficient survived, $\alpha_1\ge b$ would force $m+o\ge2b+g>2K+1$. This proves injectivity and the theorem. $\square$

## 2. The first possible change in multiplicity

Let $q>r+p+1$ and $m+o=2q$. Write $\mu=\alpha\cap\beta$ for the intersection partition and $d=m-q$. Then
$$
 \dim E_q-\dim E_{q-1}=[s_\alpha(V)s_\beta(W)]
     s_\mu(V)s_\mu(W)\ h_d[h_2(V)h_2(W)] .                         \tag{1}
$$
Indeed the two bounds $q-d\le o$ and $d\le m-q$ on the number of sites of degree at least two in (4) of the main draft are now equalities. Those sites must all be quadratic, the relation factor is constant, and the common Cauchy label of size $o$ must be exactly $\mu$.

For any odd $s\ge5$, take
$$
        b=5s-1,\qquad \alpha=(s+1,s,(s-1)^4,2),\qquad
        \gamma=(s),\qquad \delta=0.
$$
Here $m=6s-1$, $o=2s+1$, $k=4s-1$ and $m+o=2k+2$. Choosing $u=s-1$ leaves $K=4s$ sites and a single box in $\theta$. We have $L=4s-7\ge K/2-1$. The theorem gives $T\ge S=\dim E_K$.

In fact $\dim E_k=S-1$. In (1) use $q=K$ and $\mu=(s+1,s)$. On the deficit side the skew diagram is one row of size $4s-2=2d$. Its coefficient in the quadratic term leaves precisely $h_d[h_2(V)]$ on the excess side, by taking the single first-letter monomial on the deficit side. The excess skew diagram is the straight shape $((s-1)^4,2)$ up to translation. It has all parts even, so its multiplicity is one in the symmetric algebra on quadratics. For the multiplicity-one assertion, highest polynomials on symmetric matrices are determined by their restriction to diagonal matrices, since triangular elimination with unit diagonal works on the dense open set of nonzero leading minors. A torus weight selects at most one diagonal monomial, and principal minors supply every even label. Thus one more free site would lose a genuine source dimension throughout this family. $\square$
