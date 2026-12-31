# A cutoff for the mixed contraction complex

We work over $\mathbb C$. This note proves the exact splitting used in the [comparison](Proof.md). The argument is for two ordinary alphabets. No assertion about the positivity of a formal subtraction is needed.

## 1. The estimate

Use ordinary letter spaces $X,Y$ of dimensions $p,r$. Let $d\ge0$ and $C\ge\max(1,d)$ be integers. On $v>0$ labelled sites use
$$
             M=\bigoplus_{d\le i\le C} S^i X\otimes S^{i-d}Y .
$$
Here $S^i$ is the $i$th symmetric power. On $M^{\otimes v}$ take the commuting contractions
$$
              D_{pq}'=\sum_{\ell=1}^v
                    \partial_{x_{\ell p}}\partial_{y_{\ell q}} .
$$
In subscripts we use letter indices, independently of dimension notation. The cochains in degree $k$ are the tensor product with $\Lambda^k(X\otimes Y)$, the differential being the sum of the contractions times the corresponding exterior multiplications. Cochain letters count toward both letter degrees. Fix total $X$ degree $A$ including the cochains.

**Lemma.** For any real $K\ge2$, a sufficient condition for all positive cohomology to vanish at this total degree is
$$
       \frac{v}{2}\sqrt{\frac K{K+A/v}}
              > p+r+\frac{A}{2C}
                           +\frac{\sqrt{K(C+1)}}{C}(A+v).          \tag{1}
$$
One may select any permutation character of the sites. In particular for any fixed $C,A,v,p,r$, the assertion is a finite inequality.

## 2. Local commutators

Start with the factorial metric on each polynomial ring, with distinct monomials orthogonal, and use the usual exterior metric. Set
$$
    u_i=\sqrt{K/(K+i)},\qquad
    w_i=(1-i/C)u_i \quad(0\le i\le C).
$$
Rescale the metric on a single site by a positive scalar on each summand so that the adjoint of a local contraction, acting from degree $i$ to $i+1$, is multiplication by the corresponding two letters times $w_i$. Indeed take the metric multiplier at $d$ to be one and that at $i+1$ to be the multiplier at $i$ divided by $w_i$ for $d\le i<C$. At $C$ the adjoint is zero. Use the product metric on all sites.

On the cochain space the Laplacian is
$$
           \sum_\alpha (D_\alpha')^*D_\alpha'
       +\sum_{\alpha,\beta}
        [D_\alpha',(D_\beta')^*]\,\varepsilon_\alpha\iota_\beta ,
$$
where $\alpha,\beta$ are pairs of indices and $\varepsilon,\iota$ are exterior multiplication and its adjoint. The first term is positive semidefinite. It suffices to show that the commutator matrix on an additional $X\otimes Y$ is positive definite at all polynomial degrees at most $A$. In fact the second term is its quadratic form on the list of interior products of the cochain. In degree $k$ the sum of their squared norms is $k$ times the original squared norm.

Different sites commute in the matrix. On one site of degrees $(i,j)$, $j=i-d$, write
$$
        P=(x_b\partial_{x_a})_{a,b},\qquad
        Q=(y_b\partial_{y_a})_{a,b},
$$
on the added $X$ and $Y$ factors respectively, with polynomial coefficients. They commute. The local matrix is
$$
                  w_i(I+P)(I+Q)-w_{i-1}PQ .                      \tag{2}
$$
When $i=0$, set $w_{-1}=u_{-1}=1$. At the bottom $j=0$ the second term vanishes. Formula (2) follows by differentiating the two multipliers before subtracting the reverse composition. The eigenvalues of $P$ belong to $\{i,-1\}$, and those of $Q$ to $\{j,-1\}$. For example $P+I$ is multiplication $S^iX\otimes X\to S^{i+1}X$ followed by its factorial adjoint, and the reverse product is $(i+1)I$.

