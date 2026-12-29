# Finite linear tests for repeated determinant degrees

Research draft of 29 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

## 1. Joint degree requirements

Let $I$ be a permutation-invariant ideal on countably many columns of $U=\mathbb C^r$. A product of $k$ determinants of $r$ columns has order $k$ and survives if it lies outside $I$. A **repeating template** is a product whose copies survive jointly in every number. Its $s$ centers are shared and all its other labels, called ordinary, are disjoint between copies. Centers are allowed to be unused.

We ask for a rational list $x_d\ge0$ of finite support, where $x_d$ specifies the number of ordinary labels of degree exactly $d$ per determinant. Also prescribe the rational degrees $z_c\ge0$ per determinant of the individual centers. Thus
$$
                    \sum_{d\ge1}d x_d+\sum_{c=1}^s z_c=r.              \tag{1}
$$
Realization means realization at **some** positive integral order, allowing a common multiple.

For a downward closed $D\subseteq\mathbb N^r$, write $D[d]=\{\alpha\in D:|\alpha|=d\}$. Each such $D$ can be specified by finitely many boxes with upper bounds in $\mathbb N\cup\{\infty\}$. For subsets $A_c\subseteq\{1,\ldots,r\}$, a linear test on $D,A_1,\ldots,A_s$ asks whether
$$
 \begin{aligned}
   &u_{d,\alpha},v_{c,i}\ge0,\\
   &\sum_{\alpha\in D[d]}u_{d,\alpha}=x_d,\qquad
                \sum_{i\in A_c}v_{c,i}=z_c,\\
   &\sum_{d,\alpha}\alpha_i u_{d,\alpha}
                   +\sum_{c:i\in A_c}v_{c,i}=1\qquad(1\le i\le r).
 \end{aligned}                                                        \tag{2}
$$
There are only finitely many variables for each request. They may be real or rational, since the data are rational.

**Theorem 1.** For fixed $I,r,s$ there are finitely many systems, each consisting of finitely many tests (2), such that $(x,z)$ is realized if and only if it passes every test in at least one system. The lists of boxes and subsets can be fixed independently of the requested degrees. Different tests in the same system can use different solutions of their linear equations.

This gives joint tests even for requirements involving many different thresholds. Separate upper bounds on individual counts would only give necessary conditions. The existence proof does not give an algorithm for finding the systems from arbitrary ideal generators.

### 1.1. Counts at large thresholds

Suppose surviving orders are unbounded. Write $N_t$ for the number of labels of degree at least $t$ and
$$
         \rho_t=\limsup_{k\to\infty}
                   \max_{G\text{ surviving of order }k}\frac{N_t(G)}k .
$$

**Theorem 2.** Each $\rho_t$ is rational. If $\rho_t\ne r/t$, its reduced denominator is at most $t^{r-1}$. In particular for $1\le t\le r$, if $\rho_t\ne1$ then
$$
                            |\rho_t-1|\ge t^{1-r}.                      \tag{3}
$$
For all sufficiently large $t$ there are fixed nonnegative integers $e\le r$, $b_i$ and $c_{ij}$ such that
$$
 \begin{aligned}
     \rho_t&=\sum_{i=1}^e \lambda_i(t),\\
     \lambda_i(t)&=\frac{1-\sum_{j<i}c_{ij}\lambda_j(t)}
                           {t-b_i-\sum_{j<i}c_{ij}},
               \qquad \lambda_1(t)\le\cdots\le\lambda_e(t).
 \end{aligned}                                                        \tag{4}
$$
The empty sum is allowed. If $e=r$ the only possibility is $r/t$. Conversely, when $e<r$, every formula (4) with the indicated eventual ordering occurs for a permutation-invariant monomial ideal. In particular $\rho_t$ is eventually one rational function with
$$
                         \rho_t=\frac e t+\frac{\sum_i b_i}{t^2}
                                                   +O(t^{-3}).        \tag{5}
$$
All coefficients of its expansion in $1/t$ are integers. The onset of (4) can depend on the ideal.

