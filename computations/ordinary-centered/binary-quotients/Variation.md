# A second construction on the odd boundary

Take $n=2r+1\ge9,\ m=n-1$. We give an alternative to the [paired-root argument](Paired.md). Use the binary notation of [the quotient test](Proof.md#2-the-quotient-test). We will show that the covariant
$$
 U=C^{r-2}\big(H,(C,B)_1\big)_3,\qquad
 C=\frac{(H,H)_{n-1}}{2[n]_{n-1}^2},\qquad
 B=\frac{(H,H)_{n-3}}{2[n]_{n-3}^2}
$$
has residue outside the generic image of $\mathcal D_{m,n,2}$. It has the required degree $n$ and order $2n-5$.

Specialize to
$$
 H(1,t)=1+t^n+z(t^2+t^{n-4}).
$$
For $n=9,11$, take $z=1$. The columns of $(P,H)_2$, the multiples of $H$ by forms of order $n-5$, and the extra column $U$ together have ranks 14 and 18 respectively modulo $1000000007$, by [binary.py](binary.py). This is the full target dimension before reduction. Without $U$ the generic rank is one lower by the skew matrix calculation.

For $n\ge13$, direct substitution gives
$$
 C=XY,\qquad B=X^3Y^3+\beta zXY^5+\gamma z^2 X^5Y,\qquad
 \beta=\frac6{n(n-1)},\quad
 \gamma=\frac{72(n-6)}{n^2(n-1)^2(n-2)}.
$$
Indeed the exponent sums in the two transvectants must lie within one or three of $n$, respectively. Only the pair $2,n-4$ contributes to the quadratic term of $B$, with contraction indices one and two in that order of the pair. Thus $(C,B)_1=4\beta zXY^5-4\gamma z^2X^5Y$.

Consider the equation
$$
                     (P,H)_2 + H G=U .
 \tag{1}
$$
Normalize $P$ to have zero coefficient at $t^r$. At $z=0$ the other columns of (1) are independent, spanning a subspace of codimension one. Indeed label rows by output exponent plus two and group them into $j,j+n$ for $0\le j\le m$, omitting rows outside the allowed interval $2,\ldots,m+n-2$. Writing $v_j=[n]_2 P_j,\ w_j=G_{j-2}$ in terms of monomial coefficients, the paired entries are
$$
                    j(j-1)v_j+w_j,\qquad
                    (m-j)(m-j-1)v_j+w_j.
$$
When only one row exists take $w_j=0$. The difference coefficient is $(m-1)(2j-m)$, zero only at $r$. Hence the rank remains one less than full over the rational functions of $z$, since the general skew matrix bound precludes full rank. If $U$ were in the image over this field, there would be a normalized solution regular at zero by inverting a minor already nonzero there.

We solve by powers of $z$. At any order let $L_j,R_j$ be the two residual right-hand entries after subtracting the contributions from the preceding order, with missing entries zero. For $j\ne r$,
$$
 v_j=\frac{L_j-R_j}{(m-1)(2j-m)} .
$$
The contributions one order higher at labels $j+2,j+n-4$ respectively are
$$
       L_j-\frac{(m-1)(4j-2)}n v_j,\qquad
       R_j-\frac{(m-1)(8(m-j)-12)}n v_j .
 \tag{2}
$$
This is the monomial formula for the second contraction, including the contribution $w_j$.

Write $c(j,i)=T_3^{n,6}(j,i)$ for the monomial coefficient defined in §4 of the main argument. Order zero has zero solution. At order one the only nonzero entry is
$$
 L_{r+2}=L=4\beta c(0,5)=1440(n-2).
$$
Applying (2) gives the two residual entries at order two,
$$
 \begin{aligned}
 R_{r-2}=A_0&=4\big(\beta c(n-4,5)-\gamma c(n,1)\big)
                       +\frac{n-8}{n}L
             =\frac{1440(n-8)(n-2)}n,\\
 L_{r+4}=A_1&=4\beta c(2,5)-\frac{n-2}{2n}L
             =\frac{720(n-2)(n^2-15n+34)}{n(n-1)}.
 \end{aligned}
$$
At order three consistency would require $L_r-R_r=0$. Instead (2) gives
$$
 \begin{aligned}
 L_r-R_r
  &=-4\gamma c(2,1)+\frac{n-6}{2n}A_0-\frac{n-12}{2n}A_1\\
  &=\frac{360(n-4)(n^4-2n^3-87n^2+228n-300)}{n^2(n-1)^2}>0.
 \end{aligned}
$$
Indeed $n^2-2n-87>0$ for $n\ge13$. For direct verification the values of $c(n-4,5),c(n,1),c(2,5),c(2,1)$ are respectively
$$
 -720(n-6),\quad -60[n]_3,\quad 60(n-6)(n-3)(n-2),\quad 120(n-2).
$$
This contradiction gives full augmented rank on the pencil and hence generically.
