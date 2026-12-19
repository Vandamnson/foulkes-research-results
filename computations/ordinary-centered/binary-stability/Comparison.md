# Exact stabilization at adjacent odd widths

Research draft of 19 December 2026. Independent mathematical review is pending.

## 1. The comparison and the correction

Work over the complex numbers. Let $b\ge3$ be odd, $a=b-1$ and $\lambda\vdash ab$. We compare the ordinary multiplicities
$$
                   S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
By Pieri we may suppose $\ell(\lambda)\le a$ and pad with zeros to $a$ parts. Let $c=b+1$, $e=\lambda_a$, and record all deviations of the other rows from width $c$ by two partitions
$$
  \sigma=(c-\lambda_{a-1},\ldots,c-\lambda_1)_+,\qquad
  \theta=(\lambda_1-c,\ldots,\lambda_a-c)_+ .
$$
Here the subscript retains just the strictly positive entries. Put $h=|\sigma|$, $v=|\theta|$, $w=h+v$ and $\tau=w-\sigma_1-\theta_1$, using zero first parts for empty partitions. Then $e+v-h=2$ by size. Fixing $\sigma,\theta$ fixes $e$ and determines a sequence of shapes as $b$ grows through odd values, whenever $e\ge0$.

**Theorem 1.** There are nonnegative integers $A\le B$ depending only on $\sigma,\theta$, given by the monomial spaces of Section 2. One has
$$
 \begin{aligned}
       b&\ge w+1                 &&\Longrightarrow\quad S=A,\\
       b&\ge w+1+\sigma_1+\theta_1 &&\Longrightarrow\quad T=B .
 \end{aligned}                                                       \tag{1}
$$
For $w\le b$ one coefficient of a series in Section 4 gives the exact difference $B-T$. In particular
$$
        b=2w-1\quad\Longrightarrow\quad
        T=B-\mathbf1_{\ell(\sigma)\le1,\ \ell(\theta)\le1}.          \tag{2}
$$
Even at the first possible loss the comparison holds. More precisely,
$$
                 \boxed{\qquad b\ge2w-1\quad\Longrightarrow\quad
                                   S\le T.\qquad}                    \tag{3}
$$

For example, take $\sigma=(2)$ and $\theta=(1)$. At $b=5$ this gives $\lambda=(7,6,4,3)$, with $S=T=1$. The limiting counts are $A=1$, $B=2$. The term subtracted in (2) is necessary.

**Corollary 2.** Put $M=\sum_{i=1}^a(\lambda_i-b)_+$, the number of boxes moved from $(b^a)$. For any nonnegative integer $K$,
$$
                    M\le b+K,\qquad b\ge12K+23
                          \quad\Longrightarrow\quad S\le T .       \tag{4}
$$
When $e=0$ the bound $b\ge12K+13$ suffices. These are finite statements for the adjacent odd case. The proof of (4) for $e\ge3$ invokes the [earlier transfer draft](../disjoint-transfer/Surplus.md).

The main point is the exact comparison of the two multiplicities with their limits. In the [earlier construction](../rectangle-window/Comparison.md) one first cleared denominators in a polynomial lift, then paid for a determinant projection. Here the core has dimension at most two. Its ground character can be evaluated before any lifting. This yields the correction in (2) and an exact series for further losses. The unrestricted conjecture remains open in this work.

## 2. Two spaces independent of the width

Let $D=1$ or $2$. Use core letters $x_1,\ldots,x_D$ spanning $H$, additional positive letters $Z$ and negative letters $X$ in dimensions $\ell(\sigma),\ell(\theta)$. Let $V_D$ have a basis of the modes
$$
             [p(x)Z^\eta X^\nu],\qquad
    s=|\eta|,\quad t=|\nu|,\quad s+t>0,\quad \deg p=D+t-s\ge0        \tag{5}
$$
where $p$ is a core monomial. Regard each bracket as one generator, irrespective of its internal degree. Put $m_D=x_1\cdots x_D$. Let $U_D$ be the span of all basis vectors of $V_D$ except
$$
        [(m_D/x_i)Z_j],\qquad [m_D x_i X_k],\qquad
                         [m_D Z_j X_k].                              \tag{6}
$$
At $D=1$ these are all generators of their respective bidegrees $(1,0),(0,1),(1,1)$. At $D=2$ the second and third families leave the pure cubes $[x_i^3 X_k]$ and the pure squares $[x_i^2 Z_j X_k]$.

Let $K_D$ be the group of core permutations and diagonal unitary transformations whose diagonal entries have product one, together with their products. Thus $K_1$ is trivial. A $K_2$-invariant monomial sum has equal total exponents of the two core letters and is symmetric in them. Both properties include an auxiliary tensor factor. For a module $W$ write $[W]_{\sigma,\theta}$ for its joint highest space in the two smaller alphabets $Z,X$. Define
$$
         (A,B)_D=\dim\left[
             \left(\operatorname{Sym}(U_D)\otimes
                        \operatorname{Sym}^e H\right)^{K_D}
                         \right]_{\sigma,\theta},\qquad D=1,2.      \tag{7}