These statements refine the [integer limit](../fractional-degrees/Proof.md#6-an-integer-limit). Together with [uniform detection](../uniform-detection/Proof.md#1-a-finite-product-and-its-repeating-part), they give restrictions at every finite order in the ordinary Foulkes investigation. The unrestricted conjecture remains open.

## 2. Finitely many simultaneous evaluations

Replace $I$ by the direct sum of its intersections with the column multidegrees. This preserves survival of products. Fix $s$ center variables and use the [tensor list ring, substitutions and ideal correspondence](../uniform-detection/Proof.md#2-a-polynomial-ring-on-tensor-lists). The ring has ordinary tensor entries $Q_{d,i}\in\operatorname{Sym}^d U$, on countably many lists indexed by degree and with countably many entries per list. Its stable ideal $L$ comes from $I$. Stability allows linear mixing of entries and arbitrary substitutions by contractions from higher degrees, with the centers held fixed. The **lift** of a product is multilinear in separate ordinary entries of the prescribed degrees and uses actual vectors at its centers.

A product repeats if and only if its lift lies outside $\sqrt L$. For one direction, if a product of copies is in $I$, the lift of this product belongs to $L$. Identifying corresponding formal arguments gives a power of the initial lift in $L$. For the other direction, if the lift lies in $\sqrt L$, the [short-list argument in Lemma 3](../uniform-detection/Proof.md#22-stable-primeness) puts a product of sufficiently many copies on separate entries in $L$. That argument for powers of a single polynomial uses only stability of the ideal. By the correspondence the ordinary product belongs to $I$.

The radical of $L$ is a finite intersection of stable ordinary primes. Indeed stable ideals satisfy the ascending chain condition. A maximal stable radical ideal failing such a decomposition would be proper. If it were prime for products of stable ideals, [Lemma 3](../uniform-detection/Proof.md#22-stable-primeness) would make it prime. Otherwise write it as $J$ and take stable ideals $A,B$ outside $J$ with $AB\subseteq J$. Then
$$
                      J=\sqrt{J+A}\cap\sqrt{J+B}
$$
contradicts maximality. The unit ideal uses the empty intersection.

For each such prime take the images of the entries and centers in the fraction field of the quotient. The spans $W_d$ of ordinary entries are closed under contraction, by the [rank minor argument](../uniform-detection/Proof.md#32-finitely-many-fixed-entries). These points can be taken over $\mathbb C$ for our purpose. Indeed the field generated over $\mathbb Q$ by these countably many coordinates is countable. Embed it in $\mathbb C$ by sending a transcendence basis to algebraically independent complex numbers and extending over the algebraic part. Contraction closure is preserved since it is tested by ranks and contraction using coordinate covectors. The polynomial lifts of bracket products have rational coefficients in the monomial coordinates, so their vanishing or nonvanishing is preserved as well. We require only these tests after the embedding, which need not fix arbitrary coefficients of $I$.

Consequently there are finitely many points $(W_\bullet,y_1,\ldots,y_s)$ with the following property. A template repeats if and only if its lift has nonzero evaluation somewhere on one point, using arbitrary inputs in each $W_d$ and the specified center values. Indeed expanding inputs in the generating lists reduces to assignments of entries, and substitutions sending distinct arguments to those entries preserve each stable prime. At any one point the same assertion holds simultaneously for every finite product on disjoint ordinary arguments. Discard points where $W_1$ and the center values do not span $U$. Contraction then places every $W_d$ inside $\operatorname{Sym}^d W_1$, so all determinant products of positive order vanish there.

## 3. Testing a single point in all bases

In a basis of $U$ record all monomial exponents having nonzero coefficient in at least one element of $W_d$, over all $d\ge1$, and include the zero vector. Call this set $D$. It is downward closed. Indeed differentiating a monomial by any complementary multi-index gives the requested submonomial up to nonzero scalar. Other monomials cannot cancel this contribution, and all these contractions are allowed. Let $A_c$ be the set of coordinates nonzero in $y_c$.

A nonzero evaluation at the point implies (2) in every basis. Expand a contributing term of the evaluation in that basis. Every determinant uses each basis vector once. Count the exponents at ordinary inputs and the individual letters at centers, dividing by the order.

### 3.1. Sufficiency up to a common multiple

Suppose the tests hold in every basis. Clear denominators of the requested frequencies with an order $k$, taking $n_d=k x_d$, $m_c=k z_c$. For each used $d$ take a basis of $W_d$ as a single vector $v_d$ in a direct sum of copies of $\operatorname{Sym}^d U$. The row group acts trivially on the indexing of the summands. Put
$$
                    v=\bigotimes_d v_d^{\otimes n_d}
                              \otimes\bigotimes_c y_c^{\otimes m_c}.
$$
The tests guarantee nonzero used factors. In any basis the monomial weights supported in $v$ are precisely sums of the weights supported at its separate factors. Taking their convex hull commutes with this sum. Thus (2) says that the vector $(k,\ldots,k)$ belongs to this convex hull in every basis.

The norm on the $\operatorname{SL}(U)$ orbit of $v$ is bounded below by a positive number. Otherwise take a sequence of transforms with norms tending to zero. Use singular value decomposition with unitary outer factors and positive diagonal entries of product one. The left unitary does not change the norm. Pass to a convergent subsequence of the right unitaries, with limit $R$. Use an orthonormal tensor basis of diagonal weights, scaling symmetric monomials as needed. Each weight supported at $Rv$ has a coordinate bounded away from zero along the subsequence. Take a convex combination of these weights equal to $(k,\ldots,k)$. The corresponding weighted geometric mean of the diagonal scaling factors equals one. At least one coordinate therefore stays bounded away from zero in each transform, a contradiction.

As in the [norm minimum argument](../fractional-degrees/Proof.md#32-redistributing-the-degrees), some positive-degree homogeneous invariant is nonzero on $v$. Indeed a limit of orbit vectors approaching the infimum is a nonzero minimum, with closed orbit by the norm criterion. An invariant separating that orbit from zero has the same value at $v$. Polarize on $l$ copies for the degree $l$ of a nonzero homogeneous invariant. Expand the direct sums. Some choice of separate ordinary tensor inputs from their bases gives a nonzero evaluation. Keep all copies of each center linked. Restriction to ordinary powers and common center vectors gives an invariant polynomial nonzero as a polynomial since ordinary powers span and the specialization at the centers has a nonzero multilinear evaluation. The invariant theorem for vectors expands this polynomial into bracket products of the indicated degrees. Some product has nonzero evaluation at the point. It repeats at order $kl$ with precisely the requested frequencies.

### 3.2. Finitely many bases suffice

The complement in $\mathbb N^r$ of any downward closed set is generated upwards by finitely many vectors by Dickson's lemma. To avoid each of these vectors one must have a strict shortfall in at least one of its coordinates. Distributing these choices describes the downset as a finite union of boxes.

Such finite unions are well-quasi-ordered under inclusion. The corners are well-quasi-ordered by the coordinate order, separating the finitely many possibilities for which coordinates are infinite and applying Dickson's lemma to the rest. By Higman's lemma any infinite sequence of finite lists of corners has an earlier list embedding in a later one with coordinatewise domination. This implies inclusion of the unions. See also the [word argument](../simultaneous-splitting/Proof.md#21-finite-configurations).

For our point, first fix the finite tuple of subsets $A_c$. Among the $D$ arising with these subsets choose the finitely many inclusion-minimal sets. Every other $D$ in the family contains one of them. Enlarging $D$ only adds choices in (2). Use these minimal tests for all possible tuples of subsets. This gives a finite system for one point, valid in every degree at once. Section 2 gives finitely many points, proving Theorem 1. $\square$

## 4. Allowing unused places and taking a single threshold

Suppose only some ordinary frequencies $x_d$ are required, with the remaining determinant places free to use fresh singleton labels and arbitrary center occurrences. For one spanning point drop all center variables in (2) and replace the last equalities by
$$
                            \sum_{d,\alpha}\alpha_i u_{d,\alpha}
                                          \le1\qquad(1\le i\le r).    \tag{6}
$$
This gives the exact criterion at that point. Here $x_1$ is a lower bound when additional singletons are allowed. Necessity is immediate. For sufficiency add $rk-\sum d n_d$ copies of the direct-sum vector formed by a basis of $U$ as free inputs in Section 3.1. These have every weight of the standard representation in every basis. The unused capacities in (6) sum to exactly the required amount, so the convex hull test holds. In the final expansion choose that basis from $W_1$ and the centers. A vector from $W_1$ gets a fresh singleton, and each occurrence of a chosen center gets its original label. Specializing all those letters to the same vector for that center preserves the chosen nonzero evaluation. The number of times a center is used need not be fixed before applying the test.

For a downset write
$$
 C_D(t)=\min\left\{\sum_{i=1}^r w_i:
         w_i\ge0,\quad w\cdot\alpha\ge1\quad(\alpha\in D[t])\right\}.   \tag{7}
$$
By linear programming duality this is the maximum total frequency of degree-$t$ labels with the constraint (6) in this single basis. An empty slice gives zero. Take $s=r$, allowing unused centers, and let $\mathcal B_j$ be the finitely many minimal downsets at the $j$th spanning point, ignoring center supports. Then
$$
                          \rho_t=\max_j\min_{D\in\mathcal B_j} C_D(t)
                          \qquad(t\ge1).                               \tag{8}
$$

Indeed the right side is attained by rational data and the criterion with free places realizes at least this many ordinary labels of degree $t$ per determinant. Repetition proves the lower bound. Conversely [uniform detection](../uniform-detection/Proof.md#1-a-finite-product-and-its-repeating-part) keeps all but a bounded number of the labels of each sufficiently large surviving product in a repeating template of the same order. Use a point at which this template evaluates nontrivially. In each basis every supported monomial of degree at least $t$ contains a degree-$t$ exponent in $D$, by downward closure. Thus (7) bounds the retained count per determinant at every test at this point. Passing to the upper limit gives (8).

### 4.1. Denominators and comparison across thresholds

Take a minimizing vertex in (7) with $q$ positive coordinates. If $q>0$, restricting to these coordinates gives $q$ linearly independent tight monomial equations. Each row of the resulting integer matrix has Euclidean norm at most $t$. Hence the denominator of the sum of weights divides a nonzero determinant of absolute value at most $t^q$. When $q=r$, every row sums to $t$, so uniqueness forces every weight to be $1/t$. This proves the denominator assertion by (8), including the zero vertex. If $t\le r$ the full value $r/t$ also satisfies (3) whenever it differs from one.

The same test yields, for $u>t$,
$$
                u\rho_u\le t\rho_t,\qquad
                (u-t+1)\rho_u\le\lfloor t\rho_t\rfloor .              \tag{9}
$$
Choose a point attaining (8) at $u$ and use a basis and optimal cover attaining its inner minimum at $t$. Its cost $c$ is at most $\rho_t$. In any supported degree-$u$ monomial every choice of $t$ letters has weight at least one. Thus the total weight is at least $u/t$ by averaging. At least $u-t+1$ letters have weight at least $1/t$, and there are at most $\lfloor tc\rfloor$ such basis directions. Counting in (6) for an optimal degree-$u$ packing gives (9).

If $u\rho_u=t\rho_t>0$, all used monomials in that packing have weight exactly $u/t$, so every one of their $t$-subsets has weight one. Since $u>t$, every used letter has weight $1/t$. Every positive-weight coordinate must be used to capacity. Hence $t\rho_t$ is an integer in this equality case.

## 5. The exact formula at large degrees

Fix a single $D$ from (8). Discard boxes having only finite bounds, since they disappear from large slices. If none remain the cost is eventually zero. Let $E$ be the coordinates unbounded in at least one remaining box. Let $B$ bound the sum of all finite bounds in any one box.

Consider a box with infinite directions $H$ and finite bounds $a_j$ at $j\notin H$. For $t>B$ its constraints are equivalent to
$$
        \left(t-\sum_{j\in J}a_j\right)w_i
                     +\sum_{j\in J}a_j w_j\ge1
                      \qquad(i\in H,\ J\subseteq H^c).                \tag{10}
$$
Each inequality comes from a permitted monomial. A cheapest monomial can be obtained by using all finite letters strictly cheaper than the cheapest infinite direction and putting all remaining letters on that direction. This proves sufficiency.

For $t>(r+1)B$ every optimal cover vanishes off $E$. If the sum of those outside weights were $q>0$, remove them and add $Bq/(t-B)$ to each weight in $E$. Each inequality loses at most $Bq$ and regains at least that much on its main coordinate $i$. Total cost strictly falls. Also $w_i\ge1/t$ on $E$, and for every such $i$ some inequality (10) with main coordinate $i$ is tight. Otherwise reduce $w_i$ by a sufficiently small $\varepsilon>0$ and add $B\varepsilon/(t-B)$ at all other coordinates of $E$. The same estimate preserves constraints based elsewhere, and the finitely many constraints based at $i$ have slack. Again cost falls.

Order the coordinates of $E$ by nondecreasing weights. In a tight constraint based at $i$, no positive number of finite letters at a strictly more expensive coordinate can occur. Dropping them would violate another permitted inequality. Drop equal-cost letters as well, preserving equality. With $b_i$ the number from outside $E$ and $c_{ij}$ the number from a cheaper coordinate $j$, the equality is
$$
          \left(t-b_i-\sum_{j<i}c_{ij}\right) w_i
                              +\sum_{j<i}c_{ij}w_j=1 .                \tag{11}
$$
There are only finitely many possible orders and choices of equations. Each system gives rational functions of $t$. Feasibility, ordering and comparison of costs stabilize for large $t$ by the signs of finitely many rational functions. One system therefore gives the optimum for all sufficiently large $t$. The finitely many minima and maximum in (8) stabilize in the same way, proving (4).

Each weight in (11) has expansion $1/t+b_i/t^2+O(t^{-3})$, giving (5). The recurrence uses only integers and division by $t$ minus a fixed integer, so all further coefficients are integral. If $E$ is the full set there are no outside letters, and the constant choice $1/t$ is optimal by the pure monomials in each direction.

### 5.1. Realizing all the formulas

Fix a formula (4) of length $e<r$ with nonnegative integer data and the stated eventual ordering. Use basis directions $1,\ldots,e$ and another direction $z$, with any remaining directions extra. In each ordinary column allow exactly the monomials in the following downset.

* Include the constant and all degree-one monomials.
* For each $i\le e$, include the box with no bound at $i$, bounds $c_{ij}$ for $j<i$, bound $b_i$ at $z$ and zero elsewhere.

Take the ideal generated independently in every column by the forbidden monomials. For large $t$ the displayed $\lambda_i(t)$ on the first $e$ coordinates and zero elsewhere cover $D[t]$, since taking all the finite bounds in box $i$ minimizes the weight there. In a surviving bracket product there is a monomial with nonzero coefficient, permitted at every column. Each label of degree at least $t$ uses weight at least one, and each determinant uses total weight $\sum\lambda_i(t)$. This is the desired upper bound. If $e=0$ the construction already suffices.

For the matching lower bound write $a_i=t-b_i-\sum_{j<i}c_{ij}$. Use the monomial tensor with $a_i$ letters $i$, $b_i$ letters $z$ and $c_{ij}$ letters $j<i$. Assign it rational frequency $p_i$ determined in descending order by
$$
                        a_i p_i+\sum_{h>i}c_{hi}p_h=1 .
$$
These frequencies are positive and $1/t+O(t^{-2})$ for large $t$. Complete the $z$ frequency with $1-\sum b_i p_i$ singleton vectors, and use one singleton vector per extra direction. Each basis direction has total incidence one. The two triangular systems give $\sum p_i=\sum\lambda_i(t)$ by transposition.

Take a common multiple clearing all denominators. The tensor product of these inputs, normalized individually, is a norm minimum. A diagonal infinitesimal action has total expectation zero for every traceless diagonal by the incidences, and an off-diagonal matrix unit changes the monomial weight and has zero expectation in each factor. Convexity along Hermitian generators and polar decomposition give the assertion. As in Section 3.1, an invariant nonzero there yields a bracket product on some further multiple with nonzero evaluation at these monomial tensors. This extracts a nonzero coefficient of a permitted monomial, up to a nonzero scalar. The product repeats on separate labels since the ideal is defined column by column. Thus (4) is attained.

For instance $e=2$, $b_1=0$, $b_2=c_{21}=1$ gives
$$
                    \rho_t=\frac1t+\frac{1-1/t}{t-2}
                           =\frac{2t-3}{t(t-2)}
$$
for all sufficiently large $t$. The coefficients of $1/t$ and $1/(t-2)$ in partial fractions are $3/2$ and $1/2$. In particular simply summing two reciprocals of integral shifts of $t$ would miss this example. This proves Theorem 2. $\square$