For $i\ge1$ we have $u_i/u_{i-1}\ge1-1/(2(i+1))$, using $(1+x)^{-1/2}\ge1-x/2$ and $K\ge2$. Hence
$$
      u_i(I+P)(I+Q)-u_{i-1}PQ
        \ \ge\ u_{i-1}\left(\tfrac12 I+\tfrac34(P+Q)\right).        \tag{3}
$$
At $(-1,-1)$ the two sides agree. At $(i,-1)$ or $(-1,j)$ the respective left eigenvalues after division by $u_{i-1}$ are $i,j$, which suffice. At $(i,j)$ the left eigenvalue is at least $i+(j+1)/2$ and the required difference is at least $(i-j)/4$. The case $i=0$ is immediate.

Put $\alpha_i=1-(i-1)/C$ for $i\ge1$, $\alpha_0=1$. Substituting (3) in (2) gives the lower bound
$$
  \alpha_i u_{i-1}\left(\tfrac12 I+\tfrac34(P+Q)\right)
                    -\frac{\sqrt{K(C+1)}}{C}(i+1)I .               \tag{4}
$$
Indeed the cutoff correction at $i\ge1$ has size at most
$u_i(i+1)(j+1)/C\le\sqrt{K(C+1)}(i+1)/C$. This uses $K\ge1$ and $j\le i\le C$.

## 3. Summing the matrices

Fix the polynomial degrees at every site, as (2) preserves them. For any subset of the sites, the sum of their $P$ matrices is bounded below by $-(p-1)I$. To check this, let $\rho$ be any irreducible label on the selected tensor product in the $X$ letters. With $E_{ab}=x_a\partial_{x_b}$ summed over those sites, this matrix is $\sum_{a,b} E_{ba}\otimes e_{ab}$, with $e_{ab}$ the matrix units on the added letter. It is half the cross difference of the Casimirs $\sum E_{ab}E_{ba}$ on the tensor product with the added letter and on the two factors. On type $\eta$ that Casimir acts by
$\sum_h\eta_h(\eta_h+p+1-2h)$, obtained by commuting the raising operators to the right on a highest vector. By Pieri a box is added in some row $h$, giving eigenvalue $\rho_h+1-h\ge1-p$. This proof also gives the corresponding $-(r-1)I$ bound for the $Q$ matrices. Zero-dimensional letter spaces have no positive cochains and can be omitted.

The same bounds work with any scalar weights in $[0,1]$, by integrating the unweighted sums on the subsets where the weights exceed a varying level in $[0,1]$. In particular they apply to $\alpha_i u_{i-1}$. For the scalar part use
$$
 \sum_{\ell=1}^v\alpha_{i_\ell}u_{i_\ell-1}
       \ge \sum_{\ell=1}^v u_{i_\ell}-A/C
       \ge v\sqrt{K/(K+A/v)}-A/C .
$$
The last inequality uses convexity and $\sum i_\ell\le A$. With (4) this proves positive definiteness under (1). All the operators and metrics respect permutations, proving the lemma. $\square$

## 4. Positivity after splitting the sites

Write $\mathcal E(XY)=\prod_{x\in X, y\in Y}(1-xy)$. At fixed $X$ degree $A$, the alternating cochain character
$$
       \mathcal E(XY)\,
           h_v\left[\sum_{i=d}^C h_i(X)h_{i-d}(Y)\right]            \tag{5}
$$
is the character of the joint kernel under (1). Indeed exterior cochains give the first factor with its alternating signs, and the trivial site character gives the symmetric power. The same proof allows exterior powers for the sign character.

Consider the same expression with $n$ sites and the sum continued indefinitely. At any fixed $X$ degree $A_0$ group the sites of degree $i>C$ by their numbers $m_i$. For each such profile take
$$
       \prod_{i>C} h_{m_i}[h_i(X)h_{i-d}(Y)]
$$
times (5) with $v=n-\sum m_i$ and $A=A_0-\sum i m_i$. This is an exact expansion by the direct sum formula for symmetric powers. When (1) holds for every possible such $v,A$ with $v>0$ and $A\ge0$, and $A_0<n(C+1)$, all summands are genuine characters. In particular any subset gives a lower bound on each joint Schur coefficient. This is the splitting used in the comparison.
