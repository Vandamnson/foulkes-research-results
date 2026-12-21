# A near-linear degree bound for ordinary Foulkes multiplicities

Research draft of 21 December 2026. The argument and its dependencies await independent mathematical review. No formal verification or priority claim is made.

We propose a degree bound of order $a(\log a)^2$ with no restriction on the number of rows. The new step distinguishes the order of $n$ points using two-row minors to determine groups of equal second coordinates and taller minors to determine the order within each group. The size of a group determines how many tall minors are needed. Counting the available columns and keeping the dimensions of the two leading rows in the comparison gives the degree bound.

## 1. The degree bound

For integers $1\le a<b$ and $\lambda\vdash ab$, let
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
 p=\sum_{i\ge3}\lambda_i,\qquad H=\log a .
$$
Work over the complex numbers. Use natural logarithms and zero parts as needed. Call $S>T$ a failure. In a failure $\ell(\lambda)\le a$ by horizontal Pieri applied to the ordered tensor power.

**Theorem 1.** There are absolute constants $C$ and $a_0$ such that
$$
       \boxed{\quad a\ge a_0,\qquad b\ge C a(\log a)^2
                       \quad\Longrightarrow\quad S\le T
                          \quad\text{for every }\lambda\vdash ab .\quad}       \tag{1}
$$
In particular any fixed exponent $1+\epsilon$ with $\epsilon>0$ suffices for large $a$. This is an ordinary multiplicity comparison. It gives no rank assertion for the canonical map. It leaves the unrestricted conjecture open and gives no numerical onset.

**Inputs.** Here are all the earlier estimates used in the main deduction. We state them in the range of this paper.

