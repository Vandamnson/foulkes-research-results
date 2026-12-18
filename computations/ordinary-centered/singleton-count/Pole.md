# Separating the first singleton when the count is close to or below the cutoff

Assume $B=O(\log N)$, $B\to\infty$ and $g_0-a\le C R$ in [Count](Count.md). Here $R=N/B$. All estimates below are at a shifted spatial objective, so they also cover $a/R$ large compared to $\sqrt N$. Write $Q=Q_{1,a}$.

## 1. Shift and normalization

Use the spatial solution at count radius one for
\[
                        \rho=\mu-a\mathbf e_1 .
\]
It is permitted by $\liminf\mu_1/a>1$ and $R_i=O(B)$ for $i>1$. Average close spatial log prices as in [Integral, Section 4](Integral.md), denoting the resulting radii by $x$. The first coordinate is separated. Set
\[
 x_1=e^{-u/R},\quad \zeta=x_1^{-1},\quad
 g=\partial_{\log z}\log Q(1,x),\qquad
 Q^\circ(z,X)=(1-zX_1)Q(z,X),\qquad
 g^\circ=\partial_{\log z}\log Q^\circ(\zeta,x).
\]
Always cancel the indicated factor before evaluating at $\zeta$. All remaining pure modes have ratios strictly less than one there, since the other directions have prices at least $c/B$.

We need the following estimates.
\[
 \begin{aligned}
       g&\le a+O(R),\qquad
       |g^\circ-g|=O(R),\qquad |g|+|g^\circ|=O(R\log N),\\
       Q^\circ(\zeta,x)/Q(1,x)
                           &\ge c R^{-1} e^{u g/R-C_1},\\
       \frac{u g}{R} &\ge\log R+c_2 B,\qquad
                          N e^{-uH}=o(1).                          \tag{1}
 \end{aligned}
\]
For the first assertion the spatial tilt has changed from that for $\mu$ by $O(H/N+1/\sqrt N)$ in scaled spatial parameters, by the spatial Hessian bound and averaging. The mixed count-spatial derivatives are $O(N+R\log R+p)=O(R\log N)$ by (4) of Integral. When $H=O(\log N)$ this changes the count by $o(R)$. When $H/\log N\to\infty$, the mean bound $O(R\log N)=o(a)$ is already sufficient.

Deleting the first mode at $z=1$ loses $O(R)$ in the derivative and multiplies the value by $1-x_1\asymp1/R$. For $\log z$ between zero and $u/R$ the second count derivative of $\log Q^\circ$ is $O(R^2)$ by the proof of (4) of Integral. Indeed all remaining costs after subtracting $\log z$ stay comparable to their original values, since a pure first-axis mode now starts at index two. This proves the next derivative and value bounds by integration, using (2) of Integral for the marked factor. The third line of (1) follows from [Count, (1)](Count.md) at $\xi=0$ and $g\le a+O(R)$, since $N/R=B$ and $B e^{-c_2B}\to0$. In particular the total cost of all cap layers is small in this range.

Denote by $\mathcal A_0$ the positive spatial factor in [the alternating Gaussian extraction](../disjoint-cycles/Saddle.md), (2), using just the $d$ spatial phases $\psi_i=h_i/(R_i\sqrt N)$ and the Hessian of $\log Q(1,x)$ in $-w_i$ divided by $N$. More explicitly remove the real objective, use the Jacobian $N^{-d/2}\prod_i R_i^{-1}$ and Fourier power $(2\pi)^{-d/2}$, and take $D_X W_X$ as the spatial factor with the groups just defined. Use the entries of $\rho$ for the slopes. All group differences are identical for $\rho,\mu$ and their shifts in the first coordinate. Thus $\mathcal A_0$ is between fixed powers of $N$ and the same division of internal determinants applies throughout.

## 2. Local estimate with the first mode removed

