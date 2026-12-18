# Extracting the lower partition before computing the count

Use [the theorem notation](Theorem.md). Let $l=1$ or $2$, $F\ge a$ or $F=\infty$. Write $W_X=\prod_i(1-X_i)$ and $D_X=\prod_{i<j}(1-X_j/X_i)$. The variables of the smaller partition are $Z$. Define
\[
 \begin{aligned}
 P_{l,F}(z,X)&=\prod_{l\le|\alpha|\le F}(1-zX^\alpha)^{-1},\\
 A_i^{l,F}(X)&=\sum_{l-i\le|\alpha|\le F-i}X^\alpha
                           \quad(i\ge1),\\
 \mathcal H_{l,F}(z,X,Z)
    &=\prod_j(1-Z_j)\prod_{i,j}(1-Z_j/X_i)
       \exp\left(\sum_{i,h\ge1}
               \frac{z^h}{h} A_i^{l,F}(X^h) h_i(Z^h)\right),\\
 M_{l,F}&=[s_\sigma(Z)]\mathcal H_{l,F}/D_\sigma,\qquad
 D_\sigma=f^\sigma/p!,\qquad Q_{l,F}=P_{l,F}M_{l,F}.
 \end{aligned}
\]
Here $f^\sigma$ counts standard tableaux, and the $A_i$ sum over nonnegative multi-indices. The marked factor $M$ **includes** its count powers. The empty smaller label gives $M=1$. The coefficient of $s_{(\rho,\sigma)}$ in $W(U) h_j[\sum_{i=l}^F h_i(U)]$ is exactly
\[
       D_\sigma [z^jX^\rho]\,D_X W_X Q_{l,F}(z,X).                  \tag{1}
\]
This follows from the ordinary Weyl formula by separating the cross factors and taking the log of the site product on terms involving $Z$.

## 1. Regularity after extraction

Use $x_i=\exp(-w_i/R_i)$ with $w_i$ in a compact subset of $(0,\infty)$ and count radius $z=e^{-\xi}$ in a compact subinterval of $(0,1]$. On fixed small complex neighborhoods in the variables $\log z,-w_i$ we have
\[
 |A_i^{l,F}(X^h)|\le C N,\qquad |A_1^{l,F}(X)|\asymp N
\]
for terms of degree $ih\le p$ and also for $i=h=1$. This is geometric summation using $\prod R_i\asymp N$ and $a/R\to\infty$. The lower bound uses first derivative estimates about the real values. Only the marked factor is asserted regular in a full fixed count neighborhood.

By [the disjoint subsets proof](../disjoint-cycles/Subsets.md) with no blue labels, after extracting the linear normalization $z A_1^{l,F}$, the activities of size $j\ge2$ have norm at most $j!C^j N^{1-j}$ and the remaining ones of size one cost $O(1/N)$. The proof there gives
\[
      M_{l,F}=(z A_1^{l,F})^p e^{J},\qquad
        |J|\le C p^2/N,\qquad |\log(M_{l,F}/N^p)|\le C p.          \tag{2}
\]
The holomorphic logs have real values at real parameters. All fixed positive-order derivatives of $\log M_{l,F}$ are $O(p)$ on a smaller neighborhood by Cauchy. On the full torus the modulus divided by the real value is $\le\exp(C p^2/N)$ by [the real-normalizer estimate](../disjoint-cycles/Bounds.md). These facts still hold on sufficiently small real extensions to $z>1$ for the marked factor.

We record three stability estimates. They apply also to the real values at the centers of the specified tori.

