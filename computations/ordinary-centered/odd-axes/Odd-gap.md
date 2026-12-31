# Odd gaps by exchanging a subset of the sites

Research draft of 31 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending.

Work over $\mathbb C$. Use the [notation and complementary formula of the main proof](Proof.md), §1. Let $b=a+g$ be odd, $\lambda\vdash ab$ with $\lambda_1=b+2$, and $q=b+2$. Assume $S>0$. Thus $S=1$ and $\sigma=(q-\lambda_a,\ldots,q-\lambda_1)$ has Frobenius coordinates $(\alpha_i\mid\alpha_i-1)$ for a strict partition $\alpha$ of $a$. Put $h=\alpha_1=\ell(\sigma)\le a-1$. In particular $\sigma_1=h+1$.

**Proposition (proposed).** The comparison holds for $g\ge a$ of either parity. For odd $g\ge3$ it also holds in each of the following ranges.

- $h\le g-1$.
- $h=g$ and $g\ge7$.
- $h=g+1$ and $g\ge9$.
- $h\le g+1$ and $g\mid a$.

### The large gaps

Suppose $g\ge a$ and $g$ odd. Then $a$ is even and $g-1\ge a$. Subtract $g-1$ from each of the $a$ rows and reduce $b$ to $a+1$. This is a valid label since $\lambda_a=g+w+1$ with $w=a-h\ge1$. The complementary label and parity are unchanged, so the new source still has multiplicity one. Apply the [first-row theorem](../full-determinant/First-rows.md) at this smaller parameter. Multiply the resulting target highest vector by a nonzero element of type $((g-1)^a)$ on $g-1$ columns of degree $a$, using the [even-width rectangle construction](../disjoint-transfer/Surplus.md), §1. Multiplication takes place in a polynomial algebra and adds the highest weights. For even $g\ge a$ use the diagonal $b'=a$ and the rectangle $(g^a)$ in exactly the same way. The reduced first part is then $a+2$ and the comparison at the diagonal is equality.

### The polynomial at smaller gaps

Assume now $a>g$ with $g$ odd and $h\le g+1$. The target asks for $(q^g,\sigma)$ in $\Lambda^b\operatorname{Sym}^{g+2}$. Use $h$ letters for the decomposable exterior highest vector
$$
          f=\bigwedge_{\substack{1\le i\le\ell(\alpha)\\i\le j<i+\alpha_i}} y_i y_j.
$$
In polynomial notation $f(Y)$ is alternating on $a$ columns, of degree two in each. Normalize to norm one, embedding symmetric powers as symmetric tensors and exterior powers as alternating tensors isometrically.

Set $d=g+2$. Choose a nonzero symmetric polynomial $P$ on $a$ columns of height $g$, of degree $g$ per column and row character $\det^a$. It exists since $a$ is even and $a>g$, by the same rectangle construction. Normalize it too. Partition the $b$ columns of a matrix $\left(\begin{smallmatrix}X\\Y\end{smallmatrix}\right)$ of heights $g,h$ into a set $R$ of $g$ ordered reserve columns and its ordered complement $A$ of $a$ columns. Consider
$$
 F=\det(X_R)^d P(X_A) f(Y_A-Y_R X_R^{-1}X_A).
$$
This is polynomial since $f$ has width $h+1\le d$. Indeed matrix Cauchy expresses $f$ using products of $h+1$ initial minors, and one copy of $\det(X_R)$ clears each minor by block elimination. It has degree $d$ at every site and is highest of the desired type by shear invariance and the separate row characters. It alternates on both $A$ and $R$, using odd $d$. We will show that its full alternation is nonzero.

## 1. An exact scalar formula

Use the sum over signed shuffles with the identity term of coefficient one. Set $X_R=I$, $Y_R=0$ and take the inner product with $P(X_A)f(Y_A)$, projecting to its multidegrees. The scalar is
$$
  1+\sum_{k=1}^g(-1)^k \binom gk\binom ak
     \sum_{\theta} p_k(\theta)\,
         \frac{t_k(\nu)}{\dim\mathbf S_\nu\mathbb C^g},\qquad
   \nu=(d-\theta_k,\ldots,d-\theta_1).                              \tag{1}
