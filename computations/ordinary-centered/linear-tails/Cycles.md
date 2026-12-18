# The lower character at its mean weight

Local research draft. Let $r\ge3$ be fixed, $d\asymp n$, $N=n-r$ and
\[
   \ell(\beta)\le N,\quad \beta_1\le C_0 n,\quad m=|\beta|,\quad
   \mu=m/n,\quad D=d-\mu\ge\delta n .
\]
In particular $D\asymp n$ but $D$ need not be integral. Write $J=J_N(\beta)$. With $r$ upper letters $X$ put
\[
  R(X)=[s_\beta(Y)]\prod_{i,j}(1-Y_j/X_i)\ h_n[h_d(X,Y)] .
\]
Take $X=e^{w/D}$, $\sum w_i=0$. Let $g(w)$ be the uniform simplex moment generating function on $r$ parts and write $B=D^{r-1}/(r-1)!$. The aim is to prove on a fixed small complex neighborhood of every fixed closed real ball in this hyperplane that
\[
       R(X)=\frac{(B g(w))^n}{n!}J\,\mathcal H_n(w),
             \qquad |\mathcal H_n(w)|\le C,\qquad
                       \mathcal H_n(h)\ge c>0\quad(h\text{ real}).  \tag{1}
\]
The last bound holds for sufficiently large $n$. The constants are uniform in $\beta$ under the given bounds.

## 1. Functionals and centering

Use [the cycle expansion](../virtual-tails/Cycles.md) with $\tau=-1$, $\epsilon=1$. For each permutation $\pi$ of $n$ letters, form the union $Z_\pi$ of the $l$-th roots of one variable $z$ for each cycle of length $l$. In $s_\beta(Z_\pi-X^{-1})$ apply independently on each cycle the linear functional
\[
                        z^k\longmapsto h_{d-k}(X^l)
\]
using zero for negative degree. The sum is $n!R(X)$. The expansion is polynomial in each cycle variable by invariance under cyclic rotation of its roots.

For fixed points use the contour functional
\[
  \mathcal D(f)=\frac1{2\pi i}\oint
        \frac{u^{D+r-1} f(-\log u)}{\prod_{i=1}^r(u-X_i)}\,du,
        \quad H=\mathcal D(1),\qquad L(f)=\mathcal D(f)/H.           \tag{2}
\]
Take a circle about one of radius $C_1/D$ enclosing all the letters at distance $\gg1/D$ from the contour and the local log branch at one. Here and below a circle about one is centered at the number $1$. The extended fixed-point rule is
\[
                 z^k\longmapsto\mathcal D(e^{(k-\mu)y}),
                            \qquad y=-\log u .
\]
It agrees with $h_{d-k}(X)$ for $0\le k\le d$ by the residue formula, since $D+\mu=d$. On the range $0\le k\le\beta_1$ its error has modulus at most $CB\,\mathbf1_{k>d}$. The range suffices by column strictness in the positive alphabet. For a moved cycle of length $l$, the exponent $k$ is the sum on the $l$ root letters divided by $l$, so $0\le k\le\beta_1$ as well. Its value is bounded by $C^l B$ using the dimension and the largest radius.

Setting $u=1+z'/D$ in (2) gives
\[
                        H/B=g(w)+O(1/n),                          \tag{3}
\]
since the limiting integral after division by $D^{r-1}$ is that of $e^{z'}/\prod(z'-w_i)$. It equals $g(w)/(r-1)!$ by taking the same limit at integer degrees in the composition Riemann sum. The $O(1/n)$ error holds on compact complex sets by Taylor expansion on the fixed circle. On the stated neighborhood $g$ is bounded away from zero, so $L$ is a complex measure of bounded total variation supported on $|y|\le C/n$ in the sense of this contour integral. Set
\[
              a_0=L(y),\qquad V=L((y-a_0)^2).
\]
They are analytic, of sizes $O(1/n)$ and $O(1/n^2)$, respectively, and real on the real locus. Also let $H_2$ be $H$ with $X$ replaced by $X^2$ in (2). Use a large enough circle for both. For $l=2$, uniformly on $0\le k\le\beta_1$ we have
\[
                 |h_{d-k}(X^2)-H_2|\le C B |k-\mu|/n.             \tag{4}
\]
For $k\le d$ use the inserted exponential in (2), and for $k>d$ use $d-\mu\ge\delta n$.