* Omitting the two prefactors, adding or deleting the sites consisting of one letter of $Z$, or multiplying the small series by $\prod_j(1-vZ_j)^{-1}$ for a bounded $v$ changes $\log M$ by $O(p/N)$. Indeed before scaling these log changes have power sum coefficients bounded by $C^j$ in degree $j$, with bounded total norm up to the same exponential constant. After scaling, interpolate the corresponding activities. At singleton degree the change is $O(1/N)$, at larger degrees at most $j!C^j N^{-j}$. To see the stated sharper bound for singletons, first include their change $\Delta=O(1)$ in the linear normalization $z A_1$. This costs $O(p/N)$ in the logarithm of its power. All remaining normalized activities, including any old degree-one correction, change by $1/N$ times their usual bounds with enlarged constants. The interpolation estimate in Subsets costs $O(p^2/N^2)$.
* If $H/\log N\to\infty$, extending the cap from $a$ to infinity costs $o(1)$ in the log of both $M$ and the pure product at the real point. In the marked factors, $a-i\ge a/2$ eventually since $p=o(N)$ and $N=O(a)$. Reserving half the decay bounds each omitted sum by $C N e^{-cH}$ also on a small complex chart. The normalized change thus gains $e^{-cH}$, and the interpolation bound applies with that factor. The pure tail is $O(N e^{-cH})$.
* When $B=O(\log N)$ the first scale is unique, with $R_i=O(B)$ for $i>1$ by the product bound. Put $u=w_1$, $L_q=\min(q,R)$. On the torus at the real radii the sum of moduli of pure arguments added when $a$ becomes $a+q$ is
\[
                         O(L_q B e^{-uH}).                         \tag{3}
\]
In fact at total degree $m$ fix the first index, taking out $e^{-u m/R}$. The remaining series sums geometrically at $x_i/x_1$ for $i>1$, giving $O(B)$. For $A_i^{l,F}(X^h)$ the same layer argument costs $C L_q B e^{-uH}e^{u i/R}$, using moduli to the first power. The extra factor is absorbed by $C^{ih}$. On the part of the torus within the fixed complex chart, the nonzero normalizers are of order $N$. The normalized activities gain a factor $L_q B e^{-uH}/N$ in their difference. By interpolation and the linear normalization the log of $M_{l,a+q}/M_{l,a}$ is bounded in modulus there by $C(p/N)L_q B e^{-uH}$. This argument uses the actual modulus $x_1$ on that torus, retaining the constant in the exponent.

## 2. Spatial parameters

Write $Q=Q_{l,a}$. For real $0\le\xi\le C_0$ solve the spatial equations
\[
          \partial_{\log X_i}\log Q(z,x)=\rho_i
\]
where $\rho$ differs from $\mu$ by $O(a)$ in any set of coordinates comparable to $\mu_1$ or equals $\mu$, always with $\rho_i\asymp\mu_i$. Thus $\rho_i/(N R_i)$ stays bounded above and away from zero. The solution has $w_i\asymp1$, depends smoothly on the parameters and has spatial Hessian in $-w$ between positive multiples of $N I$. These assertions hold uniformly on subsequences, choosing limits of the meshes and the normalized slopes. All constants can be taken uniform over compact positive ranges of the latter by subsequences.

Here is a proof. Use the product measure $\nu$ in [Target, Section 1](../large-leading-rows/Target.md) with no simplex coordinates, spatial scales $R_i$ and limiting meshes $1/R_i$. Let $\chi=\lim\prod R_i/N$. The limiting log objective in $w$ after division by $N$ and removal of the constant $p\log N/N$ is
\[
 \chi\int -\log(1-z e^{-w\cdot t})\,d\nu(t)
                     +\sum_i w_i\lim\rho_i/(N R_i).
\]
The origin has measure zero because $R\to\infty$. At $z=1$ the logarithm there is integrable. Indeed for $0<h\le1$ there are $O(Nh)$ nonzero modes with $\sum\alpha_i/R_i\le h$. For $h<1/R$ there are none, and otherwise one bounds the first coordinate by $O(Rh)$ choices and the others by $O(\prod_{i>1}R_i)$. Dyadic summation controls the logarithm and spatial derivatives up to any fixed order, since each spatial derivative supplies a scaled exponent. Exponential tails control large coordinates. These estimates prove convergence with spatial derivatives, also for varying $z$ up to one. The omitted cap and the missing singletons when $l=2$ do not change these limits. Formula (2) contributes $o(1)$ after normalization.

