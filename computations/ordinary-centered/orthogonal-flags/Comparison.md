# Rotation bounds for ordinary Foulkes multiplicities

Research draft of 19 December 2026. Independent mathematical review is pending.

## 1. A single rank for the loss

Work over the complex numbers. We seek the ordinary comparison
$$
             S=[s_\lambda]h_a[h_b]\le T=[s_\lambda]h_b[h_a],
                  \qquad a\le b,\quad \lambda\vdash ab .
$$
We describe multiplicities of even inner degree by rotations and those of odd inner degree by a shear. We then use it to account for cancellations in the [alternating formula](../binary-rows/Comparison.md) for adjacent degrees.

Here is the application. Let $b\ge3$ be odd and $a=b-1$. Pad $\lambda$ to $a$ rows, since the source is zero for longer partitions. Set $c=b+1$ and $e=\lambda_a$. Among the first $a-1$ rows let $\sigma,\theta$ list the positive deficits and excesses from $c$ in decreasing order. Then
$$
       h=|\sigma|,\qquad v=|\theta|,\qquad e+v-h=2.
$$
Let $A,B$ be the two [limiting multiplicities](../binary-stability/Comparison.md#2-two-spaces-independent-of-the-width) for fixed $\sigma,\theta$. Our rank description applies to every last row. The cases $0\le e\le2$ are those left by the [earlier transfer](../disjoint-transfer/Surplus.md).

**Theorem 1.** There is a finite space $\mathcal W$ with two subspaces $U,V$ defined by adjacent rotation bounds, allowing a degree bound for the last coordinate. With $F_1$ defined by the first spin count of [the alternating formula](../binary-rows/Comparison.md#4-deleting-successive-rows) using the given $e$, we have
$$
 \begin{aligned}
       B&=\dim V,                    & T&=\dim(U\cap V),\\
       F_1&=\dim(\mathcal W/U),       & F_1-(B-T)&=\dim\bigl(\mathcal W/(U+V)\bigr).
 \end{aligned}                                                          \tag{1}
$$
In particular $0\le B-T\le F_1$ without a restriction on $h+v$. The loss $B-T$ is the rank of the map $V\to\mathcal W/U$.

At $\lambda=(11,6,3,0)$, $a=4$, $b=5$, the separate count $F_1=115$ exceeds $B=68$. Our maps give
$$
       \dim\mathcal W=202,\quad \dim U=87,\quad \dim V=68,\quad
                     \dim(U\cap V)=3.
$$
The missing 50 directions are a quotient in (1). Section 8 explains how this recovers the finite site correction as well as the row cancellations.

The remaining comparison is $S\le\dim(U\cap V)$. The rank description by itself does not prove this inequality in general.

## 2. The polynomial space at the identity

Write $n$ for the outer degree, $d$ for an even positive inner degree and $c=d+2$. Take $\lambda\vdash nd$ with at most $n$ rows and pad to this length. Let $\gamma$ be the decreasing list of positive $c-\lambda_i$ and $\theta$ the decreasing list of positive $\lambda_i-c$. Then
$$
       |\gamma|-|\theta|=2n,\qquad
       p=\ell(\gamma)\ge1,\qquad p+\ell(\theta)\le n.
$$
We may also append zero parts to $\gamma$ as explained below. Let $Y_1,\ldots,Y_p$ be positive letters and let $X$ be a second alphabet of length $\ell(\theta)$.

Use the polynomial algebra on the variables
$$
    [Y^\alpha X^\nu],\qquad |\alpha|=2+|\nu|,\qquad |\nu|\ge0.           \tag{2}
$$
We call each variable a moment. The brackets mean that the entire monomial is a single generator. Let $G_{ij}=[Y_iY_j]$ form the symmetric matrix $G$, and write $M$ for all remaining variables. A change of letters acts on every index of $G,M$. We use row substitutions $Y_i\mapsto\sum_j g_{ij}Y_j$, so the matrix changes to $gGg^{\mathsf T}$.

For each $i,j$ take the derivation $D_{ij}$ acting inside a single bracket by $\partial_{Y_i}\partial_{X_j}$ and on products by the product rule. These derivations kill $G$. Call their joint kernel harmonic. By [the mixed identity](../mixed-center/Mixed.md) and [its polynomial realization](../harmonic-products/Algebra.md#1-harmonic-realization),
$$
    [s_\lambda]h_n[h_d]=
        \dim\{\text{harmonic joint highest polynomials of types }
                              \gamma,\theta\}.                        \tag{3}
$$
Indeed the reference width $c$ is even, so the sites are symmetric. The degree difference forces exactly $n$ brackets. The factorial inner product identifies the quotient by the mixed contractions with the joint kernel. Taking symmetric sites turns each summed contraction into the indicated derivation. Appending zero parts to $\gamma$ leaves the original space unchanged since the additional letters cannot occur. This observation uses (3) at the original dimensions only.

Set $G=I_p$. Write $\mathcal H_\theta$ for the polynomials in $M$ highest of type $\theta$ in $X$ and killed by all the specialized $D_{ij}$. This space is finite because every remaining variable has positive $X$ degree. The specialized derivatives use $[Y_iY_j]=\delta_{ij}$ at the last step. In particular they can send a generator to a constant. The orthogonal group on $Y$ preserves $\mathcal H_\theta$.

For $i<p$ let $R_i$ rotate the $i$th and $(i+1)$st letters infinitesimally, acting inside brackets by
$$
                       Y_i\partial_{Y_{i+1}}-Y_{i+1}\partial_{Y_i}.
$$
A vector has frequencies at most $m$ in this plane if every rotation character $\exp(\mathrm i k t)$ occurring in it has $|k|\le m$. Sign changes of individual letters are also taken inside brackets.

**Theorem 2.** The coefficient (3) is the dimension of the following subspace of $\mathcal H_\theta$.

* Changing the sign of $Y_i$ acts as $(-1)^{\gamma_i}$ for every $i$.
* For $1\le i<p$ the frequencies in the $i,i+1$ plane are at most $\gamma_i-\gamma_{i+1}$.
* The ordinary degree in $Y_p$, counted across all brackets of each monomial in $M$, is at most $\gamma_p$.

The isomorphism is restriction to $G=I_p$. With the signs fixed, the rotation condition at bound $m$ is the kernel of
$$
                 \prod_{k=-m,-m+2,\ldots,m}(R_i-\mathrm i k).
                                                                         \tag{4}
$$
In fact a half-turn acts as $(-1)^m$. Opposite factors in (4) combine over the integers.

## 3. Extension across the leading minors

We prove Theorem 2. A highest polynomial $P$ on $G,M$ satisfies, for every invertible lower triangular $g$,
$$
       P(gGg^{\mathsf T},gM)=\chi_\gamma(g)P(G,M),
                   \qquad \chi_\gamma(g)=\prod_i g_{ii}^{\gamma_i}.     \tag{5}
$$
Let $\Delta_i$ be the leading $i$ by $i$ minor of $G$, with $\Delta_0=1$. On the open set where they are nonzero, symmetric elimination writes $G=LL^{\mathsf T}$ with $L$ lower triangular and diagonal squares $\Delta_i/\Delta_{i-1}$. This determines $L$ up to right multiplication by independent diagonal signs. Therefore a polynomial $f$ at $I_p$ with the stated signs has the unique rational extension
$$
                    P(G,M)=\chi_\gamma(L) f(L^{-1}M).                  \tag{6}
$$
To see rationality, write $L$ as a unit lower triangular matrix times its diagonal. The first matrix is rational in $G$ by elimination. All diagonal exponents in (6) are even by the signs. Possible denominators are products of leading minors. Formula (6) satisfies (5) by uniqueness of the factorization up to signs.

Harmonicity extends along with the function. The contractions transform among themselves under changes of positive letters by the chain rule, and they kill the matrix entries. Thus the specialized equations transport to the open set. The highest conditions for $X$ commute with all these operations. Once (6) is polynomial the equations hold everywhere.

It remains to test each possible pole. Each $\Delta_i$ is irreducible. The singular symmetric matrices of size $i$ are the closure of the rank $i-1$ congruence orbit and the determinant has a simple zero at a diagonal matrix with just one zero. Distinct leading minors therefore give distinct prime divisors.

At $\Delta_p=0$ with all earlier pivots nonzero, reduce the first $p-1$ pivots to one and remove their cross terms. With last entry $s^2$, (6) multiplies a component of last-letter degree $j$ by $s^{\gamma_p-j}$. The exponents are even. This gives exactly the last condition of the theorem.

**A two by two calculation.** For a pole at $\Delta_i$ with $i<p$, use the open set where all other leading minors are nonzero. Lower triangular operations reduce the matrix to identity outside a symmetric invertible two by two block on indices $i,i+1$. Indeed, eliminate the first $i-1$ entries, use the invertible block to clear all its cross terms below it, and eliminate the remaining pivots. These operations and their inverses have no pole there. Square roots of units used for diagonal normalization can be taken locally near any such complex point. The character factors are units as well.

Write $m=\gamma_i-\gamma_{i+1}$. In this block set
$$
       G_*=\begin{pmatrix}s^2&b\\ b&d\end{pmatrix},\qquad
       t^2=s^2d-b^2\ne0,\qquad
       L_*=\begin{pmatrix}s&0\\ b/s&t/s\end{pmatrix}.
$$
Take a nonsingular frame $C$ with $CC^{\mathsf T}=G_*$ and determinant $t$. Such a frame is regular locally even at $s^2=0$. For instance first make a fixed change of basis giving a nonzero first pivot at the point, then use ordinary elimination and undo that change. For $s\ne0$, the rotation $R=L_*^{-1}C$ has first row $(C_{11},C_{12})/s$. Its two eigenvalues on the isotropic letters are
$$
             \frac{C_{11}+\mathrm i C_{12}}s,\qquad
             \frac{C_{11}-\mathrm i C_{12}}s .
$$
Their product is one. A frequency $k$ therefore has pole order at most $|k|$ in $s$. The character of $L_*$ is $s^m t^{\gamma_{i+1}}$, proving regularity when $|k|\le m$ for all components.

For necessity one may take the entries of $C$ as independent variables and substitute $M=C N$ on this pair of indices. Along either of the two divisors $C_{11}\pm\mathrm i C_{12}=0$, with determinant nonzero, exactly one of the two eigenvalues has a pole in $s$ and the other has a zero. Choose the divisor giving a pole for the largest offending frequency of either sign. Its coefficient in $f(N)$ is a nonzero polynomial, and no other frequency has that pole order there. The character cannot clear it. Thus the pullback could not be polynomial. This proves necessity.

Every potential denominator in (6) has now been checked. Polynomiality follows by unique factorization, proving Theorem 2.

## 4. Keeping all but one bound

Return to $a=b-1$ with $b$ odd. On the target $n=b$ and $d=a$. The extra zero row gives
$$
            \gamma=(c,c-e,\sigma_1,\sigma_2,\ldots).
$$
Use at least three coordinates, appending $\sigma_1=0$ if necessary. Number the conditions after the signs in Theorem 2 by $1,\ldots,p$. For $i<p$ condition $i$ is the rotation bound in plane $i,i+1$. Condition $p$ is the last degree bound.

In $\mathcal H_\theta$ require the signs and all conditions **except 2 and 3**. Call this space $\mathcal W$. Let $U$ impose condition 2 inside $\mathcal W$, and $V$ impose condition 3 inside $\mathcal W$. Thus
$$
                 T=\dim(U\cap V),\qquad B=\dim V .                    \tag{7}
$$
The first equality is Theorem 2. For the second, increase $b$ through odd integers holding $\sigma,\theta$ fixed. For all sufficiently large $b$ the prescribed partitions exist, by padding with rows of width $c$. The signs, the entire harmonic space and every condition except 2 are unchanged. The second bound $c-e-\sigma_1$ eventually exceeds every frequency in the finite space. The limit is $B$ by [the binary calculation](../binary-stability/Comparison.md#1-the-comparison-and-the-correction).

We next compute $\dim(\mathcal W/U)$ exactly. The key point is that removing condition 3 frees a third coordinate to rotate along with the first two, before imposing their own bounds.

## 5. The three-coordinate representation

Temporarily keep only the signs past the first three letters and the conditions with index at least four. Denote the resulting space by $\mathcal E$. It carries the full orthogonal action on the first three letters. Set $\beta=(\sigma_2,\sigma_3,\ldots)$. Denote the first three letters by $x,y,z$ and the remaining ones by $Z$.

**Lemma 3.** As a representation of three-dimensional rotations, $\mathcal E$ has precisely the spin multiplicities of the [transfer space](../binary-rows/Comparison.md#4-deleting-successive-rows) $\mathcal P_\beta$. Inversion of all three letters acts as $(-1)^{e+\sigma_1}$.

**Proof.** Apply Section 3 to the tail letters alone. We obtain the space of harmonic polynomials on
$$
                  G=\begin{pmatrix}I_3&0\\0&G'\end{pmatrix},
$$
with arbitrary symmetric tail matrix $G'$, of joint highest types $\beta,\theta$ on $Z,X$. The extension argument works because the tail substitutions preserve the displayed block form, and the mixed quadratic entries remain zero. When the tail is empty there is no extension to perform.

Put $q=x^2+y^2+z^2$. The contracting derivations commute and are locally nilpotent since each lowers $X$ degree. On the selected coordinates $[qY_i X_j]$ they act by independent translations. In fact
$$
             D_{kl}[qY_i X_j]=
      \delta_{ki}\delta_{lj}
       \begin{cases}5&i\le3,\\3&i>3.\end{cases}                    \tag{8}
$$
The values follow by differentiating and using the fixed core and cross entries. Every orbit of the exponential action on points meets the slice where the selected coordinates vanish exactly once. The parameters are the negatives of their values divided by the indicated constants. Restriction to the slice therefore identifies the harmonic ring with a polynomial ring on the remaining coordinates. Its inverse is polynomial by the finite exponential formula. All statements may be made using just the modes of $X$ degree at most $v$, a finite set closed under the derivations. The slice and the normalization respect the orthogonal action on the core and both smaller general linear groups.

For clarity write $H_j$ for degree $j$ in $\mathbb C[x,y,z]/(q)$. It is spin $j$ under rotations. Indeed $x+\mathrm i y$ is a top weight vector in the three-dimensional representation. Its $j$th power survives in the quotient and generates the spin $j$ constituent by the ordinary $\mathfrak{sl}_2$ strings, with weights $-j,\ldots,j$. The dimension of the quotient is $\binom{j+2}{2}-\binom j2=2j+1$. Equivalently the infinitesimal rotations on three coordinates act as the Lie algebra on binary quadratics, preserving the discriminant.

At $u$ tail letters and $t$ letters of $X$, remove the factor $\operatorname{Sym}^u Z\otimes\operatorname{Sym}^t X$ from each generator space. The remaining multiplicities are
$$
 \begin{array}{c|c}
        (u,t)&\text{rotation module}\\ \hline
        (2,0)&H_0\\
        t=1,\quad 0\le u\le3&H_{3-u}\\
        t\ge2,\quad 0\le u\le2+t&\operatorname{Sym}^{2+t-u}H_1 .
 \end{array}                                                       \tag{9}
$$
The first line consists of the entries of $G'$. The second follows by quotienting by the selected coordinates (8), which removes exactly the multiples of $q$ in those degrees. The other generators are unrestricted. Taking the symmetric algebra and extracting the two highest types gives the asserted multiplicities. The parity of the total number of core letters is $v-|\beta|\equiv e+\sigma_1$ modulo two by size. This proves the inversion assertion.

## 6. Two bounds in one basis

Let $m=c-e-\sigma_1\ge0$. In $\mathcal E$ the prescribed signs on $x,y,z$ have exponents $0,e,\sigma_1$ modulo two. Condition 1 bounds the $x,y$ frequencies by $e$. Condition 2 bounds the $y,z$ frequencies by $m$.

Consider one copy of spin $J$. As an orthogonal module this is $H_J$ twisted by $\det^\epsilon$ for $\epsilon\in\{0,1\}$ determined by
$$
             J+\epsilon\equiv e+\sigma_1\equiv m\pmod2 .
$$
Indeed the full orthogonal group in dimension three is generated by rotations and the central inversion. In the polynomial model before the twist, the required exponent parities on $x,y,z$ are $\epsilon,e+\epsilon,\sigma_1+\epsilon$, respectively.

A basis for this sign space is
$$
             x^i y^j z^k,\qquad i+j+k=J,\qquad j\in\{0,1\},
$$
with the stated parities. This is polynomial division by the monic equation for $y^2$. On this basis the two frequency conditions select, respectively,
$$
                     i+j\le e,\qquad j+k\le m.                     \tag{10}
$$
To see this, the largest $x,y$ frequency of a monomial is $i+j$. Its top component is a nonzero multiple of $(x+\mathrm i y)^{i+j}z^k$ modulo $q$, since that product is not divisible by the irreducible quadratic. The value of $j$ is fixed by parity, so distinct basis elements have distinct top frequencies. This prevents cancellation of the largest one in any linear combination. The same proof with $y,z$ gives the second condition. In particular both bounds select spans of subsets of a common basis although the rotations do not commute.

The vectors satisfying the first condition and failing the second correspond exactly to
$$
                    0\le i\le e,\qquad J\ge m+2+i,\qquad
                                     J-m-i\ \text{even}.           \tag{11}
$$
Indeed $j$ is the residue of $e-i$ modulo two, so $i+j\le e$ is equivalent to $i\le e$. The other frequency is $J-i$ with parity $m$. Conversely (11) gives the required parity for $i$, and $J-i\ge2$ leaves room for $j$ with $k=J-i-j$ of the required parity.

Let $a_J(\beta)$ denote the spin multiplicities in (9) after taking the symmetric algebra and extracting the prescribed types. The codimension of $U$ in $\mathcal W$ is therefore
$$
      \sum_J a_J(\beta)
         \#\{i:0\le i\le e,\ J\ge m+2+i,\ J-m-i\text{ even}\}.
$$
This is exactly $F_1$ since the earlier threshold is $D_1=m+2$. Equations (7) and the isomorphism $V/(U\cap V)\simeq (U+V)/U$ prove Theorem 1.

## 7. Odd inner degree and a fixed vector

Now take any outer degree $n$ and any positive odd inner degree $d$. For $\lambda\vdash nd$ with at most $n$ rows, form $\gamma,\theta$ as in Section 2 using $c=d+1$. Write $\gamma=(g,\sigma)$, $h=|\sigma|$, $v=|\theta|$. Thus $g=n+v-h$. The ground now has degree one. Write $Y=(y,Z_1,\ldots,Z_{\ell(\sigma)})$ and use moments $[Y^\alpha X^\nu]$ with $|\alpha|=1+|\nu|$. Set the vector of ground coordinates to
$$
                          [y]=1,\qquad [Z_i]=0 .
$$
Let $\mathcal A$ consist of the polynomials in the positive $X$ degrees which are harmonic at this vector and highest of types $\sigma,\theta$ on $Z,X$. For $f\in\mathcal A$ write $f_k$ for its part with $k$ brackets. Let $N$ act by $y\partial_{Z_1}$ inside brackets and by derivation, with $N=0$ for empty $Z$.

**Proposition 4.** The coefficient $[s_\lambda]h_n[h_d]$ is the dimension of the subspace of $\mathcal A$ satisfying
$$
       f_k=0\quad(k>n),\qquad N^{n-k+1}f_k=0\quad(k\le n).             \tag{12}
$$
Equivalently, in the full polynomial representation on the remaining moments, $f$ is supported on general linear types in $Y$ whose first part is at most $g$.

**Proof.** By the mixed identity the desired positive type before fixing the ground is $(g,\sigma)$. Write the arbitrary ground vector as $(s,u)$ with $s\ne0$ on a dense open set. Formula (5) for this first column now gives the unique extension
$$
            s^g\, f\left(y/s,\ Z_i-u_i y/s\right),             \tag{13}
$$
where the substitutions take place in every moment. The other letters are unchanged. Indeed the lower triangular matrix with first column $(s,u)$ and remaining columns the corresponding coordinate vectors carries the fixed vector to this ground. Its stabilizing freedom at the fixed vector is the lower triangular action on $Z$, already accounted for by the highest conditions. Harmonicity transports as before.

Regularity is precisely the bound $g$ on the $y$ degree after all substitutions $Z_i\mapsto Z_i-u_i y$. The maximal such degree is the largest first part in the general linear support. To verify the latter assertion, first allow arbitrary changes of letters. The maximal degree is then the largest first part by highest weight theory, since the span of the translates contains the irreducible constituents in the cyclic submodule. A generic matrix of substitutions factors into a first-column shear times a matrix with first column a multiple of the first coordinate vector. The latter substitution cannot increase $y$ degree. Thus the shears already detect the maximum.

In fact the first shear alone suffices. The lower triangular group on $Z$ sends the first coordinate vector to a dense open set of vectors $u$. Its substitutions preserve $y$ degree and act on $f$ by a character, so the same degree test applies on that open set. Now $f_k$ has $y$ degree $k+v-h$ before shearing. Its successive Taylor coefficients are powers of $N$ divided by factorials, with distinct $y$ degrees. Different $k$ remain separate. The maximum additional degree allowed is $g-(k+v-h)=n-k$. This proves (12).

The criterion does not require the separate $f_k$ to be harmonic. Since $k\le v$ and the first shear uses at most $\sigma_1$ letters, (12) is automatic for $n\ge v+\sigma_1$.

**Adjacent source.** At $n=a$, $d=b=a+1$ odd we have $g=c-e$ and the notation of Section 1. Taking sufficiently large odd widths with $\sigma,\theta$ fixed proves $\dim\mathcal A=A$. In particular $a\ge v+\sigma_1$ suffices for $S=A$.

## 8. What cancels

For $0\le e\le2$, Theorem 1 gives the following identity for the signed terms in [the row formula, equations (3) and (6)](../binary-rows/Comparison.md#4-deleting-successive-rows).
$$
                 F_2-F_3+F_4-\cdots-C_2
                             =\dim\bigl(\mathcal W/(U+V)\bigr)\ge0 .           \tag{14}
$$
This accounts for **all** the later rows and the term $C_2$ for the finite number of sites in a single quotient. The claim is about the combined quantity.

For $\lambda=(11,6,3,0)$ one has $\gamma=(6,6,3)$ and $\theta=(5)$. The [direct matrix calculation](https://github.com/Vandamnson/foulkes-research-results/blob/main/computations/ordinary-centered/orthogonal-flags/rotation.py) first imposes signs, with or without the degree bound three on the last letter. It then takes the joint kernel of the contractions, the frequency-zero condition on $x,y$ and the frequency bound three on $y,z$. The dimensions are
$$
 \begin{array}{l|rrrr}
   &\text{initial}&\text{harmonic}&x,y&y,z\\ \hline
   \text{without degree bound}&2108&940&202&87\\
   \text{with degree bound}&1022&394&68&3 .
 \end{array}
$$
The rank drop is $115-65=50$, agreeing with $102-55+4-1$ in (14). The first term without the degree bound really is too large for the stable target. Restoring the bound implements the necessary reduction.

Finally let $P_a$ record the left sides of (12), and let $Q_m$ be (4) on $V$ for plane $2,3$ at $m=c-e-\sigma_1$. The ordinary comparison in this range is exactly
$$
                         \operatorname{rank} Q_m
                             \le B-A+\operatorname{rank}P_a .       \tag{15}
$$
For the example this is $65\le61+5$. More generally $B-A\ge F_1$ now suffices at any width. When that estimate fails, (15) asks how much of the source loss or of the quotient in (14) is available. Establishing that comparison in general remains open.
