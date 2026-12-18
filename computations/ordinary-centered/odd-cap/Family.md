# An infinite family with positive source multiplicity

Use [the finite cap criterion](Cap.md). Let $d\ge2$, $m\ge d$, and put
\[
           a=\binom{m+d}d,\qquad L=\binom{m+d}{d+1}.
\]
For any $b>a$, let $s$ be a nonnegative even integer satisfying
\[
                        (dm+1)s\le (m+1)(a-m).                    \tag{1}
\]
Take the partition
\[
          \lambda=(ab-a+1-d(L+s),\ (L+s+1)^d,\ 1^{a-d-1})
\]
when its first part is at least its second. Then the proposed conclusion is
\[
       1\le [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
                                     = I(b,\lambda_{\ge2}).        \tag{2}
\]
For fixed $d\ge2$ and growing $m$, the first part condition is automatic eventually since $L=am/(d+1)$ and $s=O(a)$. Thus $\lambda_2=o(a^2)$ while $\lambda_2/a\to\infty$. The product of the $d$ secondary scales $(1+(L+s)/a)^d$ has order $a$. This gives a finite result on the small-second-row side of the [two-fraction regime](../two-fractions/Theorem.md).

## 1. Prices and the last row

Use the base $c=1$, so $\mu=((L+s)^d)$, $\eta=(1^{b-a})$, $M=a-1$, $H=a$. If $L+s<a$ the target cap is automatic. Otherwise the rectangular positive shape forces the horizontal strip of length $a$ to come entirely from the last row, giving
\[
                \theta=((L+s)^{d-1},L+s-a).
\]
Choose $p=(m,\ldots,m,m+1)$. The set of $a$ monomials of total degree at most $m$ in $d$ letters has weight sum $(L,\ldots,L)$, by summing each exponent over the simplex. Within it the unique most expensive monomial is the last variable to power $m$, of price $m(m+1)$. Every point outside the simplex costs at least $m(m+1)$. Thus deleting this unique most expensive point gives the unique set of $a-1$ cheapest vectors, and
\[
         \Omega_{a-1}(p)=(dm+1)L-m(m+1),\qquad
         p\cdot\theta=(dm+1)(L+s)-(m+1)a .
\]
The weak inequality between these costs is exactly (1). Even in the case of equality the unique minimizing vector sum is $(L,\ldots,L,L-m)$, different from $\theta$ since equality requires $s>0$. This proves the target assertion by the criterion.

For comparison, the same test with all prices one has cost slack $a-m-ds$. At $d=2,m=14$, take $a=120,L=560,s=54,b=121$. Then $\lambda=(13173,615,615,1^{117})$. The unit-price slack is $-2$ whereas the slack with prices $(14,15)$ is $24$.

## 2. An explicit positive source

The odd mixed formula for the source with no deficit letters is the highest-vector calculation in $\bigwedge^a\operatorname{Sym}^{b-1}\mathbb C^{d+1}$ with the determinant twist removed. On setting the first coordinate to one at every site, we need a polynomial alternating in the $a$ sites, invariant under simultaneous translation of the $d$ remaining coordinates, of $GL_d$ highest weight $((L+s)^d)$ and degree at most $b-1$ in any one site. Homogenization recovers the leading positive weight $\lambda_1-1$.

Use column vectors $z_i$ of $d$ coordinates. Form the determinant $V$ of the square evaluation matrix with rows indexed by sites and columns indexed by all monomials of total degree at most $m$. This is nonzero since linearly independent polynomials admit an invertible evaluation matrix over an infinite field. It is alternating and translation invariant, since simultaneous translation acts by a unitriangular matrix on the monomials in degree order. Under $GL_d$ it transforms by the determinant to power $L$, as seen from the diagonal weights on this monomial space.

Put $\bar z=a^{-1}\sum z_i$ and
\[
              C=\det\left(\sum_i(z_i-\bar z)(z_i-\bar z)^{\mathsf T}\right).
\]
This polynomial is symmetric and translation invariant, and transforms by determinant squared. Its degree at each individual site is at most two. In fact $a C$ is the Gram determinant of the matrix with columns $(1,z_i)^{\mathsf T}$, by a Schur complement. Cauchy–Binet writes it as a sum of squares of affine simplex minors. It is nonzero, for instance on a real spanning simplex with any further points set to zero, which also proves nonvanishing in characteristic zero.

The desired polynomial is $V C^{s/2}$. It has degree at most $m+s\le a\le b-1$ in each site by (1). Its determinant weight is $L+s$. This proves the source assertion.