The objective is coercive in positive $w$ by the linear penalties at infinity and infinite mass in any direction where $w_i\to0$ while the others stay bounded. Its Hessian is positive definite by spanning. Minimization on a small ball around the unique limiting solution gives the finite critical point, locally unique by the same Hessian bound. Compactness in the count parameter and the implicit function theorem give a continuous smooth branch. The exact log radii are ordered for decreasing slopes by symmetry and strict convexity. Indeed a violation can occur only on comparable scales, where the segment to the transposed point stays in a compact spatial parameter region with positive Hessian. Comparable top slopes with ratio tending to one have prices $w_i/R_i$ in ratio tending to one by symmetry of the limiting continuous directions.

## 3. Count variance and a local coefficient

Let $g=\partial_{\log z}\log Q$ at the spatial point and put
\[
 d_\alpha=\sum_i w_i\alpha_i/R_i,\qquad
 v_\alpha=\frac{z e^{-d_\alpha}}{(1-z e^{-d_\alpha})^2},
             \qquad D^2=\sum_{l\le|\alpha|\le a}v_\alpha .
\]
Uniformly for $0\le\xi\le C_0$,
\[
  cN\le D^2\le C\left(N\log N+\frac R{\xi+1/R}\right),\qquad
                   \sum_\alpha v_\alpha d_\alpha\le C(N+R\log R). \tag{4}
\]
For $0<h\le1$ with $h\gtrsim1/R$, the number of nonzero modes of cost at most $h$ is at most $C(Rh+Nh^2)$. Indeed use the axis separately. For points with another positive coordinate sum over a choice of that coordinate, gaining a factor $h$ there as well as on the first coordinate. Thus the non-axis count is $O(Nh^2)$. Sum dyadic intervals using $v_\alpha\le C(\xi+d_\alpha)^{-2}$ at small costs and use exponential decay elsewhere. On the axis sum the inverse squares directly. This proves (4). The mean $g$ is bounded below by a positive multiple of $N$ at any fixed compact range of $\xi$ by a box of order $N$ sites, and for $\xi$ a large fixed constant its limiting ratio to $N$ can be made arbitrarily small after solving the spatial equations. For the latter assertion compare the limiting objective at any fixed small positive $w$ and let $z\downarrow0$, then let all those $w_i$ decrease to zero. The minimizing value tends to zero, and the mean integral is bounded by the pressure divided by $1-z$.

In coordinates scaled by $D^{-1}$ on the log count and $N^{-1/2}$ on $-w$, the full Hessian has spectrum in $[c,C]$. A rectangular box of order $N$ modes with coordinates between zero and $\max(1,\lfloor\delta R_i\rfloor)$, taking the first coordinate in an interval between two positive multiples of $R$, gives an unscaled lower bound $cN I$ by affine spanning. To get the scaled lower bound when $D/\sqrt N$ diverges, note that the full pure form controls the spatial part by this box and controls the count part by subtracting the spatial part with the triangle inequality in weighted square norm. The upper bound is by (4) and the spatial bound. The marked perturbation has normalized norm $O(p/N)=o(1)$. In particular at fixed spatial slopes $-dg/d\xi\asymp D^2$ by the Schur complement.


## 4. Gaussian inversion when $\xi R\to\infty$

For positive $\xi$ with $\xi R\to\infty$, take integral spatial slopes $\rho$ as in Section 2 and count $j=g+o(D)$ integral. We claim
\[
 [z^j X^\rho]D_X W_X Q
     \ \sim\ Q(z,x_*) z^{-j}x_*^{-\rho}\,\mathcal A/D,
                 \qquad N^{-C}\le\mathcal A\le N^C .               \tag{5}
\]
Here $z$ on the right denotes the real radius, $x_*$ the radii after averaging close log prices, and $\mathcal A>0$ includes the spatial alternating factors. In (5) one may replace the averaged radii in the real objective by the original ones at cost $e^{O(1)}$. The same integral with absolute values **after** the within-group symmetrization is bounded by a fixed multiple of the positive right hand side. If the integrand is multiplied by a symmetric factor bounded on the central chart and uniformly $1+o(1)$ on compact scaled sets, the same equivalent holds provided the integral off that chart is negligible.

