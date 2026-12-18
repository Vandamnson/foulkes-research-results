# Removing a distinguished positive letter

Local research draft, 15 December 2026. Work in characteristic zero. Use the [mixed coefficient](../mixed-center/Mixed.md)
\[
 M_n(\alpha,\eta;f)=[s_\alpha(X)s_\eta(Y)]
    \prod_{i,j}(1-X_iY_j)\, h_n\Big[\sum_{j\ge0} h_{f+j}(X)h_j(Y)\Big].
\]
Write $X=(A,U)$, $\alpha=(L,\mu)$ a partition, and assume $f\ge1$,
$n\ge1+\dim U+\dim Y$ and $L+|\mu|-|\eta|=nf$. Here dimension denotes the number of letters. Only the symmetric sign is used. Empty alphabets are allowed and the first part of an empty partition means zero.

## 1. A finite expression and an upper bound

A nonzero pair $(u,v)$ of exponent lists on $U,Y$ is a mode. It is allowed at $f$ if $|u|-|v|\le f$. Define
\[
 \begin{split}
 D(U,Y)&=\prod_i(1-U_i)\prod_j(1-Y_j)\prod_{i,j}(1-U_iY_j),\\
 C_{n,f}&=\sum_{k=0}^n [z^k]\prod_{\rm allowed}(1-z U^uY^v)^{-1},\\
 R_f&=\operatorname{Sym}\!\left(
     \bigoplus_{\substack{i,j\ge0,\ i+j\ge2,\ (i,j)\ne(1,1)\\i-j\le f}}
             \operatorname{Sym}^i U\otimes\operatorname{Sym}^j Y\right).
 \end{split}
\]
Let $R$ omit the inequality $i-j\le f$ and write $R_f(\mu,\eta)$ and $R(\mu,\eta)$ for the Schur coefficients. Then
\[
 M_n(\alpha,\eta;f)=[s_\mu s_\eta]D C_{n,f}
              \ \le\ R_f(\mu,\eta)\ \le\ R(\mu,\eta).                 \tag{1}
\]
The first inequality is an equality if
\[
                   |\mu|+|\eta|+\mu_1+\eta_1 < 2(n+1).               \tag{2}
\]
The last is an equality if $\mu_1\le f$.

For the formula, use the Weyl product $\prod_{i<j}(1-X_j/X_i)$ and its analogue on $Y$. The total difference of the two degrees is fixed, so we can set $A=1$ after recording the other target exponents. The factors involving $A$ and the contraction factors give $D$. For each mode the missing exponent on $A$ is $f-|u|+|v|$, and the omitted zero pair fills unused sites uniquely. Without the limit on $k$, multiplication by $D$ cancels exactly the modes of degrees $(1,0),(0,1),(1,1)$, giving $R_f$. Dropping the remaining cap adds a polynomial representation in each bidegree. Every occurrence of a degree $i$ symmetric factor on $U$ requires $\mu_1\ge i$ by Pieri, since symmetric powers of the direct summands embed into their tensor powers. This proves the last equality criterion.

For (2), sort a contribution to the $k$-site expression by its numbers $g,h$ of singleton modes of the two kinds. They supply $h_g(U)h_h(Y)$, so $g\le\mu_1$ and $h\le\eta_1$ by Pieri, including after multiplication by any homogeneous term of the virtual character $D$. The total degree is at least $2k-g-h$. Hence $k>n$ is impossible under (2).

### Why the finite coefficient is bounded by the unrestricted one

The sign pattern of $D$ alone would not justify the first inequality. Use the [harmonic realization](../harmonic-products/Algebra.md). A bracket denotes a linear generator of the symmetric algebra on one-site polynomials. In particular put
\[
 Z_{u,v}=[A^{f-|u|+|v|}U^uY^v],\qquad g=Z_{0,0}.
\]
The subspace at the required weights is killed by the derivations induced on brackets by
\[
             A\partial_{U_i},\qquad \partial_A\partial_{Y_j},
                       \qquad \partial_{U_i}\partial_{Y_j}.          \tag{3}
\]
It is also highest in $U,Y$. Specialize $g=1$, injectively on fixed homogeneous site degree since the exponent of $g$ can be recovered from the other factors. All operators in (3) fix $g$.