$$
Here $p_k(\theta)$ is the squared norm in $f$ of the $\theta$ component on $k$ selected sites, and $t_k(\nu)$ is the squared norm in $P$ of the $\nu$ component on $k$ selected sites. The inner sum ranges over the $\Lambda^k\operatorname{Sym}^2$ types allowed in $h$ variables. Their widths are at most $k+1\le d$. The $k$-site part of $P$ lies in $\operatorname{Sym}^k\operatorname{Sym}^g$. All summands inside each signed group are nonnegative.

To verify (1), take the representative swapping the first $k$ positions of $R$ and $A$ in order, of sign $(-1)^k$. The displayed binomial factors count the choices. Each signed shuffle contributes equally at a given $k$. Relabeling the ordinary columns acts on the test by the sign through $f$. A permutation of the reserve labels can be undone on the identity matrix by the inverse permutation of the rows of $X$. This contributes its sign through the row character $\det^q$ of the shuffled polynomial, while the test is unchanged by this row operation since $a$ is even. Finally $F$ itself alternates in either original block, so we may choose any representative of the same shuffle. Write $D=X_A$, $M=D_{[k],[k]}$ and $D'$ for $D$ with its first $k$ columns replaced by the first $k$ unit vectors. The new determinant is $\det M$ and the other factor is $P(D')$. In $f$ the first $k$ variables become $-Y_{[k]}M^{-1}$. Each later variable is itself plus a term depending only on $Y_{[k]}$. Keeping degree two in every later column forces the unchanged term there. The minus signs disappear by the quadratic degree.

For a label $\theta$ let $c_\theta(H)$ be the matrix coefficient of $H$ in $\mathbf S_\theta\mathbb C^k$ on the unit sign line of weight $(2^k)$. That line has dimension one by Cauchy and the multiplicity-free exterior decomposition. The inner product in $Y$ therefore gives
$$
                   \sum_\theta p_k(\theta)c_\theta(M^{-1}).
$$
One can compute before taking multidegrees with a unitary tensor metric on the full symmetric algebra. On the fixed multidegree its metric is proportional to the slot metric. Twisting the dual coefficient by $\det(M)^d$ gives the normalized coefficient $c_\nu(M)$ on the symmetric line of weight $(g^k)$, since $d$ is odd. In real orthonormal weight bases dualization gives the same diagonal matrix entry. This line has dimension one by duality. Consequently $\mathbf S_\nu$ occurs once in $\operatorname{Sym}^k\operatorname{Sym}^g$ by Cauchy.

As a polynomial on $k$ columns of height $g$, $c_\nu(M)$ belongs to this summand by matrix Cauchy and extension of the first $k$ row letters. Its evaluation on the first $k$ unit columns is one. The reduced density matrix of $P$ on $k$ sites commutes with $U(g)$ by the determinant character of $P$. On this summand it acts by $t_k(\nu)/\dim\mathbf S_\nu\mathbb C^g$ by Schur's lemma. Explicitly, expand $P$ in an orthonormal basis on the last $a-k$ sites, with coefficients $P_j$ on the first $k$. The contraction is the sum of the pairings of $P_j$ with $c_\nu$ times $P_j$ evaluated at the unit columns, conjugating the tested coefficient. This is the evaluation of the density operator applied to $c_\nu$, proving (1).

## 2. A dimension estimate

Write $D$ from now on for the span of the $a$ quadratic monomials in $f$. The reduced density matrix of its normalized exterior product on $k$ sites is $\Pi_{\Lambda^k D}/\binom ak$, where $\Pi$ denotes orthogonal projection. This follows by grouping terms of the alternating tensor by their $k$-element subset. Thus
$$
 \binom ak p_k(\theta)\le\dim\mathbf S_\theta\mathbb C^h.