* [Peng, Lemma 2.1](https://hexagonmath.org/pdf/2612.01518v1#page=3) gives $b<a+p$ in a failure. The marked degree in that lemma is the area below the first two rows.
* [Redistribution, Theorem (1)](../redistribution/Comparison.md#1-the-proposed-bound) gives $\lambda_2+p>a^2/(10^{14}H^2)$ in a failure, for $a\ge2$.
* For $b\ge2a$, [Absolute bounds, Corollary 2](../absolute-rows/Absolute.md#1-a-product-and-a-family-of-bounds) at index three gives $p=O(a^{3/2})$. The same draft gives the additional [area estimate on the first columns (20)](../absolute-rows/Absolute.md#8-rectangles-and-the-area-of-the-first-columns)
$$
                 \sum_i\min(\lambda_i,\lceil aH\rceil)=O(aH^2).                \tag{2}
$$
The latter is used only for $2a\le b<a^2$. The first estimate and Peng's lemma already force this upper limit for large $a$ in this range.
* [Equal coordinates, Theorem 1](../thin-classes/Thin.md#1-the-comparison) gives $p=O_\delta(a)$ if $b\ge2a$ and $\lambda_2\ge\delta a^2$ for fixed $\delta>0$. Section 6 gives an alternative using only the binary calculation from that draft in place of its main theorem.

The last three inputs are proof drafts from this project. The earlier [degree note](../cycle-sums/Degrees.md#1-a-bound-with-no-condition-on-the-partition) used the first and part of the third input to get a bound of order $a^{3/2}$. The redistribution estimate changes the possible second row substantially. The present argument does not depend on the [product estimate at sublinear height](../strip-products/Strips.md#1-statements).

**Reduction.** Suppose (1) fails for all choices of constants. Choose failures with $a\to\infty$ and $b/(aH^2)\to\infty$. Then $p/(aH^2)\to\infty$. The upper bound on $p$ and redistribution give
$$
            \lambda_2\ge c a^2/H^2,\qquad c=1/(2\cdot10^{14}).                \tag{3}
$$
Also $\lambda_2=o(a^2)$ by the fourth input. There are $O(H)$ rows of length at least $\lceil aH\rceil$ by (2), and the shorter rows have total size $O(aH^2)$. Thus, on a subsequence, at least one of
$$
         \frac{\lambda_3}{aH^2}\longrightarrow\infty,\qquad
         \frac{\lambda_4}{aH}\longrightarrow\infty                            \tag{4}
$$
must hold. Indeed the area from the third row is at most $\lambda_3+O(H)\lambda_4+O(aH^2)$.

Shorten only the first row, retaining $n=4a$ sites of degree $a$. The new first part $na-\lambda_2-p$ is asymptotic to $4a^2$. Any target highest vector at this new label can be multiplied by the $(b-n)$th power of the first pure generator to give a vector at the original label. This is injective in the symmetric algebra. Section 5 proves that the retained multiplicity alone exceeds $S$ under either alternative in (4).

## 2. Interpolating the order of the slots

For a partition $\xi$ put $D_j(\xi)=\dim\mathbf S_\xi\mathbb C^j$. Write $X$ for an $n$ by $n$ matrix, and call its columns slots. A minor of height $h$ uses the first $h$ rows and any $h$ distinct slots. For a permutation $\pi$ let $X_\pi$ have columns in the order given by $\pi$.

We recall [Orders of minors, Lemma 2](../orbit-orders/Orders.md#2-interpolating-the-order-of-the-slots). Suppose $\gamma\vdash na$ and $\gamma=\xi+\nu$ row by row, with both summands partitions. We use products $P$ of minors whose heights are the column heights of $\nu$. Require degree $w$ in every slot, with $w\le a$. If the vectors
$$
                        \big(P(X_\pi)\big)_{\pi\in S_n}                       \tag{5}
$$
span dimension $n!$ over $\mathbb C(X)$, then
$$
              [s_\gamma]h_n[h_a]\ \ge\
                     \frac{D_n(\xi)}{n!\,(e(a+1))^n}.                         \tag{6}
$$

Indeed choose $n!$ products giving an invertible matrix. Take highest polynomials of row weight $\xi$ and slot degrees $a-w$. Matrix Cauchy identifies their space with the indicated balanced weight space in $\mathbf S_\xi\mathbb C^n$. Its dimension is maximal among weights by the two-position raising and lowering strings, and there are at most $\binom{na+n}{n}\le(e(a+1))^n$ possible weights. Multiply a polynomial by each chosen product and average the slots. These averages are highest of weight $\gamma$ and give a joint injection, since vanishing makes the matrix in (5) annihilate the column of all permuted values of the polynomial. This proves (6). It suffices to show full rank at one specialization over an extension field, since any nonzero minor there comes from a nonzero polynomial.

Here is the new interpolation result. Its budget counts the number of minor factors, with repetitions. It requires no columns of height one.

**Proposition 2.** Fix $q=1$ or $2$, $\kappa>0$ and $C_0>0$. Put $y=\log n$ and let $k$ be the largest power of two at most $\kappa n/y^2$. For all sufficiently large $n$ there are integers $e_\ast,w$ satisfying
$$
              e_\ast=O_\kappa(n y^{2/q}),\qquad e_\ast\text{ even},\qquad w=200k .                   \tag{7}
$$
Prescribe any list of $e_\ast$ heights in $[q+2,C_0 y]$ with even sum $B$. Products using these heights and exactly $(nw-B)/2$ two-row minors, of degree $w$ at every slot, have full rank in (5).

The two stages in the proof use a rectangular collection of rows in (5). The choice of a square submatrix is made only after proving full rank. This permits the products in the second stage to depend on a choice of groups made in the first stage.

## 3. Determining the color of each slot

Write $k=2^J$. We use three sets of colors, indexed by $f=1,2,3$. In set $f$, for each $j=0,\ldots,J$ make $k/2^j$ classes of size $3j+f$. Together these use
$$
                  n_0=\sum_{f=1}^3\sum_{j=0}^J(3j+f)k/2^j=O(k)
$$
slots. Write $n-n_0=3kL+r_0$, $0\le r_0<3k$. In each set $f$ add $k$ main classes of size $L+2(f-2)$, then increase any $r_0$ of the $3k$ main sizes by one each. All size ranges for different sets are disjoint for large $n$, since $L\asymp_\kappa y^2$ and $J=O(y)$. There are fewer than $9k$ classes in total. Each set contains $(1/3+o(1))n$ slots. Call each individual class a color.

The first row of the specialized matrix is all ones. Each column of color $c'$ in set $f$ has second coordinate
$$
                           f+t^{u(c')},
$$
with distinct positive integers $u(c')$. Within set $f$, in increasing order of exponent put the main classes first, then those of sizes $f,3+f,\ldots,3J+f$ in that order. Within each size fix any order. A two-row minor vanishes for equal colors. Otherwise its order at $t=0$ is the smaller exponent for colors in the same set and zero between sets.

Consider a reference partition of the slot positions into classes of the indicated sizes, without color names. Put one member of each class in layer one, another in layer two if available, and so on, using successive layers until that class is exhausted. Make a graph on the slots with the following edges.

* Each layer is a clique.
* Join adjacent layers by all pairs belonging to different reference classes.

Take a two-row minor per edge. Under any column permutation giving a nonzero product, every layer sees each color at most once. For each $l$ the number of slots in the first $l$ layers is $\sum_{c'}\min(l,|c'|)$. This is the sum of the separate upper bounds on the occurrences of each color in those layers. Hence every color occurs in exactly the first $|c'|$ layers. By the edges between adjacent layers it must follow one reference class throughout. Thus the graph detects the partition into classes, allowing arbitrary exchanges of colors of the same size and arbitrary order within each class. Conversely all those choices survive. This graph has maximum degree less than $27k$.

We next separate the choices of color names. From each class use its first-layer member. In set $f$ send each main size group to the group of size $f$, and each size $3j+f$ with $j<J$ to the group of size $3(j+1)+f$. The final group of size $3J+f$ has only one class and needs no next group.

Specify a desired bijection from classes to colors of the same size. In a group of $m$ classes order the classes according to increasing desired exponent. From class $i$ in this order add $m-i$ edges to the next group, allowing repetition. Distribute the endpoints cyclically over that group, continuing the cycle across all classes of the given size. The number of extra edges is independent of the desired bijection. The two initial groups in each set together send at most $k^2$ edges to $k$ classes. All subsequent transitions from $m$ classes to $m/2$ classes send $m(m-1)/2$ edges. Thus a representative has at most $k$ outgoing and at most $k+1$ incoming extra edges. In particular the total maximum degree so far is at most $30k$.

The extra order at zero in each group is
$$
                       \sum_{i=1}^m(m-i)u(c'_i),
$$
where $c'_i$ is the actual color at class $i$. This uses the separation of exponents between successive groups. By a strict rearrangement the unique minimum occurs at the requested assignment. One can add further edges between different sets, even depending on the desired bijection. On the surviving assignments those edges always have order zero since each size identifies the set. The original clique and adjacent-layer factors are common to all products for this reference partition. Divide them out on the surviving columns. The matrix indexed by desired and actual color assignments is invertible over $\mathbb C(t)$. In its determinant the diagonal term has unique least order, since in every row the diagonal entry alone has least order.

Vary the reference partition as well. It follows that the two-row products span all functions of the color assignment to the slots, including its individual indicators. The functions are constant on the permutations inside a color. The coefficients in these linear combinations are used only in the rank calculation.

## 4. Separating the slots of one color

There are $k$ singleton colors. Partition their reference slots into $q$ equal sets $A_1,\ldots,A_q$. In row $2+j$ put zero in all columns belonging to $A_j$. On the singleton columns take the remaining entries below row two to be independent indeterminates. On all other columns $i$, use
$$
                       X_{2+j,i}=s^{f_j(i)}\qquad(1\le j\le q)
$$
for a second indeterminate $s$. The integers $f_j(i)$ will be specified below. All unused entries can be chosen freely.

Fix a color assignment. Each singleton column is now at a known position. For $h\ge q+2$, a minor on one nonsingleton position and $h-1$ singleton positions from $A_j$ evaluates up to sign as
$$
                         c_I\,s^{f_j(i)},                                   \tag{8}
$$
where $i$ is the column occupying the nonsingleton position. Indeed expansion on row $2+j$ leaves a nonzero determinant $c_I$ independent of the order within the nonsingleton classes. Its first two rows are independent on the chosen singleton columns, which have distinct second coordinates. Its remaining entries are free indeterminates. The sets $A_j$ are disjoint, so there is only one prescribed zero row on this selection.

Choose $M=\lceil (L+3)^{1/q}\rceil$ since the largest main class can have $L+3$ slots. In each nonsingleton color give its columns distinct vectors $v(i)$ in $\{0,\ldots,M-1\}^q$. Use
$$
                      f_j(i)=M-v_j(i).
$$
Specify a desired assignment $i_0$ of those columns to the available positions. At a position intended for column $i_0$ use $2v_j(i_0)$ minors of kind $j$ as in (8). Thus the total
$$
                     e_\ast=2\sum_{i,j}v_j(i)\le 2q n M
$$
over nonsingleton columns is fixed. Assign the prescribed heights to these occurrences in any order. For each $j$ supply the $h-1$ singleton positions from a cyclic list of $A_j$, continuing between minors. This gives distinct positions in each minor since $h\le C_0 y<k/q$ eventually. Each singleton position is used at most $1+q C_0 y e_\ast/k=O_{\kappa,C_0}(y^{3+2/q})=o(k)$ times, and each other position at most $2qM=o(k)$ times.

**Filling with two-row minors.** For every choice of taller product and every two-row ordering test on this reference partition, the current slot degrees are at most $31k$. Give each slot enough unpaired ends to bring it to $w=200k$. The total number of ends is even by the assumption on $B$. In each color set there are between $169k$ and $200k$ ends per slot, and each set has $(1/3+o(1))n$ slots. Consequently the three totals $b_1,b_2,b_3$ satisfy the triangle inequalities. Use $(b_1+b_2-b_3)/2$ edges between the first two sets and the corresponding numbers on the other two pairs. The ends at individual slots can be matched arbitrarily subject to these totals. Repeated edges are allowed. This produces the required total number of two-row minors independently of both tests.

For any such fixed product of taller minors take all the two-row products of Section 3, with their respective fillings. All the added edges have order zero on the surviving assignments. Hence Section 3 still gives an invertible matrix for the filled two-row factors alone. Since those factors are constant under permuting slots of identical color, we may take the linear combination yielding the indicator of the fixed assignment, multiplied by this same taller product. Therefore no estimate of the taller minors is needed at any other assignment. On the selected columns divide out the nonzero scalar in (8) for each row of the matrix. The order in $s$ is then the sum over the nonsingleton positions of
$$
                         2\sum_j v_j(i_0)(M-v_j(i)).
$$
The excess over the desired assignment is exactly $\sum\|v(i_0)-v(i)\|^2$, because both lists have the same vectors with multiplicities. It vanishes only on the diagonal by distinctness within each class. The determinant again has a unique lowest term. These matrices give all the functions within each color assignment. This proves Proposition 2.

## 5. Comparing the two dimensions

We give the estimates with $n\asymp a$, $n\ge 3a$. In the main argument $n=4a$. Take
$$
    r=\max\{i:\lambda_i\ge\lceil aH\rceil\},\qquad
    \rho=(\lambda_{r+1},\lambda_{r+2},\ldots).
$$
Under (2) and (4) we have $r=O(H)$ and $r\ge q+2$ eventually, choosing $q=1$ for the first alternative and $q=2$ for the second. The number of parts after the first two exceeding $a$ is $O(\sqrt a)$ by $p=O(a^{3/2})$.

Consider a retained partition $\gamma$ of $na$ with $\gamma_i=\lambda_i$ for $i\ge3$,
$$
 \gamma_2\ge c_2 a^2/H^2,\qquad c_2>0 .
$$
The shortened partition in Section 1 has these properties. Define
$$
             U=\frac{\gamma_2}{a^2}\prod_{i=3}^r\frac{\lambda_i}{a},
        \qquad Y=\lambda_2/\gamma_2\ge1 .                                   \tag{9}
$$
In the main argument $Y=1$. By (4),
$$
                 \frac{\log U}{r}\longrightarrow\infty .                    \tag{10}
$$
Indeed $U\ge c_2(\lambda_{q+2}/(aH^{2/q}))^q H^{r-2-q}$. The first factor after $c_2$ diverges, sufficient for bounded $r$. The last power gives (10) for unbounded $r$ tending to infinity.

**Source.** We use the [multiset argument](../absolute-rows/Absolute.md#10-an-upper-bound-by-multisets) with its dependence on $r$ made explicit. Put $P=\prod_{i=2}^r(1+\lambda_i/a)$. Then
$$
                        S\le D_a(\rho)\exp\{a\log(YU)+O(ar)\}.                \tag{11}
$$
In the ordered tensor power of $a$ degree-$b$ factors, restrict to weights $\lambda_2,\ldots,\lambda_r$ and lower highest type $\rho$. Group by the exponent vectors in letters two through $r$ at the sites. A symmetric vector on one orbit is determined by its component at one ordering. For fixed vectors the possible degrees in the first letter are determined by the lower degrees. Matrix Cauchy bounds the total multiplicity of $\rho$ for those lower degrees by $D_a(\rho)$.

To count multisets of the exponent vectors set $x_i=\lambda_i/(a+\lambda_i)$ and $z=a/(2P)\le1/2$ eventually by (10). Their number is at most
$$
           z^{-a}\prod_{i=2}^r x_i^{-\lambda_i}
                   \prod_{\alpha\in\mathbb Z_{\ge0}^{r-1}}(1-z x^\alpha)^{-1}.
$$
The spatial powers cost at most $e^{a(r-1)}$ and the log of the last product is at most $2zP=a$. Since $P/a\le 2^{r-1}YU$, this proves (11).

**The columns used in the target.** Choose $\kappa>0$ sufficiently small depending only on $c_2$ and an upper bound on $n/a$. Then in (7)
$$
      200nk\le\gamma_2/4,\qquad 200k<a.
$$
This follows from $k\le\kappa n/(\log n)^2$. Take $C_0$ large enough that $r\le C_0\log n$ by (2). Since $\lambda_3\le p=O(a^{3/2})=o(\gamma_2)$, there are enough height-two columns for any requirement up to $nw/2$. Use the heights in positions
$$
                   \lfloor\lambda_{q+2}/2\rfloor<j\le\lambda_{q+2}
$$
for the taller factors, choosing $e_\ast$ distinct positions of the same height parity from this interval. They exist by (4) and (7) since at least half have one parity. Their total height is even. The heights are at least $q+2$ and at most $r$, since $\lambda_{q+2}/2>aH$ eventually. We require no gap between successive lengths here. Removing all selected columns leaves a partition $\xi$ with
$$
              \xi_i\ge\gamma_i/2\quad(1\le i\le r),\qquad
                         (\xi_{r+1},\xi_{r+2},\ldots)=\rho .                 \tag{12}
$$
For $3\le i\le r$ any affected row has length above $\lambda_{q+2}/2$ and loses at most $e_\ast=o(\lambda_{q+2})$. The first two rows satisfy (12) by the total degree bound and our choice of $\kappa$.

**Target.** Set $T_0=[s_\gamma]h_n[h_a]$. By Weyl dimension,
$$
              D_n(\xi)\ \ge\
                D_a(\rho)\exp\{n\log(a^2 U)-O(nr)\}.                         \tag{13}
$$
Indeed retain first all factors within the last $n-r$ rows, giving $D_{n-r}(\rho)\ge D_a(\rho)$. For each $i\le r$ use the factors paired with $j>r$ for which $\xi_j\le a$. There are $n-O(r+\sqrt a)$ such indices. Each factor is at least $\gamma_i/(4n)$ by (12) and $\gamma_i/a\to\infty$ uniformly over this block. Omitting $O(r+\sqrt a)$ copies of a log of size $O(\log a)$ costs $o(n)$ per row. All unused factors are at least one. Finally
$$
             \prod_{i=1}^r(\gamma_i/a)=(\gamma_1/a)\,a U\asymp a^2 U,
$$
and changing the denominators from $a$ to $4n$ costs $O(r)$ in the log per slot. This proves (13).

By (6) the factorial and the weight count together cost at most $2n\log a+O(n)$ in the log. Consequently
$$
             T_0\ge D_a(\rho)\exp\{n\log U-O(nr)\}.                           \tag{14}
$$
Keeping the two leading rows in (13) is essential to cancel this cost. With $Y=1$, (10), (11) and (14) give $T\ge T_0>S$, contradicting the assumed failures. This proves Theorem 1.

## 6. An alternative treatment of the second row

One can omit the fourth input of Section 1 entirely if one uses a short binary estimate instead. This separates the new bound from the general repeated-coordinate estimates. The proof still requires redistribution and the stated absolute bounds.

Pass to a subsequence with a limit for $\lambda_2/a^2$, possibly infinite. For a bounded ratio simply shorten the first row to reach $n=K a$ for a sufficiently large fixed integer $K\ge4$. The argument works unchanged with $Y=1$ since $p=o(a^2)$.

Suppose now $\lambda_2/a^2\to\infty$. Use
$$
 t=\lfloor\lambda_2/a\rfloor-2a,\qquad
 h=\max(0,\lfloor(\lambda_1-\lambda_2)/a\rfloor),\qquad d=2t .
$$
Remove $at$ columns of height two and $ah$ of height one. The retained second part is $2a^2+O(a)$, well above $\lambda_3$. The retained first part is at least as large. The remaining number of sites is $n=b-2t-h=4a+o(a)$, since $p=o(a^2)$. This gives (9) and (14), even at a tie of the two retained parts.

We recall the [binary estimate and leading monomial argument, (29) and (31)](../thin-classes/Thin.md#10-arbitrarily-large-ratios). The multiplicity $D'$ of $((at)^2)$ in $h_{2t}[h_a]$ satisfies
$$
                     \log D'\ge a\log(d/a)-O(a)=a\log Y-O(a).
$$
Here $d$ is even, $d/a\to\infty$, $d\le b<a^2$. For clarity, choose independent geometric occupations at indices $0,\ldots,a$ of mean $v=d/(a+1)$, with variance $\sigma^2=v(1+v)$. The probability difference at count $d$ and weighted sums $ad/2$ and $ad/2-1$ equals
$$
                     D'(1+v)^{-a-1}(v/(1+v))^d
$$
by binary weight inversion. If $\phi$ is the centered characteristic function of one occupation, this difference is
$$
      \frac1{(2\pi)^2}\int_{[-\pi,\pi]^2}
               (1-\cos y)\prod_{j=0}^a\phi(x+jy)\,dx\,dy
                      \ \sim\ \frac{12^{3/2}}{4\pi\sigma^4 a^5}.               \tag{15}
$$
The cosine follows by reflection of the weights. To see the equivalent, put $z=x+ay/2$ modulo $2\pi$ in the principal interval. Outside $|z|+a|y|\le\epsilon$ the sum of $\sin^2((x+jy)/2)$ is at least $c_\epsilon a$. Use the finite geometric sum at $|y|\ge10/a$ and a uniform integral approximation on the remaining compact range of $ay$. As $|\phi(u)|=(1+4\sigma^2\sin^2(u/2))^{-1/2}$, the exterior is exponentially small. Inside, a fixed fraction of the centered arguments have size at least a fixed multiple of $|z|+a|y|$ modulo $2\pi$ by the variance of $j/a$. The product is bounded by $(1+c\sigma^2(z^2+a^2y^2))^{-c'a}$. At $V=\sigma\sqrt a\,z$, $W=\sigma a^{3/2}y$ it converges to $\exp(-(V^2+W^2/12)/2)$ by Taylor expansion with third absolute centered moment $O(\sigma^3)$. The bound gives an integrable majorant even with the weight $W^2$, by taking $a$ large. Using $\sigma^2 a^3(1-\cos y)\to W^2/2$ gives (15). Since $\sigma=O(a)$, undoing the probability factor gives the claimed log bound.

Choose bases with distinct leading monomials for the two highest spaces of dimensions $T_0$ and $D'$ in the same polynomial algebra on degree-$a$ forms. Use just the first two coordinates for the binary space. In a product of leading monomials the first factor is determined off the $a+1$ binary generators. On them its exponents have sum at most $n$, with at most $\binom{n+a+1}{a+1}=\exp(O(a))$ choices. Thus multiplication and then multiplication by the remaining pure power give
$$
                  T\ge T_0 D'\exp(-O(a))
                       \ge T_0\exp(a\log Y-O(a)).
$$
This cancels $a\log Y$ in (11), and (10) and (14) again contradict failure. The alternative uses no estimates for distributions of repeated weights from the equal-coordinates paper.

## 7. A finite example at full height

Here is an application of the interpolation alone. The large numbers permit elementary slack in every count. Take $a=10^{100}$, $q=1$ or $2$, $r=q+2$, and $u=10^{40/q}$. For every $b\ge4a$ form the partition of $ab$ by filling the first row above
$$
                  \left(a^2/10^6,\ (a u)^q,\ 1^{a-r}\right).
$$
It has exactly $a$ rows. We claim
$$
                              T>10^{60a}S>0.                                  \tag{16}
$$
This calculation uses no onset or earlier asymptotic estimate.

Use $n=4a$ for the retained target and also test $n=a$ for the source, with the inner degree then equal to $b$. Take $k=2^{298}$ in both constructions. The formulas of Sections 3 and 4 are finite and the following bounds suffice. They can also be checked by [integer arithmetic](budget.py).

* We have $n_0<30k$, $3\cdot10^9<L<3\cdot10^{10}$ in both cases, so the size ranges are disjoint. Each set contains between $0.32n$ and $0.35n$ slots by the formulas of Section 3. Thus the triangle inequalities hold for deficits between $169k$ and $200k$ per slot.
* Use height $r$ for every tall minor. There are $au-1$ such columns. We need at most $2qnM<au/2$, where $M\le 4\cdot10^{10}$ for $q=1$ and $M\le2\cdot10^5$ for $q=2$. Each anchor set has at least $r-1$ elements. Both $2qM$ and $1+qr(2qnM)/k$ are below $k$. Thus degrees before filling are at most $31k$.
* We have $200k<a$ and $200nk\le (a^2/10^6)/4$. The $a^2/10^6-au$ two-row columns suffice. The remaining partition satisfies (12). At $n=a$ the same full rank argument (6) gives $S>0$ since the remaining partition has at most $a$ rows.

For the magnitude take $n=4a$ again, $\rho=(1^{a-r})$, $U=u^q/10^6=10^{34}$. The multiset computation before (11) gives
$$
          S\le D_a(\rho)(6^r U)^a\le D_a(\rho)10^{38a}.
$$
Indeed $2P/a\le 2^r U$ and the exponential cost is at most $e^{ar}$. For every retained upper row use all $n-r$ factors paired with the lower rows in (13). These lower entries are at most one. The first part of the retained label is at least $a^2$, so
$$
   T\ge D_a(\rho)\frac{(a^2 U/16^r)^{n-r}}{(24a^2)^n}
      \ge D_a(\rho)\,10^{34(n-r)-7n-200r}
      > D_a(\rho)\,10^{98a}.
$$
Here $n!\le n^n$, $e(a+1)\le6a$ and $24\cdot16^r<10^7$. Multiplying by a pure power handles all $b>4a$ on the target side. The source bound was uniform in $b$. This proves (16).

**Scope.** The result addresses every height but still leaves a growing interval of possible degree ratios. The factor $(\log a)^2$ enters through the redistribution lower bound on the second row and through the area estimate (2). A smaller exponent would require more information than these estimates and the two choices in (4) provide here.
