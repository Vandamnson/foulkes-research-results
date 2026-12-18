# Ordered multiplicity growth by disjoint pairs

Local research draft, 14 December 2026. This argument is independent of the flag estimates. It gives a quantitative comparison of **weight** multiplicities when adding a new coordinate. The outer permutation invariants need a further argument.

For $\lambda\vdash N$ of length at most $j$, write $K_j^*(\lambda)$ for the weight multiplicity in $\mathbf S_\lambda\mathbb C^j$ of a weight as balanced as possible. Its coordinates are $\lfloor d\rfloor,\lceil d\rceil$, with $d=N/j$. This weight has maximum multiplicity by the two-coordinate $\mathfrak{sl}_2$ strings. The notation agrees with $K_j$ at integral $d$. Define
\[
 v_j=\frac{\sum_i(\lambda_i-d)^2+\sum_{i<l}(\lambda_i-\lambda_l)}{j^2-1}.
\]
The integers $j$ here need not divide $N$.

**Theorem.** Let $b$ be sufficiently large, $s=\lceil\log b\rceil$ and $s\le j<b$. Suppose $N\le b^2$ and
\[
                 d\ge s^{400},\qquad s^{100}\le v_j\le d^2/s^4.     \tag{1}
\]
Then for any fixed $M$ (with the onset depending on $M$),
\[
                 K_{j+1}^*(\lambda)\ge b^M K_j^*(\lambda).          \tag{2}
\]
In fact the ratio is at least $\exp(c\log b\log\log b)$ with an absolute $c>0$ for sufficiently large $b$.

## 1. A bound on the largest weight space

For a partition $\alpha$ in $s$ parts and spread $P=\alpha_1-\alpha_s$ we claim
\[
       \frac{\dim \mathbf S_\alpha\mathbb C^s}
                 {\max_\eta K_{\alpha,\eta}}\ge
                        \left(\frac{1+P}{C s^5}\right)^{s-1}.       \tag{3}
\]
Here $K_{\alpha,\eta}$ denotes the multiplicity of weight $\eta$. We give a rounding argument to keep the power of $s$ independent of the dimension of the full Gelfand–Tsetlin polytope.

The polytope consists of real interlacing rows ending at the fixed top row $\alpha$. Its integral patterns of a given weight, the successive row sum differences from bottom to top, count that weight by branching. Its weight image contains the convex hull of all permutations of $\alpha$, realized by nested subsets. In the hyperplane of fixed sum this hull contains the box around the mean of coordinate radius $P/(2s)$. Indeed for each $1\le r<s$ the first $r$ partial sum of $\alpha$ exceeds $r$ times the mean by
\[
        s^{-1}\sum_{i\le r<k}(\alpha_i-\alpha_k)
                     \ge P\,\min(r,s-r)/s .
\]
For example decompose into the successive row gaps to get the inequality. Apply the majorization criterion for a convex hull of permutations. Equivalently any decreasing separating linear functional is a linear combination of partial sums with nonnegative coefficients plus a multiple of the total sum.

Choose the first $s-1$ coordinates of a weight $\xi$ independently within $P/(2s^2)$ of the mean. Fix any real pattern $Y$ of that weight, with the last coordinate fixed by the sum. From a largest weight class of integer patterns $X$ form
\[
              X'=\lfloor (1-t)X+tY+\theta\rfloor,\qquad
              t=1/(8s^2),\quad 0\le\theta<1 ,
\]
where the same scalar is used entrywise. The inequalities and the integral top row are preserved. For fixed $X$, with uniform $\theta$, the probability that some non-top coordinate could also have arisen from a different integer at that position is at most $2t\binom s2$. Indeed only its two neighbors can collide, and each collision has probability $t$. Thus for some $\theta$ at least half the class has unique output, for each $Y$ separately. Output weights differ coordinatewise from $(1-t)\operatorname{wt}(X)+t\xi$ by at most $2s$.

Take a grid of spacing $5s/t$ in each of the chosen $s-1$ coordinates of $\xi$. The sets of output patterns from distinct grid points are disjoint. Counting gives (3) with a large absolute $C$, including small $P$ by the trivial ratio one.

## 2. Energy on subsets

Fix a balanced weight $\eta$ for $j$ and let $Z$ be its space. Use a unitary form. For $i\ne l$ put
\[
          A_{il}=(E_{il}E_{li}+E_{li}E_{il})/2\quad\text{on }Z .
\]
These operators preserve $Z$, are positive semidefinite and have norm at most $(d+2)^2$. Indeed in the two-coordinate string of spin $J$ the value is $J(J+1)-(\eta_i-\eta_l)^2/4$ with $J\le(\eta_i+\eta_l)/2\le d+1$. Disjoint pairs give commuting operators.

The sum over **ordered** pairs is scalar,
\[
 \sum_{i\ne l} A_{il}=(j^2-1)v_j-\sum_i(\eta_i-d)^2=j(j-1)\xi .
\]
This is the quadratic Casimir minus the diagonal contribution. Under (1) we have $v_j/2\le\xi\le2v_j$.