$$
Since the $t_k$ sum to one over all types, the absolute value of the $k$th group in (1) is at most
$$
 \binom gk\max_{\theta}
       \frac{\dim\mathbf S_\theta\mathbb C^h}{\dim\mathbf S_\nu\mathbb C^g}.    \tag{2}
$$
For $h\le g-1$ the hook-content formula gives
$$
  \frac{\dim\mathbf S_\theta\mathbb C^h}{\dim\mathbf S_\theta\mathbb C^g}
       \le (1-1/(g+k))^{2k}
$$
because $\theta$ has size $2k$ and width at most $k+1$. For $k=g$ the remaining ratio is one by duality, so (2) is less than $1/e$.

For $k<g$ the bound (2) at $h=g$ is at most
$$
 R(g,k)=\binom gk\prod_{t=1}^{g-k}\left(
       \frac{2k+t}{g+1+t-k}\prod_{j=1}^{k-1}\frac{t+j}{g+1+t+j}\right).       \tag{3}
$$
Indeed, in the Weyl ratio the dimensions at $k$ cancel by complement. Each new row $k+t$ gives a factor
$$
                  \prod_{i=1}^k
                \frac{k+t-i+\theta_i}{d+t-1+i-\theta_i}.
$$
The exponents $\theta_i+k-i$ consist of one number $k\pm j$ for each $1\le j\le k$, with the plus chosen precisely at the strict parts summing to $k$. Relative to the all-minus choice, switching $j$ increases the factor by
$$
           \frac{k+t+j}{k+t-j}\frac{g+1+t+j}{g+1+t-j}.
$$
Its logarithm is convex in $j$ on $[0,k]$ and vanishes at zero, so the product of the increases is maximized by choosing the single part $k$. This gives (3).

Put $S_g=\sum_{1\le k<g}R(g,k)$. At $g=7$, direct substitution gives $0.248<S_7<0.249$. Setting $n=g+1-k\ge2$ gives
$$
 \frac{R(g+1,k)}{R(g,k)}=
 \frac{g+1}{n}\frac{2k+n}{2n+1}\frac{n+1}{2n}
 \prod_{j=1}^{k-1}\frac{n+j}{g+2+n+j}\frac{g+2+j}{g+1+n+j}.
$$
Each paired factor is at most $1/2$ since $j\le k-1$. Therefore the ratio is at most $(1+k/n)(1+2k/n)(1+1/n)/2^{k+1}$. For $k\le3$ use $n\ge5$ to obtain a bound less than $3/4$. For $k\ge4$ use $n\ge2$ and the bound decreases from $90/128$ at $k=4$. The newly added term
$$
 R(l,l-1)=\frac{l(2l-1)(l-1)!(l+2)!}{3(2l)!}
$$
decreases for $l\ge8$ and is less than $1/16$ at $8$. Hence $S_g<1/4$ for $g\ge7$ by induction. This proves positivity for $h\le g-1$ in that range.

For $g=5$, $h\le4$, retain only the negative groups. At $k=1$ the bound is $5\cdot10/126$, at $k=3$ it is at most $R(5,3)(7/8)^6$, and the final term is less than $1/e$. Their sum is less than one. For $g=3$, $h\le2$ would give $a\le3$ by counting quadratics, impossible here.

## 3. The two remaining heights permitted by the shear

Take $n$ from [the main proof](Proof.md), §1.2. When $h=g$ we have $\lambda_a=a+1$, and when $h=g+1$ we have $\lambda_a=a$. By [coupled receivers](../coupled-receivers/Pairs.md), Theorem 1, we may therefore assume $a\le n-1$ and $a\le n$, respectively. For $g\ge25$ we have $n<18g/5$ by the prime estimate there.

Let $V=\operatorname{Sym}^2\mathbb C^h$. For $\theta$ in $\Lambda^g V$ define the overlap
$$
 A_\theta=\frac{\binom ag p_g(\theta)}{\dim\mathbf S_\theta\mathbb C^h}
 =\frac{\operatorname{Tr}(\Pi_\theta\Pi_{\Lambda^gD})}{\dim\mathbf S_\theta\mathbb C^h}
 \ \le\ \frac{\binom al}{\min_{\eta}\dim\mathbf S_\eta\mathbb C^h},
 \qquad 1\le l\le g.                                                   \tag{4}
