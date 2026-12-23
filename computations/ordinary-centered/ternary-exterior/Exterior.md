# The constant 2/9 for an odd block in ordinary Foulkes multiplicities

Research draft of 23 December 2026. Work in characteristic zero. This argument and its project dependencies await independent review.

## 1. A necessary product for a failure

For $3\le a<b$ and $\lambda=(A,B,q,\ldots)\vdash ab$ of length at most $a$ put
$$
     S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad g=b-a .
$$
The length restriction loses no failures $S>T$, by Pieri. Use zeros through row $b$. Let $r$ be a positive odd integer, possibly varying with the diagram. Define
$$
           m=\sum_{j=4}^a|\lambda_j-r|,\qquad
           D=\sum_{j=4}^b|\lambda_j-r|=m+rg .
$$

**Theorem 1.** If there is a sequence of failures with $a\to\infty$ and $D=o(a)$, then
$$
                      \boxed{\quad \frac{Bq}{a^3}\to\frac29 .\quad}          \tag{1}
$$
In particular, for each $\delta>0$ there are $\epsilon>0$ and $a_0$ such that for every $b>a\ge a_0$,
$$
      D\le\epsilon a,\qquad
      \left|\frac{Bq}{a^3}-\frac29\right|\ge\delta
                        \quad\Longrightarrow\quad T\ge S.                   \tag{2}
