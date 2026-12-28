# Odd-gap transfers from skew matrices and invariant four-forms

Research draft, 28 December 2026. Work over the complex numbers. Independent review and formal verification are pending.

## 1. A transfer in every twist

Write $U_n=\operatorname{Sym}^n\mathbb C^2$ for the binary special linear group, $[n]=U_{n-1}$ for $n>0$, and $G(s,r)=\operatorname{Sym}^r U_s$ with negative symmetric powers zero. Products of characters are tensor products. Write $P\succeq Q$ if $P-Q$ has nonnegative irreducible multiplicities.

For $s\ge1$, $y=x+d$ and $d\ge1$, put
$$
       D_{s,t}(x,d)=G(s+x,y)G(s,x+t)-G(s+y,x)G(s,y+t).                         \tag{1}
$$
The sign needed for the occupied sites of the ordinary Foulkes comparison is positive at positive twists $t$. The hook requires the opposite sign at $t=-1$.

**Theorem 1.** Let $d$ be odd. Use either choice in the table.

| $x$ | restriction | $M$ |
|---|---|---|
| 1 | $d\ge1$ | any $U_h$ with $h\ge1$ |
| 2 | $d\ge3$ | the trivial $U_0$ |

Then
$$
            \begin{cases}
               M D_{s,t}(x,d)\succeq0,&t>0,\\
               M D_{s,t}(x,d)=0,&t=0,\\
               M D_{s,t}(x,d)\preceq0,&-x\le t<0.
            \end{cases}
$$
A single equivariant matrix of degree $d$ realizes all these comparisons. For $t>0$ the assertion extends to a graded equivariant module $N$ over $R=\operatorname{Sym}(U_s^*)$ with $R_j N_s=N_{s+j}$ for all $j\ge0$, in the form
$$
          M\,G(s+x,y)\,N_{s+x}\succeq M\,G(s+y,x)\,N_{s+y}.                   \tag{2}
$$
The factor $M$ is external to this module. For $x=2$ no extra factor occurs.

**Ordinary consequences.** For all $1\le a\le b$, the proposed comparison
$$
                 [s_\lambda]h_b[h_a]\ \ge\ [s_\lambda]h_a[h_b]
