# Keeping the positive site coefficient in the exponent

This note prepares the application of [Factorization](Factorization.md). A **site** is one monomial in the inner symmetric power. We use a retained alphabet $X$ and a further alphabet $Y$ of shape $\nu$, $p=|\nu|$. In the product $P(Z,X,Y)$ over all allowed sites, write
\[
 \mathcal K=\frac{P(Z,X,Y)}{P(Z,X,0)},\qquad
 K_\nu(Z,X)=[s_\nu(Y)]\mathcal K,\qquad
           Q(Z,X)=P(Z,X,0)K_\nu(Z,X).
\]
No Weyl factors occur in $K_\nu$. It is a series with **nonnegative** coefficients in the retained variables and the count. Indeed the product over sites with any fixed retained monomial and any fixed positive suffix degree $k$ has $Y$-character $h_l[h_k]$ at occupation $l$. Multiply these series and use Littlewood–Richardson. Also each count power in $K_\nu$ is at most $p$. At $p=0$, $K_\nu=1$.

## 1. Two types of sites and the analytic neighborhoods

All $a$ tend to infinity. The number of retained letters is $a^{o(1)}$. We consider the following cases.

* For the strip take total degree at least two with no upper bound, at $0<z\le1$ and $0<x_i<1$. Write $y_i=x_i/(1-x_i)$, $M=z\prod_i(1+y_i)$, $B=z(\prod_i(1+y_i)-1)$.
* For homogeneous sites take total degree $f=a^{1+o(1)}$, $0<z<1$, $x_0=1$, $0<x_i\le1$ for $i>0$. Write $y_0=f$, $y_i=\min(f,x_i/(1-x_i))$ with $f$ at a tie, $M=z h_f(x)$, $B=z h_{f-1}(x)$.

