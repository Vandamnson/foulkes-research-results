# Exact multiplicities on the last level of distinct monomials

This finite calculation concerns the ordinary characteristic-zero Foulkes comparison. It uses none of the large-degree estimates in [the growing-rank argument](Interval.md). The proof is a research draft pending independent review.

## 1. Fixed lower rows

Let $2\le k\le H$ and fix integers $\lambda_2\ge\cdots\ge\lambda_k\ge1$. Follow them by $H-k$ ones. Write $\mu=(\lambda_2,\ldots,\lambda_k,1^{H-k})$ and
$$
     P(n,f)=[s_{(nf-|\mu|,\mu)}]h_n[h_f],\qquad M_i=\lambda_i-1\quad(2\le i\le k).
$$
Use $n\ge H$, $f\ge1$, always assuming the displayed label is a partition. Choose prices $1=p_2\le\cdots\le p_k$. Order the nonnegative integral vectors $u=(u_2,\ldots,u_k)$ by cost $p\cdot u$. Let $c_i$ be the $i$-th cheapest cost, counting all ties and including $c_1=0$. Write
$$
              \Omega_H=\sum_{i=1}^H c_i,\qquad E=p\cdot M-\Omega_H .
$$
In particular $1\le c_H\le H-1$ by taking multiples of the cheapest unit vector.

**Theorem 3.** A negative $E$ forces $P(n,f)=0$. For $E\ge0$ the coefficient is independent of $n,f$ throughout
$$
                    n-H\ge\lfloor E\rfloor,\qquad f>c_H+E .                    \tag{1}
$$
In particular if $a\ge H$, $b\ge a$ and $E<a-H+1$, then $P(a,b)=P(b,a)$.

At $E=0$ we have an explicit common value. Put
$$
  \begin{aligned}
   \mathcal B&=\{u:p\cdot u<c_H\},&
   \mathcal S&=\{u:p\cdot u=c_H\},\\
   b_0&=\sum_{u\in\mathcal B} u,&
   h&=H-|\mathcal B|,\qquad
   \Delta_p=\prod_{\substack{2\le i<j\le k\\p_i=p_j}}(1-x_j/x_i).
  \end{aligned}
$$
Then for every $n,f\ge H$ with legal label,
$$
                \boxed{\quad P(n,f)=[x^{M-b_0}]\,
                      \Delta_p\, e_h[x^u:u\in\mathcal S].\quad}               \tag{2}
$$
Here $e_h$ is the elementary symmetric polynomial on the indicated list. Equivalently this is a multiplicity in the $h$-th exterior power of the space spanned by the last level of monomials, for the product of general linear groups on blocks of equal prices. That space is invariant under the product group by the multidegrees of its monomials. The vector $b_0$ is constant within each block, so $M-b_0$ is dominant there, with a negative part giving zero.