Choose a uniform $s$-subset $I$ of the $j$ coordinates. For each $I$ use the normalized trace on $Z$ to sample eigenvalues of
\[
                  Y_I=\frac1{s(s-1)}\sum_{i\ne l\in I}A_{il}.
\]
Denote the resulting variable by $Y$ and put $S=s(s-1)$. Its mean is $\xi$. We need a lower bound for the mass where it is neither tiny nor too large.

Let $T_I$ be the sum of $A_{il} A_{uv}$ over all quadruples of distinct indices in $I$. This is positive semidefinite. Since the sum of pairs fully disjoint from any given pair is bounded above by $j(j-1)\xi$ and commutes with that pair, we get
\[
 \mathbb E_I\,\operatorname{tr}_{Z,\rm norm} T_I
     \le \frac{(s)_4}{(j)_4}\,j^2(j-1)^2 \xi^2\le 4 S^2\xi^2,         \tag{4}
\]
where $(m)_4=m(m-1)(m-2)(m-3)$ and $s$ is large.

The subset sum $S Y_I$ commutes with each of its terms on $Z$. In fact it equals the subset Casimir minus the sum of squares of the diagonal weights, scalar on each fixed-weight part of an irreducible for the subset. For any given pair at most $4s$ ordered pairs meet it. The sum over disjoint pairs in $I$ is at least $S Y_I-4s(d+2)^2$. Both sides commute with the given pair operator. Multiplying by that operator and summing gives
\[
                   T_I\ge S Y_I(S Y_I-4s(d+2)^2).
\]
On the part with $Y\ge12 d^2/s$ the right side is at least $S^2Y^2/2$ for large $s$. On its complement use positivity of $T_I$. Thus (4) implies
\[
           \mathbb E[Y\,\mathbf1_{Y\ge12d^2/s}]
                         \le 8\xi^2 s/(12d^2)=o(\xi).
\]
The part $Y<\xi/4$ has expectation at most $\xi/4$. Hence the interval
\[
                          \xi/4\le Y\le12d^2/s                      \tag{5}
\]
has probability at least $c\xi/d^2\ge c'/b^4$. Here $d\le b^2$ suffices. There is a fixed $I$ for which the corresponding fraction of $Z$ is at least this large.

## 3. A local increase in dimension

Branch to that group of $s$ coordinates while keeping the complementary coordinates and their weights fixed. On each local label $\mu$ with weight $\eta_I$ the eigenvalue of $Y_I$ satisfies
\[
 s(s-1)Y=\sum_{i=1}^s\mu_i^2+\sum_{i<l}(\mu_i-\mu_l)
                                   -\sum_{i\in I}\eta_i^2.           \tag{6}
\]
Let $P=\mu_1-\mu_s$. From (6) we obtain $Y\le C(P+P^2/s)$ by subtracting the square of the mean. Thus (5) forces $P\ge c\sqrt{v_j}$. Also $\sum\mu_i^2\le 14 s d^2$ by (5) and (6). At least $s/32$ of the parts are at least $d/4$ for large $s$. Indeed those parts carry sum at least $s(d-1)-sd/4$ and one applies Cauchy–Schwarz to their squares.

In the group enlarged by one coordinate, take the same label $\mu$ padded by zero and a maximally balanced weight of size $\sum_{i\in I}\eta_i$ on $s+1$ positions. Its multiplicity is at least $D_{s+1}(\mu)/(1+s(d+1))^s$, since the first $s$ coordinates determine the last. By (3) and Weyl dimension the ratio to the original local multiplicity is at least
\[
          \frac{1}{(1+s(d+1))^s}
           \prod_{i=1}^s\left(1+\frac{\mu_i}{s+1-i}\right)
                         \left(\frac{1+P}{C s^5}\right)^{s-1}.       \tag{7}
\]
If $P\le d/2$ all parts are at least $d/3$, and (7) is at least $(1+P)^{s-1}/(C' s^7)^s$. This is $\exp(\Omega(s\log s))$ by (1). If $P>d/2$, (7) is at least $d^{s/32-1}/(C' s^7)^s$, also $\exp(\Omega(s\log s))$ since $d\ge s^{400}$.

The local weight chosen after adding the coordinate depends only on $I$ and $\eta$, not on $\mu$. All multiplicities of the local labels with the complementary weights persist under enlargement. Indeed in the restriction to the two groups the Littlewood–Richardson coefficients are independent of the dimensions once their labels fit. Equivalently use the coefficient of the unchanged complementary monomial in the Schur function in the union of the two alphabets. Thus these estimates add on the whole part selected by (5). The factor $c'/b^4$ in Section 2 still leaves $\exp(\Omega(s\log s))$. The most balanced weight on all $j+1$ positions has at least that multiplicity. This proves (2).

