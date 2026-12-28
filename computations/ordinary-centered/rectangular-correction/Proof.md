# The interaction for a rectangular tail of threes

Research draft, 28 December 2026. We work over $\mathbb C$ in the ordinary characteristic-zero Foulkes problem. Independent mathematical review and formal verification are pending.

## 1. Result

Put $r\ge3$, $\nu=(3^{r-1})$, $p=3(r-1)$, and $\lambda=(A,B,\nu)\vdash ab$. Thus $\ell(\lambda)=r+1$. Work with $b>a\ge r+1$, $A\ge B\ge3$.

**Theorem 1.** Suppose $b-a$ is even. Then
$$
            [s_\lambda]h_b[h_a]\ \ge\ [s_\lambda]h_a[h_b]                     \tag{1}
$$
in either of the following ranges.

* $a<2r$, for all first two rows.
* $a\ge2r$, with
  $$
       B\le
       \begin{cases}
              2a-1,&r=3,\\
              2a+\binom{r-2}{2}+1,&r\ge4 .
       \end{cases}                                                          \tag{2}
  $$

The first range is from [pairing early and late generators](../one-short/Proof.md). Here we compute what happens at and beyond the threshold $2r$. The main result of the calculation is an exact formula valid **at both parities and for all top rows**. It reduces the remaining correction to four marked-partition expressions. Section 7 proves their individual signs in (2). There is no assertion that (2) is optimal. The unrestricted conjecture remains open here.

We use $U_l=\operatorname{Sym}^l\mathbb C^2$ for the binary special linear group and $G(i,j)=\operatorname{Sym}^j U_i$. Negative indices give zero. A product of characters denotes tensor product. Write $V\succeq W$ when the difference is genuine, allowing zero. Define
$$
    K_{n,c}=\sum_{\substack{A'+B'=nc-p\\ A'\ge B'\ge3}}
             [s_{(A',B',\nu)}]h_n[h_c]\,U_{A'-B'},\qquad
    Y_{n,c}=\sum_{i=r+1}^{\min(p,n)} G(c,n-i)P_{i,c}.