The previous [filled-simplex endpoint](../exterior-boundary/Simplex.md#3-the-endpoint) took a whole last level at equal prices. The [finite cap criterion](../odd-cap/Cap.md) gives conditions under which a change of degree loses nothing. Formula (2) also measures the multiplicity at partial occupation of a tied level.

## 2. Proof

Put $x_1=1$, $\mathcal T=(1,x_2,\ldots,x_k)$ and $\Delta=\prod_{1\le i<j\le k}(1-x_j/x_i)$. The identity is
$$
 \begin{split}
 P(n,f)=[x^M z^H y^{n-H}]\quad&
 \Delta\prod_{\tau\in\mathcal T}(1+y\tau/z)^{-1}\\
  &{}\cdot\prod_{|u|\le f-1}(1+z x^u)
           \prod_{|u|\le f}(1-y x^u)^{-1}.
 \end{split}                                                                 \tag{3}
$$
Expand first in $y$. Indeed take [the mixed character identity](../mixed-center/Mixed.md) with base one, upper list of length $k$ including the first row, and deficit column $(1^{n-H})$. These lengths sum to at most $n$. Apply the power-sum involution in the deficit alphabet, then specialize it to one variable. It extracts the deficit column as a row, changing the contraction to a reciprocal product. At each cycle a chosen deficit letter can occur at most once in its underlying monomial, increases the degree by one and cancels the exterior cycle sign. Thus a site without this letter is distinct and one with it is a multiset choice. Before the change of variables each site uses the count marker $z$. Substitute $y/z$ for the deficit variable to obtain the two products and the requested counts in (3). The Weyl product in the leading letters extracts their Schur coefficient, with the first weight determined by homogeneity. This is also the $j=1$ formula of [the marked-site expansion](../leading-interval/Insertion.md#11-two-forms-of-the-expansion) with no further positive deviations.

In a term let $j$ be the total degree in $y$ from the reciprocal contractions and let $l$ be the number of nonconstant monomials taken with repetitions in the multiset product. The number of distinct choices must be $H+j$, and there are $n-H-j-l$ copies of the unit in the multiset. Every Weyl factor has nonnegative cost, taking price zero on the first axis. Contractions also have nonnegative cost. Hence
$$
                  p\cdot M\ge\Omega_{H+j}+l\ge\Omega_H+j+l .                 \tag{4}
$$
This proves the first assertion. It also gives $j+l\le\lfloor E\rfloor$. Every individual exterior monomial costs at most $p\cdot M-\Omega_{H-1}=c_H+E$, and every multiset monomial at most $E$. Since the total degree is at most the cost, neither product loses any admissible monomial in (1). The required number of unit copies is then nonnegative and has coefficient one. All other choices are independent of $n,f$. This proves (1), and $E<a-H+1$ implies $a>c_H+E$.

For $E=0$ we have $j=l=0$. Only zero-cost Weyl terms contribute. The exterior set contains every member of $\mathcal B$ and exactly $h$ members of $\mathcal S$. All fit by the bound $c_H\le H-1$. This proves (2). $\square$

## 3. The first possible difference

There is also an exact answer at the excluded endpoint of Theorem 3. Write $r=a-H+1$ and use $b>a\ge H$. Let $X_1=(x_i:p_i=1)$, where the subscript on $X_1$ specifies the price.

**Theorem 4.** If $E=r$ then
$$
\begin{aligned}
 P(b,a)-P(a,b)&=[x^{M-b_0}]\,
              \Delta_p\,e_h[x^u:u\in\mathcal S]\, h_r[X_1]
                 -\mathbf1_{\mathcal A},\\
 \mathcal A&=\{c_H=H-1,\ M_i=0\text{ for all }3\le i\le k\}.
\end{aligned}                                                               \tag{5}
$$
The right side is nonnegative. In case $\mathcal A$ it is zero. Thus just at the first possible difference the gap is independent of $b>a$. The complete symmetric function $h_r$ accounts for repetitions with unordered choices.

**Proof.** In (3) ignore the constant copies in the multiset. The outer count permits $j+l\le r-1$ on the source and $j+l\le b-H$ on the target. By (4) only $j+l=r$ can be gained. There are at most $k\le H$ monomials of price at most one, so $c_{H+1}>1$. Thus $j=0$ in these terms. Every nonconstant multiset monomial must have price one. The exterior set must be cheapest, and all Weyl costs zero. These terms fit the target cap. They give the coefficient in (5).

The multiset cap loses no term since $r\le a-1$. The source exterior cap allows every exterior monomial by $c_H+E\le a<b$. The target can lose a term only at $c_H=H-1$ with a degree-$a$ exterior monomial. Then all its letters have price one, the other $H-1$ choices are cheapest, the Weyl cost is zero and $j=l=0$. If $H>2$ we must have $p_i\ge H-1$ for $i\ge3$, since an extra monomial below $H-1$ would give $H$ such monomials. If $H=2$ there is just the one axis. Hence the lost set is uniquely $\{l e_2:0\le l\le H-2\}\cup\{a e_2\}$, using $e_2$ here for the unit vector on axis two. Zero-cost Weyl factors among the remaining axes cannot give a nonzero nonnegative weight there. Their constant coefficient is one. This yields precisely the indicated subtraction, since the price equation then fixes $M_2$.

The first term in (5) is a multiplicity for the product of the equal-price groups by the same argument as for (2). In case $\mathcal A$ only the minimum set along the second axis can contribute to it. Indeed the other axes have zero total required degree and the Weyl correction preserves their total. Together with $r$ copies of $x_2$ this gives one, proving the cancellation. $\square$

For example $(a,b,\lambda)=(3,4,(7,3,2))$ at prices $(1,1)$ has $E=r=1$ and gap one. This shows why the strict inequality for equality in Theorem 3 matters.

### 3.1. A finite interval in the second row

Keep $H,k$ and $\lambda_3,\ldots,\lambda_k$ fixed, and vary $B=\lambda_2$ over legal labels at degrees $a,b$. Take $q=\lambda_3$ if $k\ge3$ and $q=1$ otherwise. Set
$$
 \begin{aligned}
   B_{\rm start}=1+
    \max_{1=p_2\le p_3\le\cdots\le p_k\le H-1}
                 \left(\Omega_H(p)-\sum_{i=3}^k p_i(\lambda_i-1)\right).
 \end{aligned}
$$
This maximum is computable by a finite linear program. Use the minimum of the linear costs of all $H$-element subsets of the box $\{0,\ldots,H-1\}^{k-1}$ for $\Omega_H$. There is no loss from the box by the $H$ points on the second axis. Prices above $H-1$ can be truncated there without changing $\Omega_H$, since $c_H\le H-1$. The subtracted term can only decrease.

**Corollary 5.** For $b>a\ge H$ both coefficients vanish if $B<B_{\rm start}$. They agree throughout
$$
           B_{\rm start}\le B<B_{\rm start}+a-H+1 ,
$$
and the difference at the right endpoint is (5) evaluated at any maximizing prices. These claims are valid for every legal $B$, including when the interval meets the ordering constraint $B\ge q$.

This follows by using a maximizer in Theorems 3 and 4 since $E=B-B_{\rm start}$. In particular if $B_{\rm start}\ge q$ the first $a-H+1$ integers from $\lceil B_{\rm start}\rceil$ onward give equality whenever legal.

For clarity the fractional feasibility test (2) in [the prefix argument](Frontier.md#1-statement) begins at this same threshold on the ordered domain $B\ge q$. Indeed the convex hull of sums of $H$ distinct points of the box is the image of the polytope of weights between zero and one summing to $H$. Its vertices before taking the image are integral, since any fractional coordinates would include two that could be varied in opposite directions. Add the nonnegative orthant to the hull. If $M$ is outside it, strict separation gives a nonnegative price vector with $p\cdot M<\Omega_H(p)$. Perturb to positive prices within the strict gap, sort by rearrangement against the ordered $M$, normalize at axis two and truncate as above. Thus $B<B_{\rm start}$. Conversely that strict inequality precludes feasibility by summing costs. The threshold describes fractional feasibility only. It can precede the first nonzero coefficient.

## 4. Equal multiplicities growing without bound

For $m\ge 8$ put
$$
       H=\binom{m+1}{2}+3,\quad F=\binom{m+1}{3},\qquad
       \mu=(F+2m,F+m+2,1^{H-3}).
$$
For all $b\ge a\ge H$ use $\lambda=(ab-|\mu|,\mu)$. This is a partition since $H^2\ge|\mu|+\mu_1$, as follows by substitution. Then
$$
          \boxed{\qquad
            [s_\lambda]h_a[h_b]=[s_\lambda]h_b[h_a]
                      =\#\{(i,j)\in\mathbb Z_{\ge0}^2:2i+3j=m-2\}.
                      \qquad}                                               \tag{6}
$$
In particular the common multiplicity is $m/6+O(1)$. At $m=8$ it is two for $\mu=(100,94,1^{36})$.

Use $k=3$ with both prices one. The levels of degree below $m$ use $H-3$ monomials, with vector sum $(F,F)$. The shifted residual budget is $(2m-1,m+1)$, of total $3m$, so $E=0$. On the last level we select three different second exponents from $0,\ldots,m$. The factor $1-x_3/x_2$ subtracts the count at sum $m$ from that at sum $m+1$. At either sum the largest of three distinct nonnegative integers is automatically at most $m$. The generating series without the upper bound is $z^3/((1-z)(1-z^2)(1-z^3))$, by using the successive differences. Multiplying by $1-z$ and extracting degree $m+1$ gives (6).

### 4.1. A quadratic gap at the next threshold

Keep $m,H,F$ and increase $\mu_1$ by $r\ge1$. Set $a=H+r-1$ and use any $b>a$. Legality follows from the same quadratic bound since $a(a+1)\ge H^2+2r$ for $H\ge 2$. The base contribution now has excess $E=r$ and $c_H=m<H-1$. Formula (5) gives
$$
 \boxed{\quad
       P(b,a)-P(a,b)=[z^{m-2}]
            \frac{1+z+\cdots+z^r}{(1-z^2)(1-z^3)} .
       \quad}                                                               \tag{7}
$$
Indeed the $r$ added unit monomials can have any second exponent from zero to $r$, each with multiplicity one. The same alternating difference counts the three distinct exponents at the reduced sum. A negative sum contributes zero. For $r=m-2$ the coefficient counts $2i+3j\le m-2$ with $i,j\ge0$, which is $m^2/12+O(m)$ by summation. In particular this formula holds at the adjacent pair $b=a+1$.

## 5. A family with growing rank near (22)

Let $t\ge2$, $k=t+2$, $l=t+3$, and take an integer $Y$ divisible by $l$ with $Y\ge l$. Use cost $u_2+(Y/l)(u_3+\cdots+u_k)$ and take **all** vectors of cost strictly below $Y$. Write $H$ for their number and $(B_0,q_0,\ldots,q_0)$ for their vector sum. Set $a=2H$, $b=a+1$, and take
$$
        \mu=(B_0+1,(q_0+1)^t,1^{H-k}).
$$
The counts are ordered since the cost of axis two is no larger than the others, by pairing a vector with its transposition. The first part is legal since each vector has total degree at most $Y-1$ and $H\ge Y$. We have $E=0$. The entire final occupied level is required, and its monomial product uses the residual budget exactly. The constant term of the remaining Weyl product is one. Hence $S=T=1$.

For the unshifted optimization in [the main article](Interval.md#7-examples-and-the-remaining-boundary), $R_{1,k}=H$ and
$$
                  H\le\mathcal C_k\le H+1/Y+t/l .
$$
The lower bound uses the $H$ distinct vectors, and the upper bound uses prices divided by $Y$. This realizes the relative equality in (22) with positive coefficients. For instance $Y=l\,2^{2^t}$ gives $k=a^{o(1)}$ and $H/a=1/2$. This example illustrates why an asymptotic proof based on a fixed relative slack alone leaves a boundary, even though (2) settles these particular examples.