$$
holds if $\lambda\vdash ab$, $\lambda_3\le2$ and $\ell(\lambda)\ge a-3$. Also the area hypothesis $p\ge a$ in the ordinary comparison of [the positive splitting, Theorem 2](../two-column-splitting/Proof.md#1-two-results) can be relaxed to $p\ge a-2$ with its other conditions unchanged. Section 6 proves these assertions. No restriction on the number of rows is added to that second result.

## 2. The middle exterior power test

Let $L=x+y$, $V=U_{L-1}^*$, $W=U_{s+L-1}^*$. For a degree-$s$ binary form $F$ let $\pi_F:W\to V$ be the transpose of multiplication by $F$. Suppose there exists an invariant
$$
                \beta\in\bigwedge^d V^*\otimes\operatorname{End}(M)
$$
such that contraction is an isomorphism
$$
              C:\bigwedge^y V\otimes M\longrightarrow
                                   \bigwedge^x V\otimes M.                   \tag{3}
$$
Equivalently, by the invariant volume, we can use a $2x$-form on $V^*$ with values in $\operatorname{End}(M)$. Its matrix pairing the first $x$ arguments against the last $x$ must be invertible. Indeed $\bigwedge^y V$ identifies with $\bigwedge^x V^*$ by volume. Binary self-duality also allows us to work throughout with $U_{L-1}$.

For completeness, the [even-gap construction, Lemma 2](../even-gap-transfer/Proof.md#2-interpolation-on-subsets) gives isomorphisms
$$
 J_{i,L-i}:\bigwedge^i W\otimes R_{L-i}
           \longrightarrow \bigwedge^i V\otimes R_L,\qquad
                 f(F)\mapsto(\bigwedge^i\pi_F)f(F).
$$
In the evaluation basis at $s+L$ distinct points take $F$ vanishing on each $s$-subset in turn. The remaining evaluations map to a basis of $V$. For each $i$-subset indexing a wedge, evaluation at the forms from disjoint $s$-subsets is a basis of $R_{L-i}^*$ by interpolation with the products of the remaining $L-i$ evaluations. This proves injectivity and counting gives equality of dimensions.

Pull back the $d$-form $\beta$ by $\pi_F$ and contract to get the matrix
$$
 \Phi_e:\bigwedge^y W\otimes M\otimes R_e
             \longrightarrow\bigwedge^x W\otimes M\otimes R_{e+d}.
$$
Its entries have degree $d$ in $F$. Naturality gives $J_{x,y}\Phi_x=C J_{y,x}$, with identity factors understood. Hence $\Phi_x$ is invertible. Multiplying a kernel vector by a nonzero polynomial to reach degree $x$ proves injectivity for $e<x$. Generation from degree $y$ on the right gives surjectivity for $e>x$. Acting on $N$ and multiplying the image at $e=x$ by $N_s$ proves the corresponding surjectivity in (2). The exterior factors are $G(s+x,y)$ and $G(s+y,x)$ by binary Vandermonde division. This proves Theorem 1 from (3), using $e=x+t$.

## 3. One exterior letter with a matrix factor

Let $x=1$, $n=L-1=d+1$ even. On $U_n$ we have the invariant nondegenerate symmetric pairing. On $\operatorname{End}(U_n)\otimes\operatorname{End}(U_h)$ take the partial transpose $\Gamma$ for that pairing on the first factor. An operator $A$ with $A^\Gamma=-A$ gives precisely a skew form on the first factor with entries acting on the second.

**Lemma 2.** For even $n>0$ and every $h>0$ there exists an invertible equivariant $A$ with $A^\Gamma=-A$.

**Proof.** Let $P$ be the equivariant projection onto $U_{n+h}$ inside $U_n\otimes U_h$. Use $A=P-P^\Gamma$. In the basis $v_i=X^{n-i}Y^i$ and $w_j=X^{h-j}Y^j$, the coefficient of $v_k w_l$ in $P(v_i w_j)$, writing juxtaposition for the tensor, is
$$
          {\bf1}_{k+l=i+j}\frac{\binom nk\binom hl}{\binom{n+h}{i+j}}.
$$
This follows by multiplication and normalized polarization. The pairing on $U_n$ has antidiagonal $(-1)^i/\binom ni$. We show $P^\Gamma$ is invertible. Alternatively one could test the projections to all the summands separately.

Take invariant Hermitian products for the compact form with squared basis norms $1/\binom ni$ and $1/\binom hj$. Then $P$ is the average of the rank-one projections onto
$(g v_0)\otimes(g w_0)$ multiplied by $n+h+1$, for $g$ in the compact form with total Haar mass one. Indeed the orbit spans $U_{n+h}$ and the trace fixes the scalar. Since $\Gamma$ commutes with conjugation by the group and sends the first projection at $v_0$ to the projection at $v_n$, the same average for $P^\Gamma$ uses $(g v_n)\otimes(g w_0)$. These vectors span the full tensor product. In fact the highest vector
$$
            (X_1Y_2-Y_1X_2)^i X_1^{n-i}X_2^{h-i}
$$
in each $U_{n+h-2i}$ has a lowering translate by $n-i$ steps with nonzero $v_n w_0$ coefficient, obtained by taking $(-Y_1X_2)^i$ and lowering only the remaining first-factor powers. The determinant is killed by the simultaneous lowering operator. The decomposition is multiplicity free, proving the spanning claim. Thus $P^\Gamma$ is positive definite. On the top summand its eigenvalue is the diagonal entry at $v_n w_0$ of $P$, namely $1/\binom{n+h}{n}<1$. On all the other summands $P=0$. Hence $A$ is invertible. $\square$

## 4. An invariant four-form with invertible matrix

**Lemma 3.** For even $n\ge6$ there is an invariant $\Omega\in\bigwedge^4 U_n^*$ whose bilinear form on $\bigwedge^2 U_n$ is nondegenerate.

This is the $x=2$ case of (3), since then $n=d+3$. We prove the lemma using the multiplicity-free decomposition
$$
               \bigwedge^2 U_n=\bigoplus_{j=1,3,\ldots,n-1} U_{2j}.
$$
For a fixed such $j$, set $k=n-j$ and take the transvectant
$$
 T(f,g)=\sum_{i=0}^k(-1)^i\binom ki
    \left(\partial_X^{k-i}\partial_Y^i f\right)
    \left(\partial_X^i\partial_Y^{k-i} g\right)\in U_{2j}.
$$
It is equivariant by contraction with the determinant, alternating since $k$ is odd, and nonzero at $v_0,v_n$. With the invariant symmetric pairing on $U_{2j}$ form
$$
    P_j(a,b,c,e)=\langle T(a,b),T(c,e)\rangle ,
$$
rescaled to have $P_j(v_0,v_n,v_0,v_n)=1$. As a form on $\bigwedge^2 U_n$ it is supported on the single summand $U_{2j}$ and nondegenerate there. Its alternation up to a nonzero constant is
$$
       \Omega_j(a,b,c,e)=P_j(a,b,c,e)-P_j(a,c,b,e)+P_j(a,e,b,c).
$$

It suffices that each $\Omega_j$ is nonzero. In detail, use the invariant Hermitian product on tensors for the compact form. Full alternation is an orthogonal projection. If the projection of $P_j$ is nonzero its inner product with $P_j$ is nonzero. Thus some alternating invariant is nonzero on $U_{2j}$, since different summands are orthogonal. Each vanishing condition on the space of invariant four-forms then defines a proper linear subspace. A finite union of such subspaces cannot fill it over $\mathbb C$. A form outside the union is nondegenerate on each summand, hence on the entire exterior square.

### Evaluation on four monomials

Write $a^{\underline r}=a(a-1)\cdots(a-r+1)$ and $a^{\overline r}=a(a+1)\cdots(a+r-1)$. For $1\le u\le j$ and $u<k$ one obtains
$$
\begin{aligned}
 (n^{\underline u})^2\,\Omega_j(v_0,v_n,v_u,v_{n-u})
 &=\sum_{i=0}^{u}(-1)^i\binom ui u^{\underline i}
                     k^{\underline i}(j^{\underline{u-i}})^2\\
 &\qquad -(-1)^u j^{\underline u}(j+1)^{\overline u}.                         \tag{4}
\end{aligned}
$$
To see this, the first pairing reduces to the ratio of the middle monomial coefficients of $T(v_u,v_{n-u})$ and $T(v_0,v_n)$. In the latter the coefficient is $(n^{\underline k})^2$. In the former the $i$th term is $(-1)^i\binom ki(u^{\underline i})^2((n-u)^{\underline{k-i}})^2$. Their ratio gives the sum after clearing. The second pairing vanishes by $u<k$. In the third pairing the two transvectants have relative coefficients $j^{\underline u}/n^{\underline u}$ and its negative. The pair of monomials at indices $j-u,j+u$ has pairing relative to the middle of $(-1)^u\binom{2j}j/\binom{2j}{j-u}$, as used in (4).

At $u=1$ the result including $k=1$ is
$$
  n^2\,\Omega_j(v_0,v_n,v_1,v_{n-1})
         =2j(j+1)-n-{\bf1}_{j=n-1}\binom{2j}j.                              \tag{5}
$$
When $k=1$ the extra term comes from $T(v_0,v_1)=nX^{2n-2}$ and $T(v_n,v_{n-1})=-nY^{2n-2}$. At $j=n-1$ the binomial exceeds $2j(j+1)$ for $j\ge5$, by the initial value and successive ratios. Otherwise (5) could vanish only at $n=2j(j+1)$. Since $n\ge6$, this requires $j\ge3$ and $k>3$. Now (4) with $u=3$ gives
$$
 (n^{\underline 3})^2\,\Omega_j(v_0,v_n,v_3,v_{n-3})
                 =2j^2(j+1)^2(2j+1)^2>0.                                  \tag{6}
$$
For example this identity can be verified by substituting $k=2j(j+1)-j$ in (4) and expanding. The [integer check](trace.py) evaluates the two polynomials of degree at most six at $j=0,\ldots,6$. This finishes Lemma 3 and hence Theorem 1.

The restriction at $n=4$ is necessary. There $\bigwedge^4 U_4\simeq U_4$ has no invariant, and already $-D_{1,-1}(2,1)=U_6-U_4+U_2$ has a negative coefficient.

## 5. The hook and the third exterior index

Define
$$
       C_p(x,d)=-D_{p,-1}(x,d)
             =\frac{[d][p+x+y]!}{[p+x][p+y][x]![y]![p-1]!},\qquad y=x+d,
$$
where $[j]!=[1]\cdots[j]$. This follows by canceling the two Gaussian products as in [the hook recurrence](../hook-recurrence/Proof.md#1-the-binary-character).

For $d\ge3$ odd and $p\ge1$, $C_p(2,d)$ is genuine by Theorem 1. Also $[E] C_p(1,d)$ is genuine whenever $E\ge2$, and even $E=1$ works for even $p$. Indeed factorial cancellation gives $C_p(1,d)=C_d(1,p)$, so the last assertion follows from [even-gap transfer](../even-gap-transfer/Proof.md#3-one-map-at-all-twists).

We need two more positive-twist cases with no external factor.

**Lemma 4.** For $x=1,3$, $s\ge t+2$, $t\ge2$ and $d\ge3$ odd, $D_{s,t}(x,d)$ is genuine.

**Proof.** Use [the common-root expansion (8)](../two-column-splitting/Proof.md#4-an-odd-width-gaussian-difference)
$$
  D_{s,t}(x,d)=\sum_{i=1}^{\min(t,y)}
        G(s-i,x+y+t)\,G(i,t-i)\,Z_i,\qquad
        Z_i=G(x+i,y-i)-G(y+i,x-i).
$$
Only $i\le x$ needs attention. We use [the small shifts of invariants](../two-column-splitting/Proof.md#5-two-small-shifts-of-an-invariant). If a factor contains $U_2+U_e-U_0$ plus a genuine remainder with $e=4$ or $8$, multiplication by $G(s-i,x+y+t)$ gives a genuine character. In fact $x+y+t\ge4$ and $s-i>0$.

At $x=1$, $Z_1=G(2,d)-1$ contains $U_2-1$ plus a genuine remainder by the quadratic invariant of $U_2$. Multiplication by $G(1,t-1)=U_{t-1}$ suffices by Clebsch–Gordan.

At $x=3$ write $k=y=d+3\ge6$ even. For $i=1$ we have
$$
             Z_1=G(4,k-1)-G(2,k+1)
                  \succeq 2U_4-U_2+U_0.
$$
At $k=6$ the remainder is $U_{20}+U_{16}+2U_{12}+2U_8$. On increasing $k$ by two, multiplication by the quadratic invariant embeds the old first term in the new one. The new quotient contains $U_{2k+6}$ because its multiplicity is the coefficient at $q^{k-1}$ of $1/((1-q^2)(1-q^3))$. Indeed consecutive weight subtraction in the two rectangles of height four counts partitions with parts $2,3,4$ at $k-1$ and $k-5$, whose difference removes part four. The width caps do not apply at these indices, and $k-1$ is odd and at least five. The second term gains exactly $U_{2k+6}$. This proves the bound, as in [the three missing sites argument](../common-roots/Odd.md#3-three-missing-sites). Multiplying the bound by $[t]$ gives a genuine character at $t=2$ and at $t\ge4$ by Clebsch–Gordan. At $t=3$ it gives $2U_6+U_4+2U_2-U_0$, covered by the shift at four.

For $i=2$, the character $G(5,k-2)$ contains $U_{k+2}$ by multiplying one quadratic highest vector of weight six and $(k-4)/2$ quadratic highest vectors of weight two. The products are nonzero in the polynomial algebra, and $G(5,2)=U_{10}+U_6+U_2$. For $i=3$, $Z_3=G(6,d)-1$ contains $U_2+U_8-1$ plus a genuine remainder by multiplying up from $G(6,3)$ with a quadratic invariant. This is covered by the shift at eight. $\square$

## 6. Application to ordinary Foulkes

The cases $a=b$, [gap one](../super-characters/Adjacent.md), and [even gaps](../even-gap-transfer/Proof.md) are settled separately. At $\ell(\lambda)>a$ the source vanishes. Tails consisting only of ones or empty give equality by [binary reciprocity and the one-letter calculation](../even-gap-transfer/Proof.md#6-comparison-at-even-gaps). Tails with [one two](../hook-recurrence/Proof.md) or [two twos](../paired-twos/Proof.md) already have an all-gap comparison.

It remains to take $\lambda=(A,B,2^l,1^{m-l})$ with $m\ge l\ge3$, $m\le a-2$, $p=m+l$ and $d=b-a\ge3$ odd. The [positive splitting (1)](../two-column-splitting/Proof.md#1-two-results) expresses all multiplicity differences at once, indexed by $U_{A-B}$. Sites $s>a$ give genuine contributions. For $m+2\le s\le\min(a,p)$ the summands are genuine factors times
$$
              D_{s,t}(a-s,d),\qquad p-s+2\le t\le l.
$$
In particular $2\le t\le s-2$. For $\ell(\lambda)\ge a-3$ one has $m\ge a-5$, whence $a-s\le3$. At zero the common-root formula has no subtracted terms, at two use Theorem 1, and at one and three use Lemma 4. In the second ordinary consequence the same occupied contributions are covered instead by Theorem 2 of the splitting.

For the remaining hook, $p\ge a-2$ in both assertions. At $p\ge a$ there is no subtraction. Otherwise the difference is
$$
                       [m-l+1]\, C_p(a-p,d).
$$
If $a-p=2$, use the four-form map. If $a-p=1$, use the matrix map unless $m=l$. In that last case $p$ is even and the transposition in Section 5 applies. This proves both consequences.

In particular the character comparison for $x=2$ works at arbitrary twists and after passage to modules in (2), beyond its use for these specific tails. At $x=1$ the scalar obstruction remains relevant, so the matrix factor in the theorem cannot simply be dropped. The unrestricted ordinary conjecture remains open in this work.