In each case $B$ is the actual linear coefficient in $\log\mathcal K$. We use $M\ge a^{\epsilon}$, $p/M\le a^{-\epsilon}$ with some fixed $0<\epsilon<1/10$, and assume $M$ and $1+\max_i y_i$ grow at most polynomially. We may decrease $\epsilon$ for any fixed power slack. Then $B\sim M$ by the definition or by the consecutive degree bound in [Homogeneous, (3)](../quadratic-scale/Homogeneous.md). Use $B(Z,X)$ for the analytic function taking that value. We allow complex displacements in the count log of modulus at most $b_0$ and in the ordinary spatial coordinates of moduli at most $b_0/(1+y_i)$, where $b_0=c/(1+\# X)^3$ and $c$ is a sufficiently small absolute constant. These assertions of analyticity concern $K_\nu$ even where the pure product need not converge.

On this neighborhood $B(Z,X)/B(z,x)$ stays within $1/2$ of one. For the strip this follows by the geometric formula. For homogeneous sites one has for any positive list $x$ of maximum one
\[
       \partial_{x_i}h_l(x)=\sum_{j=1}^l x_i^{j-1}h_{l-j}(x)
                      \le (1+y_i)h_l(x)\qquad(l\le f).
\]
Integrate first on the common increasing path in the majorant variables $x_i+t b_0/(1+y_i)$. Their maximum stays at least one, so the same bound holds with an absolute factor by $\sum_{j=1}^f (x_i+t b_0/(1+y_i))^{j-1}\lesssim 1+y_i$. This proves a small relative change, also for complex increments by the nonnegative coefficients. In particular $\max_i |X_i|^f\le e^{O(b_0)}$ in the homogeneous case.

The logarithm of $\mathcal K$ has the expansion
\[
       \sum_{k,l\ge1}\frac{Z^l}{l} A_{k,l}(X)h_k(Y^l),             \tag{1}
\]
where $A_{k,l}$ sums the allowed retained monomials at $X^l$ accompanying suffix degree $k$. In the strip case it is $\prod_i(1-X_i^l)^{-1}-\mathbf 1_{k=1}$, and for homogeneous sites it is $h_{f-k}(X^l)$ with the usual zero convention. We have
\[
              |Z|^l |A_{k,l}(X)|\le C^{kl}M .
\]
This follows by geometric summation or by comparing to the majorant at the first power above and bounding extra powers of a single monomial by $e^{O(lb_0)}$.

After $Y=L/B(Z,X)$, (1) is $p_1(L)+G(L)$, where (1) of Factorization holds since $\|h_k(L^l)\|_1=1$ in the power-sum coefficient norm. In particular on the stated neighborhood
\[
     K_\nu =D_\nu B(Z,X)^p \exp J_\nu,\qquad
           |J_\nu|\le C p^2/M .                                    \tag{2}
\]
The constant is absolute here from (4) of Factorization with the unweighted activities and bounded $K$ there. The log is holomorphic and real at the center. For nested shapes $\xi\subseteq\nu$,
\[
        |J_\xi-J_\nu|\le C p|\nu/\xi|/M                             \tag{3}
\]
with compatible choices by the same deletion estimate. Only the positive coefficient is put into the exponent, even if $J_\nu$ is large.

## 2. Logarithmic derivatives

Let $F=\log K_\nu$. For $1\le j\le3$ its derivatives with respect to log count and spatial logs satisfy
\[
   |\partial_Z^{m_Z}\prod_i \partial_i^{m_i} F|
       \le p\,a^{o(1)}\prod_{i:m_i>0} y_i(1+y_i)^{m_i-1},
       \qquad m_Z+\sum_i m_i=j.                                    \tag{4}
\]
In this display $\partial_Z$ denotes the count derivative and the spatial indices include the first homogeneous letter. The estimate holds at the center and for log displacements of at most $b_0/4$ in count and $b_0/(4(1+y_i))$ in space. Indeed the log normalized by the constant $D_\nu B(z,x)^p$ is bounded by $O(p)$ by (2). Cauchy's estimate gives factors $a^{o(1)}(1+y_i)$ for ordinary derivatives in each spatial variable. In positive powers of $X_i\partial_{X_i}$ each term contains at least one $X_i$, giving the factor $y_i$ for small radii. This also gives the separate small factors in mixed derivatives.

At a retained saddle use spatial scales $\sigma_i=\sqrt{M y_i(1+y_i)}$ and a count scale bounded below by $\sqrt M a^{-o(1)}$. Then the Hessian contribution in these units has operator norm at most $(p/M)a^{o(1)}$. If $\min_i M y_i\ge a^{\tau-o(1)}$, $M\ge a^{\tau-o(1)}$ for fixed $\tau>0$, third derivatives in the scaled units cost at most
\[
                       (p/M)a^{-\tau/2+o(1)}.
\]
Indeed charge two derivatives to the second moment estimate and use $(1+y_i)/\sigma_i\le a^{-\tau/2+o(1)}$ on the third. The complex box of scaled log displacements $\le a^{\tau/8}$ is inside the above neighborhood. In the case near the count pole we may equivalently use scales differing by factors $a^{o(1)}$.

## 3. Local and global Weyl factors

Suppose $U,s,\nu$ and the list $c=B X^*$ satisfy the hypotheses of [Content](Content.md), with $X^*$ the retained variables including any fixed letters in the suffix Weyl factors. We require this at the real point, and require each center and its inverse to change by relative $O(a^{-\gamma})$ for some fixed $\gamma>0$ on the local chart. Then
\[
 \frac{[s_\nu(Y)]\prod_{i,j}(1-Y_i/X^*_j)\mathcal K}{K_\nu(Z,X)}
            =r_\nu(B(z,x)x^*)\,(1+O(a^{-\gamma'}))                 \tag{5}
\]
there, with any $0<\gamma'<\min(\epsilon/10,\gamma)$. This follows from (2) of Factorization and [Dual, (4)–(5)](../short-suffix/Dual.md). In particular a marked multiplier inside the extraction with rescaled norm $\|F_*-1\|_{2p}=O(a^{-\gamma'})$ preserves the same conclusion by (8) of Factorization. In the chart $K_\nu$ is nonzero. The analytic logarithm and its derivatives in Section 2 include the full factor $B(Z,X)^p$.

On the entire real torus the absolute bound for the numerator of (5) is
\[
                          K_\nu(z,x)\exp(a^{o(1)}).                  \tag{6}
\]
Indeed take the unsigned cross factors at the real radii by dual Cauchy, using positivity of the site series in Schur coefficients. At these real radii divide by (2) and apply (5) with the centers negated. The estimate holds also for absolute sums in additional gradings of the sites, including the count at any real radius meeting the same hypotheses.

One may include a factor $\prod_i (1-Y_i/x_*)^{-1}$ in (6) if $C_*=B x_*$ satisfies the same gap as the other centers. To see this, sum over subshapes using positivity and (6), uniformly there. By (2)–(3) the ratio to $K_\nu(z,x)$ for a subshape $\xi$ is bounded by
\[
           (D_\xi/D_\nu) B^{-|\nu/\xi|} \exp(C p|\nu/\xi|/M).
\]
Using the horizontal Pieri rule, (2) of Dual bounds the resulting sum by $\prod_i(1-\nu_i e^{Cp/M}/C_*)^{-1}\le\exp(a^{o(1)})$. The same convolution argument as [Extraction, Section 1](../short-suffix/Extraction.md) permits an extra multiplier of rescaled power-sum norm $E$ at $2p$, at a cost of $E$ in (6). One may take absolute scalar coefficients in any extra gradings of that multiplier in this norm. At no point does the complement require an $\exp(O(p^2/M))$ loss.