$$
This follows from the sequential statement by contradiction with $\epsilon\downarrow0$. Neither constant is evaluated. The [even case](../ternary-deviations/Deviation.md#1-a-ratio-with-growing-partitions-on-both-sides-of-a-rectangle) uses a different scale and has no exceptional product.

We prove a finite exclusion near the minimum in Section 3, and give a family of exact equalities approaching (1) in Section 6. The limiting product by itself gives no sign at this boundary. The unrestricted comparison remains open.

**Proof outline.** Subtracting an odd base from every row of a determinant twist forces an exterior power. Sites without exceptional letters therefore use distinct pairs of exponents. A triangle minimizes the sum of scaled coordinates. This gives the bound $2/9$ after the half-unit corrections in (5). A two-dimensional integral gives the same constant as the threshold for a finite minimum in the exterior character calculation. Above the threshold, adding negative letters yields strict growth. The argument permits the number of exceptional letters to grow with $a$.

## 2. The discrete minimum

Suppose $q\ge r$, and put $M=B-r,\ Q=q-r$. Define $\gamma$ to consist of all positive differences $\lambda_j-r$ among $4\le j\le a$, and $\beta$ to consist of the positive reverse differences $r-\lambda_j$ read in reverse order. Write $\beta^+=(r^g,\beta)$, $l=rg$. Then $m=|\gamma|+|\beta|$.

At either orientation use
$$
        (n,d,\eta)=(a,b-r,\beta)
                  \quad\text{or}\quad(b,a-r,\beta^+).
$$
We use the [mixed character identity](../mixed-center/Mixed.md) when $d\ge0$. For the upper alphabet $(1,x,u,P)$ and lower alphabet $R$ keep the definitions of $H_j$, $\Delta$ and $C$ from [the even calculation](../ternary-deviations/Deviation.md#2-exact-generating-series). Here $P,R$ have lengths $\ell(\gamma),\ell(\eta)$. The coefficient is
$$
                 [z^n x^M u^Q]\ \Delta(x,u) V_d^-(z,x,u) J_{d,\eta}^- ,
                                                                            \tag{3}
$$
where
$$
 \begin{aligned}
    V_d^-&=\prod_{v,i\ge0,\ v+i\le d}(1+zx^v u^i),\\
    J_{d,\eta}^-&=[s_\gamma(P)s_\eta(R)]\,C
      \exp\left(\sum_{k\ge1}\frac{(-1)^{k-1}z^k}{k}
       \sum_{\substack{i,j\ge0\\i+j>0}}
         H_{d+j-i}(x^k,u^k)h_i(P^k)h_j(R^k)\right).
 \end{aligned}                                                              \tag{4}
$$
The inner exponential is formal in the exceptional alphabets, truncated by their requested total degree. The only changes from the symmetric case are the cycle sign and the inclusion of all unmarked sites, including the zero pair, in $V_d^-$. Equivalently each site chooses a distinct monomial in the exterior product. If its total exponents in $P,R$ are $p,h$, its exponents $(v,i)$ in $x,u$ satisfy $v+i+p-h\le d$. An unmarked site has $p=h=0$.

For $\xi\ge1$ list the numbers $v+\xi i$ over all distinct pairs of nonnegative integers in increasing order, retaining ties. Denote the $j$th cost by $c_j(\xi)$ and the sum of the first $j$ by $F_j(\xi)$, with $F_0=0$.

**Lemma 2.** Suppose $q\ge r$, $b\ge r$, $N=a-m\ge1$ and $S>0$. Then
$$
    M+\xi Q\ge F_N(\xi)\quad(\xi\ge1),\qquad
              (M+N/2)(Q+N/2)\ge\frac{2N^3}{9}.                              \tag{5}
$$

**Proof.** Before setting the first variable to one, the product of the contraction polynomial and the exterior character in the mixed identity is a genuine character of the auxiliary groups. Indeed the rational Cauchy identity decomposes it into the upper and lower Schur characters with the sign multiplicities of the balanced weights in the corresponding rational site representations. This remains valid for all pairs of partitions with the chosen alphabet lengths. Positivity of $S$ gives an occurrence of the requested highest monomial. In the uncontracted exterior character some term therefore has second and third exponents at most $M,Q$, since the contraction polynomial before Weyl extraction has only nonnegative **exponents**. At most $m$ sites can use exceptional letters. This leaves $N$ distinct unmarked pairs with coordinate sums at most $M,Q$. This proves the first inequality.

For the second, put $X_0=M/N+1/2$, $Y_0=Q/N+1/2$. Take the disjoint half-open unit squares based at these pairs and scale the two axes by $1/X_0,1/Y_0$. The resulting set has area $V=N/(X_0Y_0)$ and mean of the sum of its two coordinates at most two. In the positive quadrant a triangle $x_1+x_2\le\sqrt{2V}$ minimizes this mean at fixed area. Indeed every point outside costs at least every point inside. Its mean is $2\sqrt{2V}/3$ by direct integration. Thus $V\le9/2$, proving (5). $\square$

## 3. A finite comparison just above the discrete minimum

The same argument detects when a change of inner degree cannot change the source. Let $\mu=(B,q,\lambda_4,\ldots)$ be the fixed tail. Put $N=a-m$ as above.

**Theorem 3.** Assume $q\ge r,\ a\ge r,\ N\ge1,\ a^2-|\mu|\ge B$. For any real $\xi\ge1$ with $c_N(\xi)\ge\xi$,
$$
          \boxed{\qquad M+\xi Q<F_{N-1}(\xi)+a-r+1
                             \quad\Longrightarrow\quad T\ge S.\qquad}         \tag{6}
$$
Thus the allowed excess over the minimum $F_N$ is strictly less than $a-r+1-c_N(\xi)$ when this is positive.

**Proof.** For $e\ge a$ use the source at outer degree $a$, inner degree $e$, and first row $ae-|\mu|$. This is a partition by hypothesis. Use the mixed identity with first variable restored as in Lemma 2. To compute the Schur coefficient one may multiply the uncontracted exterior character by the contraction factors and the Weyl denominators. Give the first variable cost zero, $x,u$ costs $1,\xi$, **each positive exceptional letter cost $\xi$**, and the negative alphabet cost zero. In the chosen order every positive root factor in the coefficient formula is $1-X_j/X_i$ with $j>i$ and has only nonnegative costs. So do all contraction factors. In particular the requested cost from all these variables is $M+\xi Q+\xi|\gamma|$.

For a precise bound, expand the denominators as well as the contraction factors. Let $j$ count the positive exceptional letters supplied by factors outside the exterior product. Their number is nonnegative because ratios internal to the positive exceptional alphabet have total exceptional degree zero. The outside factors have $x,u$ cost at least $-\xi j$. They have nonnegative total negative-alphabet degree. Thus at most $m-j$ exceptional letters are used inside.

A change in the coefficient between inner degrees $a$ and $b$ requires a term at $b$ with a site violating the old cap $v+i+p-h\le a-r$. Indeed the surviving monomials identify under increasing every first-variable degree by $b-a$ and the fixed root and contraction factors do not depend on $e$. Distinct monomials stay distinct. Suppose a violating site uses $p$ positive exceptional letters. It has $x,u$ cost at least $a-r+1-p$. Among the other $a-1$ sites at least $N-1+j+p$ are unmarked. Hence
$$
 \begin{aligned}
     M+\xi Q
      &\ge a-r+1-p+F_{N-1+j+p}(\xi)-\xi j\\
      &\ge a-r+1+F_{N-1}(\xi)
 \end{aligned}
$$
by $c_N(\xi)\ge\xi\ge1$. This contradicts (6).

Consequently $S$ equals the multiplicity for both degrees $a$ and shape $(a^2-|\mu|,\mu)$. Inside the polynomial algebra $\operatorname{Sym}(\operatorname{Sym}^a V)$, multiplication by the $g$th power of a highest vector of weight $(a)$ is injective. It adds $ag$ boxes to the first row, giving at least $S$ copies in the target. $\square$

## 4. The exterior calculation above the threshold

**Proposition 4.** Suppose $D=o(a)$, $q>r$, $Q=o(M)$, $M=o(a^2)$ and
$$
                     \liminf \frac{MQ}{a^3}>\frac29 .                         \tag{7}
$$
Then $T>0$ eventually and $S/T\to0$.

Set
$$
           X=M/a,\quad Y=Q/a,\quad \rho=a/(XY),\qquad
         x=e^{-s/X},\quad u=e^{-t/Y},\quad z=\rho e^w .
$$
Here $X=o(a)$, $X/Y\to\infty$, $Y\to\infty$ by (7), and $n\sim d\sim a$ in both orientations. Pass to any subsequence with $\rho\to\rho_0\in[0,9/2)$. Work on compact boxes in $s,t>0,\ w\in\mathbb R$. Thus $z$ is bounded and $zXY\asymp a$. Unlike in a symmetric outer power, positive $z>1$ is allowed.

**Exceptional letters.** Write $f_\sigma=\dim[\sigma]/|\sigma|!$, using one for the empty partition. On the boxes we have
$$
     J_{d,\eta}^-=f_\gamma f_\eta
             (zH_{d-1})^{|\gamma|}(zH_{d+1})^{|\eta|}
                         \exp E_{d,\eta},\qquad
                |E_{d,\eta}|\lesssim D(D+1)/a .                              \tag{8}
$$
The exponent is analytic on a fixed complex neighborhood and real on the real box. The logarithm of $J^-$ has derivatives of orders one through three bounded by $O(D)$ on a smaller neighborhood. On adding one box to $\eta$ the change in $E$ is $O((D+1)/a)$ for real parameters. Decreasing $d$ by $g$ at fixed exceptional labels changes $\log J^-$ by $O(Dg e^{-c a/X}/X)=o(g)$. The supremum of $|J^-|$ on the phase torus is at most its positive real value times $\exp(O(D(D+1)/a))$.

These are the estimates of [Lemma 3](../ternary-deviations/Deviation.md#3-a-logarithm-for-the-exceptional-rows) with the scaling of [Section 9](../ternary-deviations/Deviation.md#9-when-the-number-of-sites-constrains-the-main-product). We specify why their proofs apply. After expansion of the exceptional exponential each block term gains the sign $(-1)^{k-1}$, which leaves the norm bound unchanged. The ordinary singleton still has positive sign. Even when $z>1$, $|z^k H_{d+j-i}(x^k,u^k)|\le C_0^k zXY$ on a small complex neighborhood with the real $z$ on the right. Indeed $k$ is at most the block size. Both normalizations $zH_{d\pm1}$ have modulus comparable with $a$. This gives exactly the induction on labelled blocks, with $a$ in place of the scale in that lemma. On a deleted diagonal the block numerator is bounded by $C_0^k zY e^{-c a/X}$, giving the same interpolation estimate. No analyticity in an infinite series of powers of $z$ is needed for (8).

**A finite minimum.** Put
$$
           I(z)=\int_0^\infty y\log(1+ze^{-y})\,dy .
$$
Uniformly on the boxes
$$
               \frac1a\log V_d^-=\frac{I(z)}{\rho st}+o(1),\qquad
               \frac{zH_{d\pm1}}a=\frac{e^w}{st}+o(1).                       \tag{9}
$$
For the first limit use the Riemann sum on the quadrant for
$z^{-1}\log(1+z\exp(-s v'-t i'))$, extending continuously to $z=0$. It is bounded by a fixed decaying exponential, and $d/X,d/Y\to\infty$. Integrating along $s v'+t i'=y$ gives the displayed integral. The same argument works through three derivatives in $s,t,w$. In a small complex neighborhood the finitely scaled part has no zeros of the individual factors by compactness, and in the tail the exponential argument has small modulus. The derivatives of $\log V_d^-$ through order three there are $O(a)$ by absolute summation. The second limit follows by the geometric series.

Write $U_T=V_{a-r}^-J_{a-r,\beta^+}^-$, $U_S=V_{b-r}^-J_{b-r,\beta}^-$. At the target minimize
$$
                a(s+t)+\log U_T-b\log z .                                   \tag{10}
$$
After subtracting $\log(f_\gamma f_{\beta^+}a^D)-b\log\rho$ and dividing by $a$, the limiting function on compact boxes is
$$
                   s+t+\frac{I(\rho_0 e^w)}{\rho_0 st}-w .                    \tag{11}
$$
Use $e^w/(st)$ for the fraction when $\rho_0=0$. Minimizing in $s,t$ reduces this to
$$
                      3\big(I(\rho_0 e^w)/\rho_0\big)^{1/3}-w .
$$
This tends to infinity at both ends of the real line. Only the positive end with $\rho_0>0$ needs comment. For $h\to\infty$,
$$
     I(e^h)=\int_0^h y(h-y)\,dy+O(1+h)=h^3/6+O(1+h)
$$
since the error in replacing $\log(1+e^{h-y})$ by $(h-y)_+$ is at most $e^{-|h-y|}$. Thus the coefficient of $w$ at the positive end is $3/(6\rho_0)^{1/3}-1>0$ precisely for $\rho_0<9/2$. This is the second occurrence of the constant in (5).

Hence (11) has compact sublevel sets. The reduced expression bounds $w$ and the original expression then bounds $s,t$ above and away from zero. Take a compact box with boundary values strictly above the minimum. By uniform convergence the minimum of (10) in this box is interior for large indices. Use this point for **both** orientations. Its log derivatives give
$$
     -\partial_s\log U_T=-\partial_t\log U_T=a,\qquad
                         \partial_w\log U_T=b .                               \tag{12}
$$

**Fourier estimates.** Let the phases of $x,u,z$ be $\theta,\phi,\psi\in[-\pi,\pi]$ and put $h=X\theta,\ j=Y\phi$. In either orientation we have
$$
        \frac{|U(ze^{i\psi},xe^{i\theta},ue^{i\phi})|}{U(z,x,u)}
                         \le e^{-c a\min(1,h^2+j^2+\psi^2)} .                 \tag{13}
$$
In the rectangle $X\le v\le2X$, $Y\le i'\le2Y$, each unmarked argument $p=zx^v u^{i'}$ has $p/(1+p)^2\gtrsim z$. Use
$$
    \frac{|1+p e^{i\alpha}|^2}{(1+p)^2}
                     =1-\frac{2p}{(1+p)^2}(1-\cos\alpha)
$$
with $\alpha=\psi+v\theta+i'\phi$. The sum of $1-\cos\alpha$ dominates $cXY\min(1,h^2+j^2+\psi^2)$. For large $|h|$ or $|j|$ use the normalized geometric sums, bounded by $O(1/|h|)$ or $O(1/|j|)$ in the relevant coordinate. On compact sets the normalized sum converges to its integral on $[1,2]^2$, positive off the origin. Near zero use the positive definite quadratic form on affine functions on the rectangle. Multiply by $z$, using $zXY\asymp a$. In the marked factor the first log variation in real phases is imaginary and the second costs $O(D)$ near zero. Away from zero use the supremum estimate after (8). This proves (13).

Since $X/Y\to\infty$, $\Delta(x,u)\asymp1/(XY^2)>0$. Its phase ratio is bounded on $h^2+j^2\le1$, tends to one on bounded $\sqrt a(h,j)$ and costs at most a polynomial in $a$ elsewhere. Three-angle Cauchy extraction of (3) gives
$$
 \begin{aligned}
       T&\asymp \frac{\Delta(x,u)e^{a(s+t)}}{XYa^{3/2}}\,z^{-b}U_T,\\
       S&\lesssim \frac{\Delta(x,u)e^{a(s+t)}}{XYa^{3/2}}\,z^{-a}U_S .
 \end{aligned}                                                              \tag{14}
$$
Indeed (13) gives the upper bounds directly. For the first line, (12) cancels the linear phase. The negative Hessian of the log modulus at zero in the scaled coordinates $\sqrt a(h,j,\psi)$ has eigenvalues bounded above by (8)–(9) and below by (13). On further subsequences of convergence of that Hessian, Taylor expansion gives an integrable Gaussian limit with strictly positive integral. The remainder on bounded scaled coordinates is $O(a^{-1/2})$, and (13) controls the tails. This gives the lower bound by compactness.

**Changing degree and adding letters.** In the unmarked product the change in logarithm when decreasing $d$ by $g$ costs
$O(gzY e^{-c a/X})=o(g)$, since $zY\asymp a/X$. Apply (8) with the degree change and $l$ successive one-box changes. It follows that
$$
          \frac{U_T}{U_S}
            =\frac{f_{\beta^+}}{f_\beta}
                         (z H_{a-r+1})^l e^{o(l)}
                      \ge (c a/D)^l e^{o(l)}
$$
by the branching rule. Since $z$ is bounded above, $l\ge g$ and $D=o(a)$, this estimate with $z^{-g}$ from (14) proves Proposition 4. $\square$

## 5. Proof of Theorem 1 and the shape at equality

On the proposed sequence of failures $r,g\le D=o(a)$ and $\ell(\lambda)=a-o(a)$. The [second-row theorem](../quadratic-second/Second.md#1-result-and-outline) gives $B=o(a^2)$ and the [height bound](../tail-prefix/Prefix.md#2-two-previous-estimates-and-a-short-initial-sum) gives $q\ge(1-o(1))a$. Thus $q>r$ eventually. The area $p$ below row two satisfies $p\le q+ar+D=o(a^2)$, so $A\sim a^2$. The [first-row estimate](../binary-minors/Minors.md#1-the-first-row) and [redistribution](../redistribution/Comparison.md#1-the-proposed-bound) give
$$
                   q\le p<a^{9/5}(\log a)^5,\qquad
                   B\gtrsim a^2/(\log a)^2 .
$$
In particular $M\sim B$, $Q\sim q$ and $Q=o(M)$.

Now $N=a-m\sim a$. By (5), $M=o(a^2)$ forces $Q/a\to\infty$, and then (5) gives $\liminf MQ/a^3\ge2/9$. Proposition 4 rules out any subsequence with $MQ/a^3\ge 2/9+\delta$ for fixed $\delta>0$. Thus $MQ/a^3\to2/9$ and so does $Bq/a^3$. This proves (1). $\square$

**Further conditions.** We have $q=O(a(\log a)^2)$, $q/a\to\infty$ and
$$
     M+\xi Q-F_N(\xi)\ \ge\ a-r+1-c_N(\xi)
        \qquad (1\le\xi\le N-1) .                                           \tag{15}
$$
Indeed the first two facts follow from (1) and the bounds on $B$. The partition condition in Theorem 3 holds eventually because $B+p=o(a^2)$. For the indicated $\xi$, at most $\lceil\xi\rceil\le N-1$ pairs cost strictly less than $\xi$. Use (6). In particular take $\xi=M/Q$. Here $\xi=o(a)$ and $c_N(\xi)=o(a)$, since the rectangle of side counts $\lceil\sqrt{N\xi}\rceil,\lceil\sqrt{N/\xi}\rceil$ contains at least $N$ pairs, each of cost $O(\sqrt{N\xi})$. This forces at least $(1-o(1))a$ of excess at that slope.

The sets of scaled squares in the proof of Lemma 2 must converge in area of symmetric difference to the triangle $x_1+x_2\le3$ in the positive quadrant. In fact $V\to9/2$, so the difference of their integrals of $x_1+x_2$ from the minima at their own areas tends to zero. This difference equals the integral of $|x_1+x_2-\sqrt{2V}|$ over the symmetric difference with the minimizing triangle. Outside any fixed-width strip of the moving line its area tends to zero. The area of the strip in the quadrant can be made uniformly small as its width decreases. This proves the assertion for every choice of the $N$ pairs in Lemma 2.

## 6. Exact equalities with the limiting product

Let $k\ge2$, $t=2^k$, and use **all** pairs in
$$
          E=\{(v,i)\in\mathbb Z_{\ge0}^2:v+ti\le tk\}.
$$
Put $a=|E|$, $M=\sum_E v$, $Q=\sum_E i$. For every $b>a$ take
$$
                 \lambda=(A,M+1,Q+1,1^{a-3}),\qquad |\lambda|=ab .
$$
Then
$$
                    S=T=1,\qquad
                   (M+1)(Q+1)/a^3\ \longrightarrow\ 2/9 .                  \tag{16}
$$
Indeed $a=(k+1)+t k(k+1)/2$, and every pair has total degree at most $tk\le a-1$. The coordinate sums are
$$
        M=\frac12\sum_{j=0}^k tj(tj+1),\qquad
        Q=\sum_{j=0}^k (k-j)(tj+1).
$$
Thus $M\sim t^2 k^3/6$, $Q\sim t k^3/6$, $a\sim tk^2/2$, giving the stated limit. The shape is legal since $M\ge Q$ by these sums and $2M+Q\le 2M+tQ\le 2a(tk)$, with $2tk\le a$ for $k\ge3$. At $k=2$ the sums give $a=15,\ M=46,\ Q=7$, which also suffices.

For the source in (3), $r=1$, $\gamma=\beta=\varnothing$. The minimum cost $F_a(t)=M+tQ$ is achieved by exactly one set of $a$ pairs since the boundary is included in full. The cap is inactive on this set. Every nonconstant term of $\Delta$ costs strictly more than zero, so the coefficient is one.

For the target the only exceptional partition is $\beta^+=(1^g)$. At least $a$ unmarked sites are required. Any use of a contraction factor of positive degree, or any site using two or more deficit letters, would force at least $a+1$ unmarked sites and exceed the minimum. The $a$ unmarked sites are thus exactly $E$ and the $g$ others have $(v,i)=(0,0)$, each with one deficit letter. The degree-$g$ exterior power on these single letters has Schur coefficient one at $(1^g)$. Again only the constant term of $\Delta$ can occur. This proves (16) for every gap, including growing $g=o(a)$ as required to meet the small-deviation hypothesis.

These equalities show that strictness cannot simply be extended to the limiting product. The discrete comparison applies to a band above the lowest cost, but (15) leaves a possible excess of order $a$ or larger. The argument gives no counterexample.