## 2. Separate the extended fixed points

Consider a permutation moving $f$ points in $j$ cycles of lengths at least two. Choose $s$ fixed points to carry the error between the actual and extended rules. Put
\[
           p=f+s,\quad F=n-p,\quad M=F-r=N-p .
\]
Initially take $F\ge n/2$. The other $p$ positive letters form an alphabet $A$, including roots and error variables. Apply the extended rule on the first $F$ letters and divide out $H^F$. Introduce positive log letters $y_i=-\log u_i$ on their contours and subtracted log letters $b_j=-w_j/D$ from $X^{-1}$. We have $\sum b_j=0$. Denote by $Y_0$ the signed list obtained by subtracting $a_0$ from each of these log letters on both sides. Splitting off $A$, the expression after application of the extended functionals is
\[
   \sum_{\rho\subseteq\beta} e^{a_0(|\rho|-\mu M)}
        s_{\beta/\rho}(A)\,
        L^{\otimes F}\!\left[
           e^{-\mu x p_1(Y_0)}s_\rho(e^{xY_0})\right]_{x=1}.        \tag{5}
\]
Indeed the extra twist for the positive letters is $e^{-\mu\sum y_i}$ by (2). The subtracted logs sum to zero, so the signed first power sum before centering equals $\sum y_i$. Homogeneity gives exactly the prefactor in (5).

Normalize in this section by a further $B^{j+s}J$ after applying the remaining functionals. The low degrees through $M$ in $x$ vanish unless $\ell(\rho)\le M$. Otherwise $||\rho|/M-\mu|\le C(1+p)$ for contributing skew terms. Indeed the $p$ ordinary letters carry at most $p\beta_1$ boxes in total, $m=n\mu$ and $M=n-r-p$. The same size argument bounds $|a_0(|\rho|-\mu M)|$ by $C(1+p)$. Apply [Translation, (1)](Translation.md). Before grouping by cycles the positive monomials of $s_{\beta/\rho}(A)$ times $J_M(\rho)/J$ are exactly the probabilities for splitting an ordinary rank-$N$ tableau at $M$. All root phases have modulus one. Noninteger powers cancel in the symmetric expression and can be discarded before applying the remaining functionals. Their absolute costs divided by $B^{j+s}$ are at most $C^p$, and the $s$ error letters must each have content above $d$. Since $m/N=\mu+O(1)$, [Weights, (2)](Weights.md) bounds the normalized low-degree sum by
\[
                         C^{1+p}e^{-c n s}.                        \tag{6}
\]
The content constraint is imposed only on the error letters, independently of the groupings of the other letters. If $s=0$ the exponential is one.

## 3. The coefficients above degree M

This is where a bound exponential in the total size $m$ would be too expensive. The following estimate holds with any prescribed $A_0>0$ for sufficiently large $n$. In the normalization of Section 2 the contribution of degrees above $M$ has modulus at most
\[
                             e^{-A_0 n+C_{A_0}p}.                  \tag{7}
\]
The constants may also depend on the compact set for $w$.

To prove it bound (5) on a circle $|x|=R_0>1$, fixed later. All positive and subtracted entries of $Y_0$ have modulus at most $C/n$ on the contours. In the difference of alphabets expand
\[
    s_\rho(e^{xY_0})=
     \sum_{\gamma\subseteq\rho}(-1)^{|\rho|-|\gamma|}
      s_\gamma(e^{x y^+})\,s_{\rho'/\gamma'}(e^{x b^-})
\]
where $y^+$ and $b^-$ are the two centered lists and primes denote transposes. A contributing term removes at most $r$ boxes per row in $\rho$, so $|\rho|-|\gamma|\le rn$ since $\ell(\rho)\le N$. Also $\gamma$ fits on $F$ letters. Thus $||\gamma|/F-\mu|\le C(1+p)$ by the same size argument as for (5). The subtracted factor in absolute value costs at most $s_{\rho'/\gamma'}(1^r)e^{C R_0}$. For the positive factor **retain its centering**. From [Weights, (1)](Weights.md) applied to $\operatorname{Re}(x y^+)$,
\[
 \left|e^{-\mu x\sum y_i^+}s_\gamma(e^{x y^+})\right|
        \le J_F(\gamma)\exp\left(C R_0^2+C R_0(1+p)\right).
\]
Here the norm squared of the real tilt is at most $C R_0^2/n$. The remaining twist on $r$ subtracted letters costs $e^{O(R_0)}$. The contour total variations cost $C^n$ independently of $R_0$. The prefactor in (5) still costs at most $e^{C(1+p)}$, including for $\ell(\rho)>M$ since only the size bound is needed.