We give the details to deal with a nonnormal count law and with the signed smaller coefficient. Put $Q'=Q^\circ$, $z_0=\zeta$, $g'=g^\circ$, or $Q'=Q$, $z_0=1$, $g'=g$. At integer $j\ge0$ and any integer shift $k$ in the first spatial exponent the following bound holds with a small fixed $\delta>0$:
\[
 \begin{split}
 &\left|[z^j X^{\mu-k\mathbf e_1}]D_XW_X Q'\right|\\
 &\quad\le C\,Q'(z_0,x) z_0^{-j}x^{-\mu}x_1^k
             \frac{\mathcal A_0}{R}\exp(-\delta |j-g'|/R).         \tag{2}
 \end{split}
\]
Pass to $u\to u_\infty>0$. For bounded $|j-g'|/R$ and $|k-a|=o(R\sqrt N)$ there is the local formula with sign
\[
 [z^j X^{\mu-k\mathbf e_1}]D_X W_X Q'
    = Q'(z_0,x) z_0^{-j} x^{-\mu} x_1^k
       \frac{\mathcal A_0}{R}
           \left(f_\infty((j-g')/R)+o(1)\right).                   \tag{3}
\]
Here $f_\infty$ is the continuous probability density of the mean-square convergent random sum
\[
                  \sum_{n\ge1}\frac{E_n-1}{u_\infty n},
\]
where the $E_n$ are independent unit-mean exponential variables. Its distribution function is positive at every finite argument. Indeed a sufficiently long fixed partial sum has arbitrarily negative values with positive probability by divergence of the harmonic series, and its independent remainder has bounded variance tending to zero.

To justify (2)–(3), take count phase $\phi=y/R$. For either $Q'$, the first-axis geometric modes have ratios $e^{-u n/R}$ with $1\le n\le a$ or $1\le n\le a-1$ under the respective indexing. At each fixed index the centered count divided by $R$ converges to the indicated exponential term, by the geometric tail. The variance of the scaled tail beyond index $J$ is $O(1/J)$ by the inverse square bound, and a fixed initial list contributes $o(1)$ in spatial variance after scaling. Off the axis the total count variance is $O(N\log N)=o(R^2)$ by the dyadic bound in Integral. Consequently the count limit is independent of the spatial Gaussian. One can first discard the count fluctuation off a fixed initial list in mean square and the spatial fluctuation on that list, then let $J\to\infty$. The signed log contributes its linear term and $o(1)$ in the quadratic and higher terms by (2) of Integral.

The spatial means and Hessian required for this argument have the same normalized limits as for $Q(1,x)$ after averaging. Indeed omitting one mode costs $O(1)$ in scaled spatial derivatives through order two. Changing $\log z$ by $O(1/R)$ in the allowed range costs $O((N+R\log R+p)/R)=O(\log N)$ in these derivatives. The bound follows by inserting one count derivative in the spatial moment sums of Integral, since each of the one or two spatial derivatives cancels one power of the small-cost singularity. Thus the residual invariant spatial slopes are $o(\sqrt N)$ in the $-w$ coordinates and the Hessian change is $o(N)$. The only extra slope is the first-axis displacement $k-a$, negligible on compact sets under the hypothesis of (3) and always a phase of modulus one for (2).

The box bound of Integral gives Gaussian spatial decay on the central chart and exponential decay off the chart. For the count direction use as many disjoint pairs of first-axis modes of actual indices $l,2l$ as needed, with $l\ge2$ fixed. Their variances are comparable to $R^2$, also at $z_0e^{\pm\delta/R}$ when $\delta$ is sufficiently small. The phase-pair proof of (6) there gives decay $(1+c_J y^2)^{-J}$ for any fixed $J$ by taking enough pairs. The marked modulus on the chart is absorbed by the box bound since $p=o(N)$. The full-torus bound suffices off the chart. This gives dominated Fourier inversion, including uniformity on compact count displacements and existence of the continuous density. Symmetrize only inside the spatial groups as in Integral. The first axis is a singleton group, so its removed factor and slope never enter internal determinants. Integration gives (3). For (2) take the shifted radius $z_0e^{\pm\delta/R}$ with sign chosen according to $j-g'$. The change of log objective after the linear term is $O(1)$ by the $O(R^2)$ count variance bound, and the absolute symmetrized integral gives (2).


## 3. Comparing the two increments

For $a<n\le a+\min(q,\lfloor R\rfloor)$ expand $(1-zX_1)^{-1}$ in $K_n$ from [Theorem, (2)](Theorem.md). In (2)–(3) above for $Q^\circ$ take $0\le j\le n$ and $k=n-j$. Then
\[
                         \zeta^{-j}x_1^{n-j}=x_1^n .
\]
If $|j-g^\circ|/R$ is bounded, $|k-a|=O(R\log N)=o(R\sqrt N)$ by (1). Summing (3) first on such windows and using (2) to discard both tails gives
\[
 K_n=D_\sigma Q^\circ(\zeta,x) x^{-\mu} x_1^n\mathcal A_0
   \left(\int_{-\infty}^{(n-g^\circ)/R} f_\infty(t)\,dt+o(1)\right).
\]
The lower cutoff $j=0$ moves to minus infinity in scaled centered units by (1). The formula is uniform in these $n$, by the integrable tails and uniform convergence on bounded intervals. The upper endpoint is bounded below by (1), so the parenthesis is bounded away from zero. Since the remaining increments $K_n$ are nonnegative, writing
\[
                  \mathcal E=D_\sigma Q(1,x)x^{-\mu}\mathcal A_0 ,
\]
we obtain
\[
           T-M_{a,a}\ \ge\
          c_3\,\mathcal E\,\min(q,R)R^{-1} e^{-uH+ug/R}.            \tag{4}
\]

For the source difference use [Theorem, (2)](Theorem.md) and expand the empty-mode factor $(1-z)^{-1}$. This gives the sum over $0\le j\le a$ of the differences of the nonempty coefficients at caps $b,a$, with the same $D_\sigma$ and spatial slopes $\mu$. For each summand apply the proof of (2) above to $Q_{1,b}-Q$ at $z_0=1$, $k=0$, using the shifted count radii as there. We claim that the absolute bound gains the factor
\[
                            C\min(q,R) B e^{-uH}.                  \tag{5}
\]
On the near chart divide by $Q$ and use the last cap estimate in Section 1 of [Integral](Integral.md). All estimates there apply also at $z_0 e^{\pm\delta/R}$, since the new pure layers have uniformly small arguments and the count modulus stays bounded. The log ratio is at most (5) in modulus, and (5) tends to zero by (1). Off the near chart bound both products separately by $e^{-cN}$ times their real normalization after the marked estimates. The real values at the two caps differ by a factor tending to one. To preserve (5) even when $H$ is of order $N$, use the following absolute difference estimate on the entire torus.

For the pure products take out the original product and use (3) of Integral on its extra layers, retaining (5). For the marked difference divide the small variables on both sides by the same real normalizer at cap $a$. In the disjoint family expansion of [Subsets](../disjoint-cycles/Subsets.md) the two unused-label factors have modulus at most $1+C d_0$ and differ by $O(d_0)$, where $d_0=\min(q,R)B e^{-uH}/N$. For used subsets the norm differences gain $d_0$ by the layer estimate of Integral, including at zeros of the complex normalizer. Telescoping each family and summing norms bounds the normalized difference by
\[
      C d_0(p+p^2/N)\exp(Cp d_0+C p^2/N).
\]
Indeed one may distinguish an unused label or one used subset on which to take the difference and sum all other subsets by the unrestricted exponential majorant. The real scalar costs at most $e^{O(p^2/N)}$ on division. Thus the difference estimate retains (5) times $e^{o(N)}$ and polynomial factors, which are absorbed by the pure off-chart decay. This argument also applies with bounded $B$ whenever (5) is bounded rather than tending to zero, since the extra pure product minus one then still costs a constant times (5).

Summing the exponential tails of (2) over $j$ gives
\[
                 S-M_{a,a}\le C\mathcal E\min(q,R) B e^{-uH}.
\]
Divide by (4). The ratio of the source increment to the target increment is at most $C B R e^{-ug/R}\le C' B e^{-c_2 B}\to0$. This proves the strict comparison. The argument compares the increments themselves and does not require the full multiplicities to be separated by a fixed relative amount.

