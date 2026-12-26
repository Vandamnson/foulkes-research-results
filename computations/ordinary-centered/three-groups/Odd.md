# Removing the odd-width cutoff

Companion to [the main draft](Proof.md). We assume $b=a+1$ odd, $\lambda_{a-1}\ge a$, $\ell(\lambda)\le a$. Keep the notation $t,\delta,S,T$ of that draft. We prove $S\le T$ for all such widths. The calculations identified as finite steps below are part of the proof.

## 1. Endpoints and the dimension-five check

Assume $\delta=0,1$ by the [four-slot comparison](../four-slot-transfer/Four.md#1-statements). For $b=3,5,7,9$ enumerate all partitions $\gamma$ of $2a-\delta$ of length at most $a-1$. The first $a-1$ rows of $\lambda$ are $a+\gamma_i$, using zeros for missing parts. The [small calculation](finite.py) uses the [ordinary Schur recursion](../linear-output/REVIEW.md#3-ordinary-character-checks) and the separate mixed calculation of Section 4. Both coefficients agree on all labels. The [results](finite.txt) are

| $b$ | Labels | Positive source | Ties | Failures |
| ---: | ---: | ---: | ---: | ---: |
| 3 | 2 | 1 | 2 | 0 |
| 5 | 18 | 12 | 9 | 0 |
| 7 | 84 | 58 | 5 | 0 |
| 9 | 295 | 197 | 16 | 0 |

From now on $a\ge10$. For $t=0$ use [one deficit](../one-deficit/Comparison.md#1-moving-boxes-out-of-the-last-row). For $t\ge4$ apply the four-row criterion, with this small-size extension for $a=10,12,\ldots,22$. As before, $N=t+1\ge a/2$ is already covered. For $5\le N<a/2$ take the exponent list of [Three.md](Three.md#2-the-first-exponent-list). The [list check](torus.py) verifies (1) of that file except for $4M\le a$ at $(a,N)=(14,5)$. The even argument needs only $a\ge10$ and the properties of the list.

In the exceptional case use $d=(2,2,3,3,4)$. The [monomial calculation](torus.txt) checks all 960 second lists up to permutations preserving $d$. It gives nonvanishing exactly at the 929 lists with no degree exceeding 14. In the first variation, for center $j$ the weight tested there is at least $14-d_j+1$. A different center $k$ gives entry at most $d_j+2d_k-1$, which is strictly less because $d_j+d_k\le7$. There is no product term at even $a$. All other steps in [Sections 2 and 3](Proof.md#2-a-projection-in-dimension-five-and-higher) use only $M\ge3$, $\min d_i\ge M-2$, $N\ge5$ and the independent kernel description.

For the monomial calculation use binary raising and lowering $E,F$. The scalar projector on weight zero is
$$
             \sum_{j\ge0}\frac{(-1)^j}{j+1}F^{(j)}E^{(j)}
$$
in divided powers. On the weight-zero line of highest weight $2s$, the eigenvalue is $\sum_j(-1)^j\binom sj\binom{s+j}j/(j+1)$. It is one at $s=0$ and otherwise zero by the alternating difference of a polynomial of degree $s-1$. Thus a nonzero diagonal entry in the orthogonal monomial basis detects projection. For the word $(d_i,h_i)$ the diagonal of $F^{(j)}E^{(j)}$ is
$$
               [z^j]\prod_i\sum_{l=0}^{h_i}
                           \binom{h_i}l\binom{d_i+l}l z^l.
$$
The [direct routine](../one-deficit/projection.py) clears all denominators with a common multiple.

## 2. A bounded set of labels

It remains to consider $1\le t\le3$, $b\ge11$. Among the first $a-1$ rows write $p$ for the number equal to $b$ and $R=b-2-t-p$ for the number above $b$. At width $b$ the positive excesses form a partition $\alpha$ of $J=b+t-\delta$ with length $R$, and the deficit shape is $(b-\delta,1^t)$.

If $S>0$, then
$$
                           p\le t+2-\delta .                            \tag{1}
$$
Indeed in the [alternating model at width $b$](../binary-stability/Comparison.md#6-returning-to-the-original-rectangle), at most one of the $a$ sites is empty. There are at least $2a-2-J$ sites of degree one in each alphabet. At most $t$ of these can use a deficit letter other than the first. All others need distinct excess letters by alternation. Consequently $R\ge2a-2-J-t$, which gives (1).

Use reference $c=b+1$ and omit the last row. The positive deficits and excesses are now
$$
              \sigma=(2^t,1^p),\qquad
              \theta=(\alpha_i-1)_{+},\qquad |\theta|=2+2t+p-\delta,
$$
where only positive parts are used. Conversely these lists specify one label at each odd $b$ with $b\ge 2+t+p+\ell(\theta)$. To recover $\alpha$ add one to $\theta$ padded to length $R$.

## 3. One target evaluation per positive limiting label

Keep $(\sigma,\theta,\delta)$ fixed and increase $b$ by two. In [the mixed model at $c$](../binary-stability/Comparison.md#3-character-extraction-at-finite-width) the site character is symmetric. The two positive labels are $(c-\delta,\sigma)$ and $(c,c-\delta,\sigma)$, the negative label is $\theta$ and the site differences are one and two. For the next width we add two sites. The source positive label increments by $(2)$, the target positive label by $(2,2)$. The [harmonic product inequality](../harmonic-products/Algebra.md#2-a-product-inequality) gives monotonicity of both multiplicities. The multipliers are the square of the first letter as a product on two degree-one sites and the squared binary determinant on two degree-two sites. The latter is symmetric on its two sites. The label length bounds hold since $R\ge\ell(\theta)$.

Thus $S$ is bounded above by its [stable value](../binary-stability/Comparison.md#1-the-comparison-and-the-correction) $A$ and $T$ is bounded below by its value at
$$
           b_0=\text{the smallest odd integer at least }
                       \max(11,2+t+p+\ell(\theta)).
$$
The [stable calculation](stable.py) enumerates the labels allowed by (1). It computes $A$ as the multiplicity of $(\sigma,\theta)$ in the symmetric algebra on
$$
       \bigoplus_{(s,l)}\operatorname{Sym}^s Z\otimes\operatorname{Sym}^l X ,
       \qquad
       (s,l)=(2,1)\quad\text{or}\quad 0\le s\le2,\ l\ge2 .
$$
This is the [earlier stable formula](../binary-stability/Comparison.md#2-two-spaces-independent-of-the-width) in core dimension one. The three removed bidegrees are $(1,0),(0,1),(1,1)$, and $s>2$ is impossible by containment in $\sigma$.

For every positive $A$ the [witness table](stable.txt) gives $T(b_0)>A$.

| $t$ | All labels | Positive $A$ | $T(b_0)\le A$ among positive labels |
| ---: | ---: | ---: | ---: |
|1|53|27|0|
|2|175|91|0|
|3|493|257|0|

There are $244,91,37,3$ positive labels starting respectively at $b_0=11,13,15,17$. This proves the claim for every later odd width, with strictness whenever $S>0$ in this range. $\square$

## 4. Reproducing the character calculation

Here are the precise recursions used in Sections 1 and 3. All arithmetic is integral with exact divisions.

For a partition $\xi$ let $C_{j,l}(\xi,\mu)$ be the coefficient of $s_\xi$ in $p_j[h_l]s_\mu$. Use the [alternant recursion](../linear-output/REVIEW.md#3-ordinary-character-checks) from [characters.py](../linear-output/characters.py). With $n=\ell(\xi)$, subtract nonnegative multiples of $j$ of total $jl$ from the strictly decreasing exponents $\xi_i+n-i$, never going below zero or reaching the next lower original exponent of the same residue. Sort with sign and subtract the staircase to obtain $\mu$. These bounds implement the matching determinant in each residue class. At $j=1$ use horizontal strips by Pieri. For $l=0$ this is the identity.

For stable multiplicities put $v=|\theta|$. At $v=0$ only the empty pair gives one. Otherwise
$$
      v A(\sigma,\theta)=
        \sum_{\substack{j\ge1,\,(s,l)\ \mathrm{allowed}\\ jl\le v}}
        l\sum_{\mu,\nu} C_{j,s}(\sigma,\mu) C_{j,l}(\theta,\nu)
                                      A(\mu,\nu) .
$$
This follows by logarithmic differentiation of the symmetric algebra character with respect to the second degree. A positive first row above two cannot occur among the sublabels in this recursion. Each mode uses at least one second letter, so a first partition of length above $v$ gives zero.

For the finite calculation at width $b$ let $G_{n,q}(x,y)$ count Schur labels $x,y$ respectively in the excess and deficit alphabets in the exterior power of $n$ sites with deficit degree minus excess degree $q=0$ or $1$. Before quotienting, one site has character $\sum_{l\ge0} h_l h_{l+q}$ in the two alphabets. Use the empty initial value and
$$
   nG_{n,q}(x,y)
       =\sum_{j=1}^n(-1)^{j-1}\sum_{l,\mu,\nu}
               C_{j,l}(x,\mu) C_{j,l+q}(y,\nu) G_{n-j,q}(\mu,\nu).
$$
This is Newton's identity. Lengths are at most $n$ by Pieri. At most $f=1$ sites can have zero excess degree when $q=0$, and at most $f=\ell(y)$ when $q=1$, by alternation in the available letters. Thus $|x|\ge n-f$ is necessary. After a cycle of length $j$ this also requires $|x|-jl\ge n-j-f$, since the remaining second label has no greater length. The code infers $q$ from the two sizes.

To impose the quotient multiply by the dual Cauchy factor $\prod_{i,j}(1-X_iY_j)$ from the [regular sequence calculation](../one-deficit/Comparison.md#2-the-two-multiplicities-on-matrices). Consequently the final coefficient is
$$
            \sum_{\eta,\mu,\nu}(-1)^{|\eta|}
                     c^x_{\mu,\eta'} c^y_{\nu,\eta}G_{n,q}(\mu,\nu).
$$
Use $|\eta|\le |x|-n+f$ by the same bound. Compute the two skew characters by the Jacobi–Trudi determinant for $\eta$ acting by successive horizontal-strip removals. For the first coefficient transpose $x$ before removal and transpose back afterwards. At width $b_0$, the target uses $n=b_0,q=1,x=\alpha$ and $y=(b_0,b_0-\delta,1^t)$.

Two further checks are supplied. [The source check](limits.py) computes the 721 source multiplicities at actual odd widths at least $|\sigma|+|\theta|+1$, the sufficient stable range, using $q=0$. [The target check](recheck.py) recomputes every witness at width $a=b_0-1$ as reference. Here the target has symmetric site power, $q=0$, excess list $(\theta_i+2)_{i\le R}$ after padding, followed by $p$ ones, and deficit list $(a,a-\delta)$. Thus the cycle signs are positive and there is no exterior restriction on the number of empty sites. Both checks agree, as recorded in [the source log](limits.txt) and [the target log](recheck.txt).