The sum of all unsigned dimensions is at most $e^{C n}J$, independently of $R_0$. In detail it equals
\[
           \sum_{\rho,\gamma}J_F(\gamma)\,
                     s_{\rho'/\gamma'}(1^r)s_{\beta/\rho}(1^p).
\]
For each $\rho$ its inner sum describes a positive $F$-letter alphabet with $r$ subtracted letters when signs are dropped. By skew Cauchy, or by associating the three alphabets in the other order, the double sum equals $\sum_{\nu\subseteq\beta}J_n(\nu)s_{\beta'/\nu'}(1^r)$. The bound follows from the dual Pieri estimate [Translation, (7)](../virtual-tails/Translation.md), since the rank increase now costs $e^{O(n)}$ by $\beta_1=O(n)$ and $\prod_{j=1}^N(1+C n/j)\le e^{O(n)}$ by factorials. Root phases and moved rules cost at most another $C^p$ after normalization.

The Cauchy tail in $x$ therefore costs
\[
         \frac{R_0^{-M}}{R_0-1}
           \exp\left(C_1 n+C_2 R_0^2+C_2 R_0(1+p)\right).
\]
Since $M\ge n/3$ eventually, first take $\log R_0$ large compared with $A_0+C_1$, then $n$ sufficiently large for this fixed circle. This proves (7). In particular no smallness of $m/n^2$ was used.


## 4. Summing the error terms

There is a separate bound for many error letters. Normalize the whole cycle term by $H^n J$, and for the moment keep an individual permutation. For **every** $F$, before translating any letters, take absolute values in the expansion of $s_\beta(Z_\pi-X^{-1})$ with all $n$ positive letters together. The sum of dimensions is bounded by $e^{C n}J$ as in Section 3. In each ordinary positive shape $\nu\subseteq\beta$ that occurs there, the weights have mean $|\nu|/n\le\mu$ and satisfy Weights (2) in rank $n$. Each error letter must have content above $d$. The fixed-point functionals, extended or error, have modulus at most $CB$ per monomial, with the error restrictions imposed. Moved cycles obey the bound of Section 1, and the absolute contribution from the subtracted letters at $X^{-1}$ costs at most $e^{O(n)}$. In this normalization the result for a specified set of error letters is bounded by
\[
                        B^{j-f} e^{C n-c n s}.                    \tag{8}
\]
Constants here are independent of $A_0$ from (7).