$$
Here $(A,B)_1=A$ and $(A,B)_2=B$. The relevant bidegree is $(h,v)$, hence at most $w$ generators occur.

**Injection.** For clarity we recall the binary map of [the product argument](../reverse-growth/Product.md). On each monomial of the source replace $p(x_1)$ by $x_2p(x_1)$ inside every bracket and keep the auxiliary $x_1^e$. With $k$ brackets the two core degrees are $(k+2,k)$ by the size identity. Apply $x_2\partial_{x_1}$ on the combined core letters, then average over the swap. Each resulting monomial is balanced and none meets a deleted bidegree. The coefficients on each input monomial are nonnegative with some positive. Removing the core letters from each output bracket recovers the original list of small-letter monomials. This determines the entire input monomial, as the old core had dimension one. The supports for distinct inputs are therefore disjoint. The map commutes with both smaller letter groups. This proves $A\le B$.

## 3. Character extraction at finite width

Write $n_1=a=c-2$, $n_2=b=c-1$. In the [dual mixed character formula](../mixed-center/Mixed.md) at reference $c$, the positive types are $(c-e,\sigma)$ and $(c,c-e,\sigma)$, respectively, and the negative type is $\theta$ in both. All columns are symmetric as $c$ is even. Site degree is $D$. The two positive and negative row counts together fit in $n_D$ by construction. See also [the quotient description](../rectangle-window/Comparison.md#2-matrix-and-polynomial-models).

Use $\Lambda_-(W)=\sum_i(-1)^i\bigwedge^i W$ in the character ring. Products denote tensor products. For $k\ge0$ form the virtual core character
$$
  E_{D,k}=\left[
   \operatorname{Sym}^k V_D\ \operatorname{Sym}^e H\
   \Lambda_-\!\left((Z\otimes H^*)\oplus(H\otimes X)
                                 \oplus(Z\otimes X)\right)
                                                    \right]_{\sigma,\theta}.
                                                                         \tag{8}
$$
The brackets now take multiplicities linearly. Only $k\le w$ occurs. The total core degree of every term is $Dk+2$. The factor involving $H^*$ is important for this assertion.

If $F_1=S$ and $F_2=T$, the mixed formula gives
$$
       F_D=\sum_{k\le n_D}
       [\det^c]\left(\operatorname{Sym}^{n_D-k}
          (\operatorname{Sym}^D H)\ E_{D,k}\right).                  \tag{9}
$$
Indeed the pure core modes supply the ground factor. Contractions give the last two summands in $\Lambda_-$. The Weyl denominator between the core and further positive letters gives $\prod_{i,j}(1-Z_j/x_i)$, the first summand. More explicitly, multiplication by this factor and the Weyl denominators internal to the two positive blocks gives the full positive denominator. At the requested dominant type the resulting coefficient equals its multiplicity. Finally tensoring by $\operatorname{Sym}^e H$ and extracting $\det^c$ selects exactly the required core highest weight, also in rational characters.

On $K_D$ the three deleted families (6) transform as the three terms of the exterior factor in (8). In fact $m_D$ is fixed. Thus in the sum over all $k$ that factor cancels the symmetric algebra on the deleted modes. Consequently
$$
                     (A,B)_D=\sum_{k=0}^w \dim (E_{D,k})^{K_D},    \tag{10}
$$
with invariant dimensions extended linearly to virtual characters. For $D=1$ the ground factor in (9) simply completes the core degree to $c$. This proves the first part of (1).

**The binary ground.** At $D=2$ the character of $\operatorname{Sym}^j(\operatorname{Sym}^2 H)$ is the sum, once each, of the two-row characters $(2j-2i,2i)$ for $0\le i\le\lfloor j/2\rfloor$. To check this, the weight $(u,2j-u)$ has multiplicity $1+\lfloor\min(u,2j-u)/2\rfloor$ for $0\le u\le 2j$, by counting monomials in $x_1^2,x_1x_2,x_2^2$. Taking adjacent differences gives the assertion.

A rational irreducible constituent $(P,Q)$ of $E_{2,k}$ has $P\ge Q$ and $P+Q=2k+2$. Its balanced line transforms under the swap by $(-1)^Q$, by writing it as $\det^Q\operatorname{Sym}^{P-Q}H$. Thus it contributes one to the invariant count exactly when $P$ is even. In (9) the necessary complementary type is $(c-Q,c-P)$. By the ground calculation this contributes one exactly when $P$ is even and $P\le c$. These rules apply with the signed coefficient of the constituent.

## 4. A series for the entire correction

For $w\le b$, let $L=2w-b-1$. Denote by $R(z)$ the following series with symmetric function coefficients in $Z,X$. Write $Z^\eta$ and $X^\nu$ for individual monomials, with $s=|\eta|$, $t=|\nu|$ in the product. Use every pair of nonnegative exponent vectors satisfying the displayed conditions.
$$
 \begin{aligned}
 R(z)={}&\frac{1+z+\cdots+z^e}{1+z}
 \prod_i\frac{1-z^2 Z_i}{1-Z_i}
 \prod_j\frac{1}{(1-X_j)(1-zX_j)}
 \prod_{i,j}(1-z^4 Z_i X_j)\\
 &{}\cdot\prod_{\substack{\eta,\nu\\ s+t\ge2\\s\le2+t}}
              \prod_{j=2(s+t-1)}^{s+3t}
                           \frac{1}{1-z^j Z^\eta X^\nu}.
 \end{aligned}                                                       \tag{11}
$$
For $e=0$ the numerator of the first factor is one. Work as a power series at $z=0$, taking a negative coefficient index to give zero.

**Proposition 3.** For $w\le b$ the signed correction is
$$
                  B-T=[z^L s_\sigma(Z)s_\theta(X)]R(z).             \tag{12}
$$

**Proof.** Let $f_i$ be the coefficient of $x^i$ in $\sum_{k=0}^w E_{2,k}(x,1)$, specializing the two core letters to $x,1$. In each summand the midpoint is $k+1\le c$. For $i>c$ the Weyl difference $f_i-f_{i+1}$ counts the total signed multiplicity of constituents with first part $i$. Hence Section 3 gives
$$
                         B-T=\sum_{j\ge0}(f_{c+2+2j}-f_{c+3+2j}).  \tag{13}
$$
This is the coefficient of $z^{2w-c}$ in $z^{2w+2}\sum_k E_{2,k}(z^{-1},1)/(1+z)$.

To compute the latter series before extracting the smaller types, replace $Z$ by $zZ$ and $X$ by $z^3X$ in (8) and multiply the auxiliary character by $z^e$. This supplies exactly $z^{h+3v+e}=z^{2w+2}$. A generator of (5) having first core exponent $i$ contributes $z^{s+3t-i}Z^\eta X^\nu$. Thus the exponents at type $(s,t)$ range from $2(s+t-1)$ through $s+3t$.

At degree one in the smaller letters, the $Z$ denominator has exponents $0,1$ and the numerator from $Z\otimes H^*$ has exponents $1,2$. The $X$ denominator has exponents $0,1,2,3$ and the numerator from $H\otimes X$ has exponents $2,3$. Canceling the common factors and retaining $\Lambda_-(Z\otimes X)$ gives (11). This proves (12).

In (11) the only smaller letters of cost zero in $z$ occur in
$$
                         \prod_i(1-Z_i)^{-1}\prod_j(1-X_j)^{-1}.
$$
All other factors have $z$ degree at least the number of smaller letters they supply. In particular $2(s+t-1)\ge s+t$ for $s+t\ge2$. The cost-zero part contributes one row in each alphabet. By Pieri it supplies at most $\sigma_1+\theta_1$ boxes. Thus a correction requires $L\ge\tau=w-\sigma_1-\theta_1$. The second bound of (1) forces $L<\tau$ and implies $w\le b$. At $L=0$ the correction is precisely the one in (2).

## 5. Recovering the lost copy

It remains to prove (3) at $b=2w-1$. Here $w\ge2$, $b\ge w+1$, and $S=A$. We may assume $A>0$ and both smaller partitions have at most one part. Thus the only small letters needed are a single $Z$ and a single $X$, omitting either if its degree is zero. Every monomial of the specified degrees is highest in those letters.

In the source every undeleted bracket has $t\ge1$ and $s\le t+1$. Hence $h\le2v$ and $v\ge1$. Also $h\ge v-2$ since $e\ge0$. We exhibit an extra balanced target monomial whose swap average stays outside the image of Section 2. For the surviving brackets we use the abbreviations
$$
  P_i=[x_i^2 Z X],\qquad Q_i=[x_i^3 X],\qquad
  R_i=[x_i Z^2 X],\qquad W=[Z^2].
$$
Write $x_1^p x_2^{e-p}$ outside brackets for the auxiliary tensor. Each monomial below contains a $P_i$ or $Q_i$. Neither bidegree ever occurs in the injected source.

* If $v\le h<2v$, put $j=h-v$. Take $j$ brackets $R_i$ and $v-j$ brackets $P_i$. Their total core degree is $2v-j$ and the auxiliary degree is $j+2$. To get first exponent $v+1$, the $P_i$ contribute any even value from zero to $2(v-j)$ and the $R_i$ and auxiliary factor together give every integer from zero to $2j+2$. These sums include $v+1$.
* If $h=2v$, take $R_1^{v-1}WQ_1$ and auxiliary $x_2^{v+2}$. Both core exponents are $v+2$.
* If $h=v-1$, then $h\ge1$ and $e=1$. Take $h$ brackets $P_i$, one $Q_2$ and the auxiliary letter. The first exponent can be any value from zero to $2h+1$, including the balanced value $h+2$.
* If $h=v-2$, then $e=0$. For even $h$ take $P_1^{h/2}P_2^{h/2}Q_1Q_2$. For odd $h\ge3$ take $P_1^{(h+3)/2}P_2^{(h-3)/2}Q_2^2$. At $h=1$ take $P_1[x_1 x_2^3 X^2]$. In all cases the two exponents agree.

The average of each specified monomial over the swap is nonzero and independent of the entire injected space by disjoint support in the mode basis. Therefore $B\ge A+1$. This proves (3), including the boundary where $T=B-1$.

## 6. Returning to the original rectangle

For Corollary 2 use [the transfer comparison](../disjoint-transfer/Surplus.md) when $e\ge3$. Suppose $e\le2$ and $S>0$. We repeat the alternating count at reference width $b$ to keep the constants explicit. Let $r$ be the number of rows longer than $b$. In the dual mixed model the total positive and negative degrees are both $M$, the first positive row has degree $b-e$, and the $a$ sites alternate.

In a nonzero exterior monomial at most one site has degree zero in the negative letters. There are at least $a-1$ occupied sites, so at most $M-a+1$ sites have degree at least two. At least $2a-2-M$ are linear. Of these, at most $M-b+e$ use any positive letter other than the first. All the others must have distinct negative letters. Thus
$$
 \begin{aligned}
       r&\ge 2a-2-M-(M-b+e),\\
       v=M-r&\le 3K+4+e,\\
       w=2v+e-2&\le6K+6+3e.
 \end{aligned}
$$
Consequently $b\ge12K+11+6e$ suffices by (3), proving both claims.

As an example with growing numbers of short and long rows, take $s\ge1$ and
$$
            \lambda=((b+3)^{s+1},(b+1)^{a-2s-2},(b-1)^s,0).
$$
Then $e=0$, $\sigma=(2^s)$, $\theta=(2^{s+1})$, $w=4s+2$ and $M=b+s$. Formula (1) gives both multiplicities exactly for odd $b\ge4s+7$. The source is positive. In the source space of (7) take $s$ brackets of bidegree $(2,2)$ and one of bidegree $(0,2)$. In ordered columns take a squared determinant of $Z$ on the first $s$ and a squared determinant of $X$ on all $s+1$. Supply the unique core powers, one on the first $s$ columns and three on the last. The result is nonzero and symmetric on the repeated bidegree, giving the required highest vector. At $s=1,2$ the respective stable pairs are $(2,17)$ and $(3,122)$.

## 7. Why the universal projection costs degree

The [general projection lemma](../rectangle-window/Comparison.md#11-an-exact-projection-using-products-of-forms) recovers a monomial subgroup average for every homogeneous matrix polynomial of degree $dm$ by pairing it on $SU(d)$ with a ground multiplier of degree $n$, evaluated on the product of the rows. Its sufficient conditions are $n\ge d(d-1)$ and $n\ge(d-1)m$. The second inequality is necessary when $m+n$ is even.

Indeed let $\mathcal L$ be the monomial subgroup of $SU(d)$ and $\chi$ the sign of the underlying permutation. Take
$$
                f(g)=\left(\prod_{i=1}^d (g\mathbf 1)_i\right)^m,
          \qquad \mathbf 1=(1,\ldots,1)^{\mathsf T}.
$$
On $\mathcal L$ it equals $\chi^m$, so its $\chi^n$-weighted average is one. The ground multiplier evaluated on the product of the rows is a polynomial of degree $dn$ in $g$. Act on the right by a conjugate of $\operatorname{diag}(z^{d-1},z^{-1},\ldots,z^{-1})$, with $|z|=1$, whose first eigendirection is the line of $\mathbf 1$. The factor $f$ gains $z^{dm(d-1)}$. Every weight of the multiplier is at least $-dn$. If $n<(d-1)m$ the circle average of their product vanishes, hence so does its Haar integral. This contradicts the required value one.

This obstruction concerns simultaneous recovery for all polynomials. The binary calculation above keeps track of exactly the representations used by the two multiplicities. It avoids the universal recovery requirement. To go beyond (3) through (12), one needs to compare the correction with the surplus $B-A$ for more than the first coefficient, and beyond $w=b$ the site cutoff also needs attention.