On this affine chart the exponentials of the first family translate $Z_{e_i,0}$ by independent constants, leaving all $Z_{0,e_j}$ unchanged. The second family translates $Z_{0,e_j}$ by $f+1$ times the corresponding constant and fixes all $Z_{e_i,0}$. Finally the last family translates each $Z_{e_i,e_j}$ independently with coefficient one and fixes both singleton lists. Each exponential is finite on any fixed polynomial. Thus every point can be carried to the slice where all three lists are zero, in the indicated order. This argument also works on an arbitrarily large finite collection closed under these lowerings. A vector killed by (3) is determined by its restriction to the slice. The slice is $GL(U)\times GL(Y)$ stable, and its remaining polynomial variables have precisely the character defining $R_f$. Restriction preserves the two weights and highest conditions, proving (1). In fact the image uses at most $n$ factors of $R_f$.

## 2. Adding deficit rows

Suppose $q\ge1$ and $c\ge0$ is even, $\beta_1\le c$. Set $\gamma=(c^q,\beta)$. Then
\[
         R(\mu,\gamma)\ge R(\mu,\beta),\qquad
         R_f(\mu,\gamma)\ge R_f(\mu,\beta).                         \tag{4}
\]
These are stable character statements, with enough letters for each requested partition. To prove them split off the pure $(0,2)$ summand. Its symmetric algebra has character $\sum_{\sigma\ {\rm even}}s_\sigma(Y)$, with every row of $\sigma$ even. Indeed on symmetric matrices a highest vector polynomial is determined on diagonal matrices by elimination on the dense open set of nonzero leading minors, using lower unitriangular congruence for the action on the matrix entries. On the diagonal its weight must be even and determines the monomial. Products of leading principal minors realize every dominant even weight, proving the claim.

If $s_\mu(U)s_\nu(Y)$ occurs in the remaining algebra, the contribution per copy to the old coefficient is the sum of $c^\beta_{\sigma,\nu}$ over even $\sigma\subseteq\beta$. For each such term put $\sigma'=(c^q,\sigma)$. It is even and the skew diagram $\gamma/\sigma'$ is $\beta/\sigma$ shifted down by $q$ rows. Thus the skew Schur functions coincide and the corresponding Littlewood–Richardson coefficients agree. These choices of $\sigma'$ are distinct. The multiplicity of the remaining factor at the old label is unchanged by adding letters, by specialization of the character. This proves (4).

## 3. Application and limitations

For $b=a+q$, $0\le c<a$ even, use the label
\[
 \lambda=(c+\alpha_1,\ldots,c+\alpha_r,c^{a-r-l},
                                  c-\beta_l,\ldots,c-\beta_1)
                                      \vdash ab,\qquad r\ge1 .
\]
Let $d=a-c$, $\mu=(\alpha_2,\ldots,\alpha_r)$ and $S,T$ be its multiplicities in $h_a[h_b]$ and $h_b[h_a]$, respectively. By the mixed identity the data $(n,f,\eta)$ are $(a,d+q,\beta)$ and $(b,d,\gamma)$, respectively. Thus $S\le R(\mu,\beta)\le R(\mu,\gamma)$, and whenever $\mu_1\le d$ and (2) holds on the target, we have $S\le T$.

Even at $\mu_1>d$ the comparison of the unrestricted algebras remains valid. The last step can fail as a bound on $T$ by the full unrestricted coefficient. For instance the factor $h_{d+1}(U)$ occurs in $R$ but is lost in $R_d$. Controlling both losses, from the mode bound and the number of modes, is necessary to use this approach beyond the equality range. [The asymptotic estimate](Comparison.md) does this in a growing range.