For a cycle profile $(c_l)_{l\ge2}$ with $f=\sum l c_l$ and $j=\sum c_l$, multiplying $B^{j-f} C^f$ by its permutation count is bounded above by
\[
               \prod_{l\ge2}\frac{1}{c_l!}
                     \left(\frac{C^l n^l}{l B^{l-1}}\right)^{c_l}. \tag{9}
\]
For every fixed $C$ this is summable uniformly since $B\gg n^2$. The sum on profiles containing a cycle of length at least three is $O(1/n)$ and the part with $f\ge n/3$ is $e^{-c' n\log n}$, by inserting $n^{f/8}$, as in [the cycle count](../virtual-tails/Cycles.md). Choose a large fixed integer $s_0$ so (8) for $s\ge s_0$ pays even the $2^n$ choices of subsets with an exponentially decaying remainder. For $s<s_0$ with $F<n/2$ use (8) and the $f\ge n/3$ bound. This also pays the $e^{C n}$ cost.

For $s<s_0$ and $F\ge n/2$ apply (6) and (7), the latter with $A_0=1$. The change from their normalization to $H^nJ$ costs at most $C^p B^{j-f}$. The $C_{A_0}p$ in (7) now costs a fixed exponential in $f$ and a fixed constant, paid by (9). The subset count is at most $n^{s_0}$, so (7) is negligible, as is (6) for $s\ge1$. Thus the only terms to evaluate are $s=0$ with bounded numbers of disjoint transpositions, with a uniformly summable tail in that number. In particular (7) alone is not used to control an unbounded number of error letters.

## 5. The main trace

Let $K$ denote the rank-$N$ tableau content of $\beta$. On $\mathbf S_\beta(\mathbb C^N)$ put
\[
 W|_K=\exp\left(\tfrac12 V\sum_{i=1}^{N}(K_i-\mu)^2\right)I|_K,
 \quad A_\beta=\binom N2^{-1}\sum_{i<k} P_{ik},\qquad
                  \Omega=\frac{n^2 H_2}{2 H^2},
\]
where $P_{ik}$ is the action of the permutation interchanging two coordinate letters. Then
\[
       \frac{n!R(X)}{H^n J}
             = e^{a_0 r\mu}
                   \frac{\operatorname{Tr}(W e^{\Omega A_\beta})}{J}
                         +o(1).                                   \tag{10}
\]
Here $V$ is the centered second moment from Section 1. Both $W$ and the average of the permutations are operators in the same representation. The estimate of the trace does not require a uniform bound on the operator norm of $W$.

To prove (10) fix $j$ transpositions, $p=f=2j$, $s=0$, and use (5). The high degrees are negligible by Section 3. In the low degrees use the approximation in (1) of Translation for every $\rho$ that fits. The resulting positive comparison measure is the ordinary tableau law obtained by putting the first $M$ letters in $\rho$ and the remaining $p$ letters in the skew part. With this law
\[
   |\rho|-\mu M=r\mu-\sum_{i>M}(K_i-\mu).
\]
Replace the prefactor by $e^{a_0 r\mu}$ with $o(1)$ normalized cost because the last sum divided by $n$ tends to zero in probability by (2) of Weights. Replace the transposition rules by $H_2$ times evaluation at $z=1$ by (4). For each pair, $k$ is the average of the two contents in the monomial whenever the total is even. The odd totals cancel before evaluation, and the difference for the even totals tends to zero after division by $B$ in the same probability estimate. All these replacements are justified under absolute values by (3) of Weights for the exponential correction and boundedness of the other factors after normalization. More explicitly the first $M$ coordinates are exactly those of the ordinary tableau in the outer expectation in Translation (1). The absolute value of the correction is bounded by $\exp(C Q(K)/n^2)$ with $Q$ on all $N$ coordinates, uniformly integrable by (3) of Weights.

After the replacements the root alphabets are the eigenvalues $(1,-1)$ of each pair interchange. The resulting weighted sum is the normalized trace of the disjoint transpositions in rank $N$, weighted by $W$ restricted in its exponent to $i\le M$. Indeed the diagonal torus in the first $M$ coordinates commutes with basis changes on the final $p$ letters. Taking the trace separately at each first-block weight evaluates the remaining character at those eigenvalues. One can now include the remaining $p$ coordinates in the exponent of $W$, even though they were not fixed during the basis changes. The trace change is at most the trace norm of the difference divided by $J$, since permutations are unitary. That norm is the ordinary tableau expectation of the absolute difference of the scalar weights. It tends to zero by (2)–(3) of Weights since $p$ is fixed. This step avoids treating weight spaces on moved letters as if they were invariant individually.

The normalized trace for $j$ disjoint transpositions may be replaced by $\operatorname{Tr}(W A_\beta^j)/J+o(1)$. Independent uniform transpositions overlap with probability $O_j(1/N)$. They are otherwise conjugate by coordinate permutations, which preserve $W$. The normalized trace norm of $W$ is bounded by (3) of Weights. Multiplying by the number $n^{\underline{2j}}/(2^j j!)$ and the factors $H_2^j/H^{2j}$ now gives the coefficient $\Omega^j/j!$ up to $o(1)$. Sum using Section 4 and $|\Omega|\le C$ to obtain (10).

On the real ball $A_\beta$ is self-adjoint with norm at most one. The operator $W$ is positive, with $\operatorname{Tr} W/J\ge c>0$ by Jensen's inequality and (3) of Weights, since $V$ is real of size $O(1/n^2)$. Thus the trace in (10) divided by $J$ is bounded below by $c e^{-|\Omega|}$, and $e^{a_0 r\mu}$ is bounded away from zero. On the complex neighborhood the normalized trace norm bound and $|\Omega|\le C$ give the upper bound. Analyticity of the actual function in (1) follows from its definition. By (3) and $H>0$ for real $w$ at large $n$, the factor $(H/(Bg))^n$ is bounded and bounded away from zero in modulus. This completes (1).