$$
Here $P_{i,c}$ is the image of the transverse highest space of type $\nu$ in the binary shear invariants upon keeping monomials with positive transverse degree at all $i$ sites. See [the occupied-site construction](../one-short/Proof.md#3-occupied-sites) for the identification of the invariant space with $K_{i,c}$. We use the unbounded comparison
$$
                  Y_{b,a}\succeq Y_{a,b}\qquad (b-a\text{ even})              \tag{3}
$$
from [Proposition 6 there](../one-short/Proof.md#7-cancellation-and-return-to-ordinary-multiplicities). No assumption $a<2r$ is needed for (3).

For integers $h,t,M,\beta$ define
$$
   Z_{n,c}(h,t,M,\beta)=\sum_{i=t}^{\min(n-M,c+1-h)}
     (-1)^{i-t} G(c,n-M-i)\,\bigwedge^i U_{c-h}\, U_{Mc+\beta-hi}.            \tag{4}
$$
Use empty sums as zero. All nonempty terms below have nonnegative last index.

**Theorem 2.** For every $n\ge1$ and $c\ge r+1$,
$$
                       K_{n,c}=Y_{n,c}+\sum Z_{n,c}(h,t,M,\beta)               \tag{5}
$$
where the sum uses the following four rows.

| $h$ | $t$ | $M$ | $\beta$ |
|---|---|---|---|
| 3 | $r$ | $r$ | $1-r$ |
| 4 | $r-1$ | $r+1$ | $-r-1$ |
| 3 | $r-2$ | $r+3$ | $-r-9$ |
| 4 | $r-2$ | $r+3$ | $-r-13$ |

One sees two cohomology constituents before accounting for their interaction. Their separate contributions would be $Z_{n,c}(1,r,r,1-r)$ and $Z_{n,c}(1,r,r+1,-r-3)$. For example at $r=3,n=c=6$ these give total dimension 280. The connecting map below has rank 209. The dimension in (5) beyond $Y$ is 71.

## 2. The two constituents

We give details of the passage from shear cohomology to the connecting map. Fix $c\ge r+1$ and let $S=\operatorname{Sym}(U_c)$ act by pure binary generators in the outer symmetric algebra, increasing the site count. Let $V_l$ denote the transverse $\nu$ multiplicity in the positive shear cohomology at $l$ sites. The shears add combinations of binary letters $X,Y$ to the $r-1$ transverse letters $Z_1,\ldots,Z_{r-1}$.

By [the shuffle calculation](../third-width-transfer/Proof.md#4-positive-shear-cohomology) all the positive cohomology is in degree $r-1$. Its two possible shuffles have the inserted part zero or two. Their centered shapes are $(2^{r-1})$ and $(2^r)$, respectively. Indeed the retained shapes have parts at most two, and the size test eliminates any one. For $(2^k)$ there is precisely one copy from $k+1$ sites onwards. The bound by one follows because only $k$ quadratic site sums can occur, and the square of the determinant on the $k$-dimensional sum-zero space supplies a copy at $k+1$ sites. Multiplication by $X^c$ preserves this highest multiplicity. Thus $V=\bigoplus_l V_l$ has an exact sequence of graded $S$-modules
$$
 \begin{gathered}
          0\longrightarrow B'\longrightarrow V\longrightarrow A'\longrightarrow0,\\
  A'_l=U_{lc-r+1}\quad(l\ge r),\qquad
  B'_l=U_{lc-r-3}\quad(l\ge r+1),
 \end{gathered}                                                              \tag{6}
$$
each zero below its initial degree. The smaller type cannot map to the larger in the next degree by the binary tensor rule. On each subquotient the action is ordinary multiplication of binary forms, after normalization. In fact the top binary parts are carried injectively by $X^c$, by the maximal first-letter slice argument in the cited calculation, and the binary map into the highest possible type is unique. This reasoning does not require the two types to split as $S$-modules.

### The cross term is nonzero

Write $N=rc-r+1$. In degree $r$ the only type is $U_N$. Its multiplication by $U_c$ projected to $B'_{r+1}$ must be a multiple of the second transvectant by Clebsch–Gordan, since the output is $U_{N+c-4}$. We show that this multiple is nonzero.

Let $\theta$ be the exterior product of the $r-1$ cochain variables dual to the shears $Y\partial_{Z_i}$. Write $D(X,Z)$ for the determinant of those $r$ rows on $r$ sites, and $D(X,Y,Z)$ for the full determinant on $r+1$ sites. Representatives of the two indicated binary highest classes are
$$
       D(X,Z)^2\prod_{i=1}^r X_i^{c-2}\,\theta,\qquad
       D(X,Y,Z)^2\prod_{i=1}^{r+1} X_i^{c-2}\,\theta .
$$
They have the required transverse type since the squared determinants and $\theta$ contribute respectively two and one to every transverse row. Both are closed. The $X$ shears kill the coefficients, and the $Y$ cochains are already present. They are orthogonal to boundaries for the factorial monomial inner product and the orthonormal exterior basis. Indeed contraction of an $X$ cochain kills $\theta$, and the adjoints of the $Y$ shears on the coefficients are the operators $Z_i\partial_Y$, which annihilate these determinants and powers. The binary raising operator kills both representatives.

Multiply the first representative by a new pure site $X^{c-2}Y^2$ and symmetrize. Its pairing with the second representative is nonzero. By site symmetry it suffices to use the new site last. The coefficient of $Y_{r+1}^2$ in the squared full determinant is exactly the previous determinant squared, so the inner product is a positive norm times a positive factor. Orthogonality to boundaries makes this a test on cohomology. Since the two binary types in the new degree are orthogonal for the compact group, the second transvectant indeed occurs.

## 3. The connecting map on cycles

Let $\operatorname{Tor}_j$ denote outer Koszul homology over $S$ with the trivial residue field. For either module in (6), with initial degree $m$ and initial representation $U_D$, $\operatorname{Tor}_j$ is concentrated at total degree $m+j$ and equals
$$
                    \bigwedge^j U_{c-1}\otimes U_{D-j} .                     \tag{7}
$$
This is [the evaluation bundle calculation](../third-width-transfer/Proof.md#51-which-part-of-the-koszul-resolution-contributes). The kernel of evaluating $U_c$ at a point $x$ of the binary line is $U_{c-1}\mathcal O(-1)$, by division by the point bracket. Take the exterior Koszul complex of this line quotient at fixed total degree minus $m$ and twist by $\mathcal O(D)$. It resolves the corresponding exterior power of the kernel. Terms and surviving exterior powers have no higher cohomology since $D\ge c$. This gives (7).

At fixed total degree $r+j$ let
$$
          \delta_j:\bigwedge^j U_{c-1}\otimes U_{N-j}
                   \longrightarrow
                    \bigwedge^{j-1} U_{c-1}\otimes U_{N+c-j-3}                 \tag{8}
$$
be the connecting map from $\operatorname{Tor}_j A'$ to $\operatorname{Tor}_{j-1}B'$. We need $r\le j\le c+1$. At the initial coefficient degree of either module there is no incoming Koszul boundary. Thus we can use the cycles directly. A lift from $A'_r$ is unique since $B'_r=0$. The only part of its differential left after the cycle condition is the nonzero cross term of Section 2.

Use affine coordinates $t_1,\ldots,t_j$ for the exterior slots, and $x$ for the coefficient. For $j\le c$ an input cycle can be written
$$
       \prod_{i<k}(t_i-t_k)\prod_i(t_i-x)\ P(x;t_1,\ldots,t_j).
$$
The polynomial $P$ is symmetric in the $t_i$ of degree at most $p'=c-j$ in each, and of degree at most $L=N-j$ in $x$. Throughout we homogenize with these degrees. This is (7) in polynomial form. Write $t=t_j$, $T=(t_1,\ldots,t_{j-1})$, and $V_T(x)=\prod_{i<j}(x-t_i)$.

Applying the second transvectant in the final variable and $x$ gives, up to a nonzero common factor, the full differential since the $j$ terms agree after the alternating signs. In affine coordinates it uses
$$
           N(N-1)\partial_t^2-2(c-1)(N-1)\partial_t\partial_x
                                 +c(c-1)\partial_x^2
$$
at $t=x$, by homogenizing degrees $c,N$. On $(t-x)\Phi(t,x)$ the result is
$2(N+c-1)((N-1)\Phi_t-(c-1)\Phi_x)$ at $t=x$. Take
$\Phi=V_T(t)V_T(x)P(x;T,t)$, suppressing the Vandermonde in $T$. Dividing by the output cycle factors leaves
$$
   Q=(N-c)V_T'(x)A+
             V_T(x)\big((N-1)P_t-(c-1)P_x\big)\big|_{t=x},
            \qquad A=P(x;T,x).                                               \tag{9}
$$
Here $P_x$ denotes the derivative before the substitution. In particular the scalar from the transvectant is immaterial to the kernel.

## 4. Kernel and cokernel

**Lemma 3.** For $r\le j\le c+1$, the following are identities of binary characters.
$$
 \begin{aligned}
 \ker\delta_j
  &= U_{N-3j}\,\bigwedge^j U_{c-3}
      + U_{N+c-4j+2}\,\bigwedge^{j-1} U_{c-4},\\
 \operatorname{coker}\delta_j
  &= U_{N+3c-3j-1}\,\bigwedge^{j-3} U_{c-3}
      + U_{N+3c-4j-2}\,\bigwedge^{j-3} U_{c-4}.
 \end{aligned}                                                              \tag{10}
$$
A term with zero exterior power space is omitted regardless of the other index.

**Proof.** For $j\le c$ abbreviate $V_T(x)$ by $V_0$. If $Q=0$, evaluate (9) along $x=t_i$ for $i<j$. As $N>c$ and the roots are generically simple, $V_0$ divides $A$. Write $A=V_0 B_0$. At $x=t_i$ symmetry gives $P_t|_{t=x}=\partial_{t_i}A=-V_0'B_0$. The chain rule then gives $P_x|_{t=x}=2V_0'B_0$ there. Dividing (9) by $V_0$ and restricting to $x=t_i$ now gives $-3(c-1)V_0'B_0$. Thus $V_0^2$ divides $A$. Conversely this divisibility makes $Q$ divisible by $V_0^2$ by the very same formulas. All these divisibilities hold in the polynomial ring since they hold on a dense open set of each of the distinct linear divisors.

We record the restriction used to count lifts. For a distinguished binary variable of degree $l$ and $k$ symmetric binary variables of degree $w$ each, substituting the distinguished variable for the last of the symmetric ones is onto in the range $l\ge k-1,\ w\ge0$. The kernel consists of multiples of the product of the $k$ point brackets. Indeed vanishing forces each bracket to divide by symmetry, and dimension equality gives surjectivity.
$$
          U_l G(k,w)=U_{l-k}G(k,w-1)+U_{l+w}G(k-1,w).                         \tag{11}
$$
For example the dimensions are given by $(l+1)\binom{k+w}{k}$ on the left and by
$(l-k+1)\binom{k+w-1}k+(l+w+1)\binom{k+w-1}{k-1}$ on the right. Negative degree spaces are zero.

Apply this restriction to $P\mapsto A$. The polynomials with $V_0^2\mid A$ have restriction space
$$
                 U_{L+p'-2(j-1)}\,G(j-1,p'-2).
$$
All such $A$ have a lift to $Q=0$. In fact for any first lift we can change $P$ by
$$
                \prod_{i=1}^j(t_i-x)\ P_1(x;t_1,\ldots,t_j).
$$
By (9) this changes $Q$ by a nonzero multiple of $V_0^2 P_1(x;T,x)$, with coefficient up to sign $N+c-2$. Here $P_1$ has degrees $L-j,p'-1$. For $p'\ge1$ its restriction covers all possible quotients $Q/V_0^2$ by (11), since $N\ge3j-1$ when $j\le c-1$. For $p'=0$ only $A=0$ is allowed and the input restriction is injective. The remaining freedom in a kernel lift is another full bracket product, giving
$$
                    U_{L-2j}\,G(j,p'-2).
$$
This proves the first line of (10) by Vandermonde division.

For the second line put $k=j-1$, $w=c-j+1$, $X=N+c-j-3$, $Y=X-k+2$. Subtracting the image, using (11) on the input, gives
$$
   U_XG(k,w)-U_{X-2k}G(k,w-2)
          -U_YG(k,w-1)+U_{Y-2k}G(k,w-3).                                    \tag{12}
$$
Indeed the image has the contribution $U_YG(k,w-1)-U_{Y-2k}G(k,w-3)$ from restrictions modulo $V_0^2$ and $U_{X-2k}G(k,w-2)$ from changes of lifts. Pair each two-step difference in (12) into single steps by (11). With $D=X+w$ this gives
$$
   U_DG(k-1,w)+\big(U_{D-k-1}-U_{D-k+1}\big)G(k-1,w-1)
                       -U_{D-2k}G(k-1,w-2).
$$
Another application of (11) to the two pairs gives
$U_{D+w}G(k-2,w)+U_{D+w-k-2}G(k-2,w-1)$, as claimed. Terms with negative symmetric exponent vanish. For $j=c+1$ the input is zero and the output is $U_{N-4}$, which is exactly (10). $\square$

## 5. Proof of the four-term formula

Use the outer Koszul complex on the pure binary generators, with its exterior index $i$ placed in degree $-i$, together with the shear cochains. We recall [the Euler calculation (14)](../third-width-transfer/Proof.md#51-which-part-of-the-koszul-resolution-contributes). The subcomplex of shear invariants has Euler characteristic at site count $l$
$$
                    \sum_i(-1)^i\bigwedge^i U_c\, K_{l-i,c}.
$$
The total complex has no negative cohomology since the outer differential resolves the quotient by pure generators. The image of the invariants in total degree zero is $P_{l,c}$. Thus the displayed Euler characteristic equals $P_{l,c}$ plus the negative-degree cohomology of the quotient complex counted with sign $(-1)^{u+1}$ in degree $u<0$, by the long exact sequence.

The quotient has only one nonzero row after taking shear cohomology, in degree $r-1$. Its subsequent cohomology is the Koszul homology of $V$ from (6). It contributes for $i\ge r$ with sign $(-1)^{i-r}$. By the long exact sequence on (6) and concentration (7) the only contributions at index $i$ are
$$
            \ker\delta_i\quad(l=r+i),\qquad
            \operatorname{coker}\delta_{i+1}\quad(l=r+i+1).
$$
This also shows directly why adding the two split calculations overcounts by
$G(c,n-2r)\operatorname{im}\delta_r$ after convolution. For $j>r$ an image would occur in two adjacent indices with opposite signs. At $j=r$ only the kernel side is counted.

Convolve with $G(c,n-l)$ to recover $K_{n,c}$, using the reciprocal symmetric and exterior series. In the two kernel terms in (10) take the new exterior indices $i$ and $i-1$ respectively. In the two cokernel terms take $i-2$. These substitutions give precisely the four rows of Theorem 2, including the lower cutoffs, proving (5). $\square$

## 6. Marked partitions

For positive $h,t$ define $F^h_t(l,c;q)$ as follows. Sum over partitions $\mu$ of height at most $l$ and width at most $c$. If $d$ is the number of distinct parts at least $h$, weight $\mu$ by $\binom{d-1}{t-1}q^{|\mu|}$ for $d\ge t$, and zero otherwise. Take $F=0$ for $l<0$. By marking $i$ distinct part sizes at least $h$ and removing one of each,
$$
 F^h_t(l,c;q)=\sum_{i=t}^{\min(l,c+1-h)}(-1)^{i-t}
       q^{hi+\binom i2}\binom{c+1-h}{i}_q\binom{c+l-i}{c}_q .                \tag{13}
$$
Indeed the partial alternating sum of $\binom d i$ gives the stated binomial multiplicity. The subscript denotes ordinary Gaussian polynomials. Alternatively, exclude the largest part size from the marking and choose $t-1$ of the others. Separating one copy of the largest part $D$ gives for $l\ge t$
$$
 F^h_t(l,c;q)=q^{(t-1)h+\binom{t-1}2}
        \sum_{D=h+t-1}^c q^D
                \binom{D-h}{t-1}_q \binom{l-t+D}{D}_q.                       \tag{14}
$$

For a fixed row of Theorem 2 put $q=z^{-2}$, with $z$ the binary torus variable, and $F(q)=F^h_t(n-M,c;q)$. Formula (4) gives
$$
      (1-q)Z_{n,c}=z^{nc+\beta}\big(F(q)-q^{nc+\beta+1}F(q^{-1})\big).         \tag{15}
$$
In fact the product of the Gaussian polynomials in (13) has degree
$i(c+1-h-i)+c(n-M-i)$, and the last binary string contributes the difference of two monomials at distance $Mc+\beta-hi+1$. This gives both exponents in (15).

Define
$$
   D(q)=F^h_t(b-M,a;q)-F^h_t(a-M,b;q),\quad
   L_B=B+\frac{p+\beta}{2},\quad L'_B=ab+\beta+1-L_B.
$$
In the row's contribution to the ordinary comparison the multiplicity at $U_{A-B}$ is therefore exactly
$$
                         [q^{L_B}]D(q)-[q^{L'_B}]D(q).                       \tag{16}
$$
This follows from taking weight $A-B$ minus weight $A-B+2$. All four rows have $p+\beta$ even. Thus (16) also specifies a finite sign test outside (2), with no exterior alternation.

## 7. An injection past the first width boundary

**Lemma 4.** Suppose $b>a$, $h\ge2$ and $h-1\le M\le a$, and set $d_0=\max(t-2,0)$. Then
$$
       [q^l]\big(F^h_t(b-M,a;q)-F^h_t(a-M,b;q)\big)\ge0
             \qquad\left(l\le 2a+h d_0+\binom{d_0}{2}\right).                \tag{17}
$$

**Proof.** Use (14) on the source. A partition carries $t-1$ marked distinct sizes at least $h$, excluding its largest size. Send every partition of width at most $a$ to itself, keeping its marks. These images have height at most $a-M$.

The remaining partitions have a largest part $D>a$. Their second part, if present, must be at most $a-1$. Otherwise their size is at least $2a+1+h d_0+\binom{d_0}{2}$, since there must be at least $d_0$ further distinct sizes at least $h$. Remove $D$. Append two entries
$$
                           h-1,\qquad M-h+1 .
$$
The second can be zero. Pad with zeros to length $D-M$, add one to every entry and sort. There is room since the length before padding is at most $a-M+1$. The resulting height is $D-M$, strictly greater than $a-M$ and at most $b-M$. The width is at most $a$ since all entries before the addition are at most $a-1$. The removed weight $D$ has been restored exactly.

Mark each previous marked size increased by one. Now interpret the target marking rule as excluding the **smallest** size at least $h$, an equally valid count. This smallest size is $h$ because of the appended entry $h-1$, and every transported mark is larger. For the earlier identity images one may convert between the two conventions simply by rank in the ordered list of allowed sizes. The height separates the two kinds of images. For the new images it also recovers $D$. Subtract one, remove the fixed two entries and padding, and decrease the marked sizes by one to recover the source. Even if a new entry coincides with a marked size the inverse is unambiguous since the marks refer to sizes. This proves injectivity. $\square$

**Proof of Theorem 1.** The range $a<2r$ was given above. Let $a\ge2r$. We check both indices in (16). If $F^h_t(n-M,c)$ is nonzero, its degree is at most
$$
                         (n-M)c-\binom t2,
$$
because of the $t$ distinct required sizes. Thus neither reflected coefficient can enter if $L_B\le Ma+\beta+\binom t2$. For the direct coefficient use (17). Both conditions hold under (2).

For explicit arithmetic the upper bounds on $B$ from (17), after subtracting $2a$, for $r\ge4$ form the following list in row order.
$$
     \binom r2-2,\qquad \binom r2-4,\qquad
     \binom{r-2}2+1,\qquad \binom{r-1}2+1.
$$
The third is smallest, with ties allowed. At $r=3$ the bounds are $1,-1,3,5$. In each row $h-1\le M\le a$. To check reflection, the upper bounds on $B$ are $Ma+\binom t2+(\beta-p)/2$. Their differences from the bound in (2) increase with $a$. At $a=2r$ and $r\ge4$ these differences in order are
$$
        2r^2-4r-2,\qquad 2r^2-3r-2,\qquad
        2r^2-4,\qquad 2r^2-6 .
$$
At $r=3$ the differences are $6,9,16,14$. Therefore (16) is nonnegative in every row. Add (3) and apply (5) to finish. $\square$

### Remaining sign problem

Above (2) one must control partitions with a second part at least $a$ on the source, and eventually both indices of (16). The four-term formula continues to hold. For the ordinary conclusion at even gaps it would suffice to prove that the **sum** of (16) over the four rows is always nonnegative. The individual comparisons in [the finite checks](correction.txt) are stronger than this sufficient condition in the tested range. For arbitrary odd gaps the comparison (3) also needs its own justification.