Use count phase $\phi=y/D$ and spatial phases $\psi_i=h_i/(R_i\sqrt N)$ with all original phases in $[-\pi,\pi]$. We justify the limit and domination explicitly. For the pure centered variables, third spatial absolute moments sum to $O(N^{-1/2})$ after scaling as in the spatial estimates above. The scaled count third moments sum to $O((D\min(1,\xi))^{-1})=o(1)$. Indeed if $\xi\to0$, the axis alone gives $D^2\gtrsim R/\xi$ by terms with index comparable to $R\xi\to\infty$. The estimate follows from the geometric third moment bound $C y_0/(1-y_0)^3$ at argument $y_0$. Comparison with the normals of the same covariances gives a Gaussian approximation on compact sets. Use the exact linear term for $\log M$ and its $O(p)$ derivatives for the rest. Thus the covariance may be taken to be the scaled Hessian of the full log.

The rectangular box in Section 3 gives modulus decay
\[
 \exp\{-c N\min(1,\phi^2+\|h\|^2/N)\}
\]
for the pure normalized product by the consecutive block argument of [Target, Section 5](../large-leading-rows/Target.md). For the count use also pairs $\alpha,2\alpha$ of nonzero modes with $l\le|\alpha|$, $d_\alpha\le C_1$ for sufficiently large fixed $C_1$. Both modes lie under the cap eventually. Their variances are comparable and the list has bounded overlap. It carries a fixed fraction of $D^2$ by exponential tails and the lower bound $D^2\gtrsim N$. At least one of the two phases $\phi+\alpha\cdot\psi,\phi+2\alpha\cdot\psi$ has circular distance at least $|\phi|/3$ by subtraction. Using the geometric modulus and concavity of $\log(1+x)$, the resulting upper bound is
\[
             (1+c\phi^2/\xi^2)^{-c' D^2\xi^2}.                     \tag{6}
\]
Indeed each variance is bounded by $C/\xi^2$ and the negative log modulus is at least a constant times the sum of $\log(1+c v_\alpha\phi^2)$ on the indicated list. Since $D\xi\to\infty$, (6) gives integrable tails in $y$ against every fixed polynomial. On a fixed small chart the marked factor contributes at most $\exp(C p(\phi^2+\|h\|^2/N))$ by reality of the log derivatives. It is absorbed by half the box bound. Off the chart the global $\exp(O(p^2/N))$ costs $e^{o(N)}$ against exponential decay. This proves uniform integrability with all required polynomial weights.

For the spatial alternation group indices with bounded $\min(R_i,R_j)\sqrt N\,|\log x_i-\log x_j|$ and average log radii within each group on subsequences, exactly as in [the shifted saddle](../disjoint-cycles/Saddle.md). The scales in each group are comparable. The change in the log objective with slopes subtracted is $O(1)$ by the Hessian bound. The spatial mean changes are $O(R_i\sqrt N)$, with invariant part $O(R_i)$, by symmetry and the spatial third derivatives. The count mean changes by $o(D)$ as well. In fact the first variation vanishes by symmetry, and two scaled spatial derivatives of the count before normalization are bounded by $C(N+R\log R+p)$ by the same dyadic estimate as in (4). The displacement is $O(1/\sqrt N)$ in each scaled spatial parameter $-w_i$. Thus the mean error is $O(1+\log R)=o(D)$. The bound (4) and comparability of variances persist after averaging since every positive cost changes by a relative $O(1/\sqrt N)$.

Now apply [the alternating determinant calculation](../exterior-boundary/Extraction.md), Sections 2–3. Its phases here have no shear. Use the scaled full Hessian as precision and the Jacobian $D^{-1}N^{-d/2}\prod R_i^{-1}$. The within-group difference vectors project the scaled spatial phases onto the sum-zero spaces with bounded right inverses, and are independent across groups under this Gaussian by permutation symmetry. The determinant quotient has polynomial bounds and positive Gaussian expectation also at vanishing gaps after division. Each $1-X_i$ divided by its real value tends to one on compact scaled sets and has polynomial bounds. The resulting factor with $D^{-1}$ taken out is $\mathcal A$ in (5), bounded between powers of $N$ by integer Weyl shifts and the separated outside pairs. This proves all assertions about (5).