$$
The minimum is over the exterior quadratic labels on $l$ sites. Indeed, the event that every factor belongs to $D$ implies that the first $l$ do. The normalized $\theta$ projector reduced to those sites is a trace-one positive operator commuting with $U(h)$ on $\Lambda^l V$. Its norm is at most the reciprocal of the smallest irreducible dimension, proving (4).

For $h=g$ use $l=1$. The final group in (1) is bounded by $a/\binom{g+1}2$. At $g=7$ this is at most $23/28$, while the remaining negative groups total at most $\sum_{k=1,3,5}R(7,k)<0.135$. For $9\le g\le23$ odd, $n$ is respectively $30,36,42,48,54,60,66,72$, giving $a/\binom{g+1}2<3/4$. The same inequality for $g\ge25$ follows from $n<18g/5$. Now $S_g<1/4$ suffices.

For $h=g+1$ each label on $k$ sites contributes an extra dimension ratio
$$
 U_g(\beta)=\frac{\dim\mathbf S_\theta\mathbb C^{g+1}}{\dim\mathbf S_\theta\mathbb C^g}
   =\prod_{i\in\beta}\frac{g+1+i}{g+1-i}
   \le \frac{g+1+k}{g+1-k},
$$
where $\beta$ lists the strict parts of $\theta$. This follows from hook contents along the diagonal hooks and log convexity as in §2. Since $\mathbf S_\theta$ and its complement $\mathbf S_\nu$ have equal dimension at $g$ when $k=g$, it suffices that
$$
 \sum_{\substack{1\le k<g\\k\ {\rm odd}}}
       R(g,k)\frac{g+1+k}{g+1-k}+\max_{\theta} U_g(\beta) A_\theta<1 .     \tag{5}
$$

### 3.1. Large odd gaps

For $g\ge25$ the first sum is at most $(2g+1)S_g<1/10$. Direct substitution gives $S_{25}<10^{-9}$. In the induction the old terms grow by a factor at most $(3/4)(2g+3)/(2g+1)<4/5$, and $(2g+3)R(g+1,g)<1/50$ decreases from $g=25$ by the factorial expression.

For the final group use (4) with $l=6$. The smallest dimension there belongs to $(7,1^5)$ and equals
$$
        D_6(h)=\frac{462}{12!}\prod_{i=1}^6 (h+i)(h+1-i).
$$
Indeed for strict partitions $(6),(5,1),(4,2),(3,2,1)$ the hook formula gives standard tableau counts $462,3696,5775,462$. The content products use the displayed factors with the indexing restarted at one in every diagonal hook. Since the factors decrease with $i$, the single hook minimizes the product.

Consequently the last group has magnitude at most
$$
             (2g+1)\binom{18g/5}6 /D_6(g+1)<1/3.
$$
The binomial is a polynomial in its upper argument. The bound is below $1/3$ at $25$ and decreases thereafter. The numerator has logarithmic derivative at most $7/(g-2)$, whereas the denominator has logarithmic derivative at least $12/(g+2)$, by pairing its factors.

### 3.2. A sharper overlap bound for $9\le g\le23$

For the largest strict part $j=\beta_1$, let $d_i$ count occurrences of index $i$ among the monomials spanning $D$, counting a square twice. Write $H_j$ for the complete homogeneous polynomial of degree $j$. We claim
$$
       A_\theta\le
       \frac{(j-1)^{j-1} H_j(d_1,\ldots,d_h)}
            {2j^j (h-1)^{j-1}\binom{h+j-1}{j}} .                       \tag{6}
$$

The normalized projector $\Pi_\theta/\dim\mathbf S_\theta\mathbb C^h$ is the average over $U(h)$ of the projector onto its unit highest vector, by Schur's lemma. The highest vector is a wedge of orthonormal monomials. Thus $A_\theta$ is the expected squared norm of the wedge after all factors are projected onto $D$, equivalently the expected Gram determinant of the projected factors.

Write $u,v_2,\ldots,v_h$ for the random orthonormal basis and $u\odot v=(u\otimes v+v\otimes u)/2$. The first $j$ factors are $u^2,\sqrt2\,u\odot v_2,\ldots,\sqrt2\,u\odot v_j$. Dropping the remaining projected factors bounds the determinant above, since their norms are at most one. Separate the first factor by the same Gram determinant inequality, paying $z=\|\Pi_Du^2\|^2$. The other $j-1$ factors are the images of the random frame in $u^\perp$ under $L(v)=\sqrt2\,\Pi_D(u\odot v)$.

Conditional on $u$, their expected Gram determinant is the elementary symmetric polynomial of order $j-1$ in the eigenvalues of $(L|_{u^\perp})^*(L|_{u^\perp})$, divided by $\binom{h-1}{j-1}$. Indeed the averaged projector on the exterior frame is scalar on $\Lambda^{j-1}u^\perp$ with trace one. By Maclaurin's inequality this mean is at most the $(j-1)$st power of the mean eigenvalue. On the full domain $\operatorname{Tr}(L^*L)=T_u=\sum_i d_i|u_i|^2$, by evaluating on the coordinate basis. Removing $u$ subtracts $2z$. Hence the conditional bound is
$$
 z\left(\frac{T_u-2z}{h-1}\right)^{j-1}
 \le \frac{(j-1)^{j-1}T_u^j}{2j^j(h-1)^{j-1}} .
$$
This is the maximum at $z=T_u/(2j)$. Averaging the rank-one projector of $u^{\otimes j}$ on $\operatorname{Sym}^j\mathbb C^h$ gives
$\mathbb E T_u^j=H_j(d)/\binom{h+j-1}{j}$ by taking the trace against the symmetric power of the diagonal matrix of $d_i$. This proves (6).

We have $0\le d_i\le h+1$ and $\sum_i d_i=2a$. The function $\mathbb E T_u^j$ is increasing in each $d_i$, convex and permutation invariant. Thus, for an upper bound, increase the sum to $2n$ and fill coordinates to $h+1$ successively, leaving at most one intermediate coordinate. Indeed on each fixed-sum pair of coordinates convexity and symmetry maximize the value at an endpoint. Here $2n\le h(h+1)$ throughout the table.

The [exact calculation](odd.py) enumerates the strict partitions of $g$, multiplies (6) by $U_g(\beta)$ and takes the largest product. It adds the first sum of (5). The resulting totals satisfy the following strict upper bounds.

| $g$ | 9 | 11 | 13 | 15 | 17 | 19 | 21 | 23 |
|---|---|---|---|---|---|---|---|---|
| Bound | 0.885 | 0.289 | 0.270 | 0.096 | 0.027 | 0.025 | 0.011 | 0.006 |

These estimates establish (5). See the [transcript](odd.txt) for the rational values.

## 4. A direct specialization for complete groups of axes

For odd $g\ge3$ with $g\mid a$, put $a=mg$ with $m$ positive and even. Suppose $h\le g+1$. Choose $P$ nonzero at $m$ copies of each coordinate vector, by multiplying $m/2$ copies of the [two-block invariant](../disjoint-transfer/Surplus.md), §1. On the pure axes each factor has exactly two copies per axis by its row weight. Normalize the value of $P$ on this specialization to one.

Set $X_R=I$, $Y_R=0$ and take $m$ copies of each coordinate vector on $A$. In each shuffle the factor $P$ forces the number of selected columns on each axis to equal the indicator of displacement of its reserve position. This excludes singular reserves since the determinant power with the shear is polynomial separately. Represent the shuffle by the product of transpositions matching selected axes. The reserve matrix remains the identity. Taking degree two in every $Y$ column of $A$, all unselected arguments contribute their original vectors and the selected ones their negatives. Each exchanged axis has $m$ choices with a minus sign. Hence the shuffle sum in this degree is $(1-m)^g f$, which is nonzero.
