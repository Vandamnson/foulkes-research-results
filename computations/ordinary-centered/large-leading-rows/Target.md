# The target with one or more rows of positive limiting area

Use [the theorem notation](Theorem.md). Let $\Lambda_i=\lambda_{i+1}-c$ for $0\le i\le d$, including the first row, and put $R_i=\max(1,\Lambda_i/b)$ for $i\ge1$. Let $\sigma,\beta$ be the positive changes and reversed deficits below these rows, $\eta=(c^q,\beta)$ omitting zeros. Write $p=|\sigma|$, $e=|\beta|$, $u=|\eta|=qc+e$, $m=p+u=o(b)$, $f=a-c$, $n=b-m$. We have $c=o(a)$, since on any subsequence with $q\gtrsim b$ necessarily $c=0$ eventually, and otherwise $b\sim a$. Thus $f\sim a$, $n\sim b$. Throughout, $\epsilon=(-1)^c$.

## 1. Limiting parameters

Pass to subsequences with fixed sign and limits of the following data. Let $k$ count the positive limits of $\Lambda_i/(ab)$. Their sum is one by $|\Lambda|=bf-p+u$. Use
\[
 A_i=a\ (0\le i< k),\qquad A_i=R_i=o(a)\ (k\le i\le d),\qquad
 H=\prod_{i=1}^d A_i\asymp P,\qquad s_b=b/H\to s<\infty .
\]
Thus $b=O(a^d)$. Let $v_i=\lim\Lambda_i/(b A_i)>0$ and $h_i=\lim 1/A_i$ for $i\ge k$. For $1\le i<k$ put $v_i=\lim\Lambda_i/(ab)$. In coordinates $t_1,\ldots,t_d$ use the product measure $\nu$ of

* ordinary Lebesgue measure on $\{t_i\ge0,\ \sum_{1\le i<k}t_i\le1\}$, a unit mass for $k=1$,
* Lebesgue measure on $[0,\infty)$ when $i\ge k$ and $h_i=0$, or $h_i$ times counting measure on $h_i\mathbb N$ when $h_i>0$.

Use log variables $\theta,\kappa_i$ for the count and remaining main rows, with the first row fixed at log radius zero. Define
\[
     L_\epsilon(x)=-\epsilon\log(1-\epsilon x),\qquad
     \Psi(\theta,\kappa)=
        \int s^{-1} L_\epsilon(s\exp(\theta+\kappa\cdot t))\,d\nu(t).
\]
At $s=0$ interpret the integrand as $\exp(\theta+\kappa\cdot t)$. An **interior solution** means
\[
   \nabla\Psi=(1,v_1,\ldots,v_d),\quad
   \kappa_i<0\ (i\ge k),\quad
   s\exp(\theta+\max(0,\kappa_1,\ldots,\kappa_{k-1}))<1
                 \ \text{if }\epsilon=1.                            \tag{1}
\]
The Hessian is positive definite since the supporting points affinely span. At $s=0$ there is always such a solution. The independent non-simplex means vary through $(0,\infty)$ as each tilt rises from $-\infty$ to zero. For the simplex, tilt a uniform measure to the vector of limiting fractions, including the missing first fraction. This vector is interior. Indeed the log Laplace integral minus the prescribed linear form grows to infinity on every unbounded sequence of tilts with the first parameter fixed at zero. After taking a limiting unit direction, a fixed positive-measure region has projection strictly above the prescribed value. Minimization solves the tilt, and $\theta$ fixes the mass.

At $s>0$, $k=2$, $\epsilon=1$ and bounded $b/a$, (1) is automatic as well. All secondary meshes are then positive since $H\asymp b$ implies $\prod_{i\ge2}A_i=O(1)$. In the two simplex endpoints use log arguments $u_0=\log s+\theta$, $u_1=u_0+\kappa_1$. Minimize the pressure minus
\[
           (1-v_1)u_0+v_1u_1+\sum_{i\ge2}v_i\kappa_i
\]
on the closed negative orthant of the $u$'s and secondary $\kappa$'s. A minimum exists by nonnegativity, the positive linear penalties and lower semicontinuity. A secondary parameter equal to zero makes the pressure infinite by the infinite measure in that direction. When all secondary meshes are positive, the origin in them has positive mass, so either endpoint at zero gives an infinite inward gain in the pressure per unit decrease of that endpoint, from the integral of the reciprocal distance near it. With both endpoints zero the pressure itself is infinite on that slice. Thus both are strictly negative when the meshes are positive.

For clarity, the automatic interior assertion in the preceding paragraph is used **only when $b/a$ stays bounded**. Then $H\asymp b$ and $k=2$ imply $\prod_{i\ge2}A_i=O(1)$, so every such mesh is positive. With a vanishing secondary mesh we require (1) separately.

## 2. Tilting the unmarked product

Use $W=(1,X_1,\ldots,X_d)$ and
\[
 z=s_b e^\theta,\qquad X_i=e^{\kappa_i/A_i},\qquad
 \mathcal P_f(z,X)=\prod_{|\alpha|\le f}(1-\epsilon z X^\alpha)^{-\epsilon}.
\]
In a fixed neighborhood of a solution (1), $b^{-1}\log\mathcal P_f$ and its derivatives through any fixed order converge to $\Psi$ and its corresponding derivatives. To see this normalize the sum over modes by $H$ and use mesh $1/A_i$ in each spatial coordinate. On bounded boxes the available simplex tends to the stated simplex since all other $A_i=o(a)$ and $f/a\to1$. For a bounded $A_i$ sum over the integer index before taking the limit. The tails of all derivatives are bounded by products of exponentials times fixed polynomials in the secondary coordinates. The simplex coordinates stay bounded. The strict geometric constraint in (1) keeps all denominators bounded away from zero, and for the exterior sign the logs have analytic branches on a smaller complex neighborhood. Indeed for bounded scaled coordinates the arguments are close to the positive real axis, while for large ones they are uniformly small. When $s=0$ use the expansion at zero. These bounds also give uniform $O(b)$ third derivatives before division by $b$.

Consequently one may tilt the pure product to $(n,\Lambda_1,\ldots,\Lambda_d)$ in the original log variables. In the scaled variables these slopes divided by $b$ tend to $(1,v)$. The limiting Hessian is positive definite, so minimization of the finite log objective on any sufficiently small closed ball about (1) gives an interior critical point converging to it. The prices $-\log X_i$ are nondecreasing and nonnegative in the limit on the simplex scale. For this last statement one can pair simplex coordinates, including $t_0=1-\sum_{1\le i<k}t_i$, by permutation in (1). Larger prescribed fractions cannot correspond to smaller log tilts. Exact finite ordering after marking is proved below.


## 3. Inserting the smaller rows

Use the exact identity (5) of [Subsets](../disjoint-cycles/Subsets.md). For the target $Q=\mathcal P_f M_T$ with $M_T=M^f_{\sigma,\eta}$. The spatial Weyl product is
\[
                    D(W)=\prod_{0\le i<j\le d}(1-W_j/W_i).
\]
There is a useful homogeneous version. Allow $W_0$ to vary, replace all $E_j$ in the unnormalized site expansion by $h_j(W)$, and replace $1+p_\ell(X^{\pm1})$ by $p_\ell(W^{\pm1})$. Use the product over modes of exact degree $f$ on $W$ in $\mathcal P_f$. Then $Q$ is symmetric in all of $W$, and under
\[
                 W\mapsto tW,\qquad z\mapsto t^{-f}z
\]
it scales by $t^{fm-p+u}$. Indeed every term with $j$ marked sites before division by $z^m$ has spatial degree $fj-p+u$, including the cross factors. Thus $Q z^{-n} W^{-\Lambda}$ is invariant. For the source the statement holds with its own $F,n,\xi$ and unchanged $\Lambda$. This permits symmetrizing the full Haar integral before fixing $W_0=1$. In log coordinates the objective descends to the quotient by the direction $(-f,1,\ldots,1)$, and at a stationary point in the chart $W_0=1$ all the homogeneous slopes agree with the prescribed ones.

We detail the changes to [the marked coefficient bounds](../disjoint-cycles/Bounds.md). In a fixed small complex neighborhood of (1) in scaled variables,
\[
 |E_{f\pm1}(X)|\asymp H,\qquad
             |E_{f-i+j}(X^\ell)|\le C^\ell H                       \tag{2}
\]
for terms required in the target with $i+j\le m$, $\ell\ge1$. The first estimate follows by the same Riemann sums with positive limit at the center, and bounded derivatives. For the second, if $b=O(a)$ then $m=o(a)$, so $f-i+j\le2a$. If $b/a\to\infty$, then $c=0$ and $j=0$ for the requested coefficients. A negative cap contributes zero. The $k-1$ simplex variables cost $C^\ell a^{k-1}$ in total, while the other variables cost at most $C\prod_{i\ge k}A_i$ by geometric summation.

In the normalized construction a site term of degree $l=\ell(i+j)\ge2$ costs at most
\[
               l! C^l H^{1-l}|z|^{\ell-l}\le l! C_1^l b^{1-l}
\]
in algebra norm, after increasing constants for the number of choices. This uses $|z|\asymp b/H=O(1)$. The prefactors cost at most $l! C^l b^{-l}$ since $|X_i|^{-1}=O(1)$. The same argument as [Subsets, Section 3](../disjoint-cycles/Subsets.md) gives positive real scalars and a holomorphic log bounded by $O(m^2/b)$. In particular $\log(M_T/H^m)$ is $O(m)$ on a fixed small neighborhood with the real determination. Its fixed positive order derivatives are $O(m)$ on a smaller one. On full tori at nearby real radii, division by $M_T$ at the real point costs at most $\exp(O(m^2/b))$ in modulus by the real-normalizer proof of [Bounds, (4)](../disjoint-cycles/Bounds.md). These estimates have the natural empty interpretation at $m=0$.

## 4. The stationary point and ties

Add $\log M_T$ to the pure objective. The full scaled Hessian remains between positive multiples of $b I$ on a small real ball and the third derivatives are $O(b)$ on a small complex neighborhood. Thus there is an exact stationary point displaced by $O(m/b)$ from the pure one, by minimization on a ball of a sufficiently large constant times that radius. At $m=0$ use the pure point itself.

In the chart $W_0=1$, the log radii $\omega_i=\log W_i$ are nonincreasing including $\omega_0=0$. First, any asymptotic reversal within $i,j\ge k$ would have comparable $A_i,A_j$ since $\kappa_i,\kappa_j$ have strictly negative limits. Between a simplex and a secondary axis there is eventually strict order. For comparable secondary scales or two simplex indices the limiting ordered property follows by pairing in the pure product at its stationary point. More precisely that product has equal count and the prescribed spatial slopes except possibly the first, where the homogeneous pure slope is $nf-\sum_{i>0}\Lambda_i=\Lambda_0-fm+p-u$. Thus among the nonfirst indices the pure log radii are ordered exactly by transposition. Among the simplex indices the limiting order, including zero, follows also from (1).

It follows that a reversal in the full solution could occur only with comparable scales and a log difference $o(1/A_i)$, including a tie in limiting simplex tilts if index zero occurs. Swap the two homogeneous spatial coordinates and restore $W_0=1$. This changes the scaled variables by $o(1)$, since restoring the chart when zero was swapped shifts the count log by $f$ times an $o(1/a)$ amount. The Hessian of $\log Q$ is strictly positive on the quotient near this point. Its gradient in homogeneous logs swaps by symmetry. Pairing the gradient difference with the displacement gives twice $(\omega_i-\omega_j)(\Lambda_i-\Lambda_j)$, which would be nonpositive under reversal, a contradiction.

Group all indices $0,\ldots,d$ by bounded $\min(A_i,A_j)\sqrt b\,|\omega_i-\omega_j|$ on subsequences with extended limits. The groups have comparable scales and are consecutive. Replace each group by its arithmetic mean in homogeneous spatial logs, leaving the count log fixed in that representative. Then restore $W_0=1$ using the homogeneous change above. Write $\bar z,\bar X$ for the resulting real radii. All scaled displacements are $O(1/\sqrt b)$, and $\bar z/s_b\to e^\theta$, $A_i\log\bar X_i\to\kappa_i$.

Use the count phase $\phi$ and the spatial phases $\phi_i$ with $\phi_0=0$ and
\[
                \phi=y/\sqrt b,\qquad \phi_i=y_i/(A_i\sqrt b)
                        \quad(1\le i\le d).
\]
Write $\Sigma$ for the Hessian of $\log Q$ in scaled variables at the averaged center divided by $b$. The estimates (1) of [the shifted saddle](../disjoint-cycles/Saddle.md) hold here with $b$ in place of $N$ and the group mean slopes including $\Lambda_0$. Indeed permutations in a group act by bounded linear maps on the scaled quotient coordinates. When the first coordinate is moved, restoration shifts the scaled count by $O(f/a)$ times the spatial displacement in scaled coordinates, and $A_i\le a$. The displacement to the exact center has group average zero on the quotient. The invariant part of the gradient change therefore has zero linear term by symmetry, and Taylor's bound gives $O(1)$ for that part. The full gradient change is $O(\sqrt b)$ in scaled coordinates. For the first spatial slope one can test on the homogeneous spatial unit vector divided by $a$ before projecting to the quotient. This gives the same bound $O(a\sqrt b)$ in the original coordinates. Hence the group differences are $O(\max_{i\in g}A_i\sqrt b)$, as required.


## 5. Inversion

On the angular box $|\phi|,|\phi_i|\le\pi$, the pure product divided by its real value is bounded in modulus by
\[
                \exp(-\delta\min(b,y^2+\textstyle\sum_i y_i^2))
\]
for a fixed $\delta>0$. Indeed take the rectangular block $0\le\alpha_i\le\max(1,\lfloor\delta_0 A_i\rfloor)$ with sufficiently small $\delta_0>0$. It lies under the cap for large $a$, contains $\asymp H$ modes and their arguments are comparable to $s_b$. In either sign, the negative log modulus after normalization dominates a fixed multiple of $s_b$ times the sum of squared phase chords on the block, by the one-mode formulas in [Phases](../exterior-boundary/Phases.md) and [Integral](../many-changes/Integral.md). Applying the consecutive block estimate of Phases in each coordinate gives control of $\min(1,y_i^2/b)$ by the mean squared chord. Removing these spatial phases by the triangle inequality gives the count estimate too, since $\alpha_i/A_i$ is bounded on the block. On the complement of a small fixed ball in the unscaled chart the loss $e^{O(m^2/b)}$ from the marked factor is negligible against this decay. Near zero Taylor expansion of $\log Q$ gives a Gaussian bound on the full normalized transform and the Gaussian approximation on compact scaled sets, with the residual phase tending to one for the averaged slopes as proved in Section 4.

The extraction is consequently (2)–(3) of [the shifted saddle](../disjoint-cycles/Saddle.md) with the following substitutions. Use $b$ for $N$, $A_i$ for $R_i$, the groups and phases just defined, and
\[
    J_0=b^{-(d+1)/2}/H,\qquad
    \mathcal E=Q(\bar z,\bar X)\bar z^{-n}\bar X^{-(\Lambda_1,\ldots,\Lambda_d)} .
\]
Use $\mathcal E$ for the real integrand there and $D(W)$ from Section 3 for the Weyl product. The first row participates in its group like every other row. To verify this point, symmetrize **before** setting its phase to zero, using the homogeneous integrand. The internal determinant is unchanged by a common phase after removing the group mean slope. Its difference variables are
\[
           r_g\sqrt b\,(\phi_i-\operatorname{avg}_g\phi),
                    \qquad r_g=\max_{i\in g}A_i .
\]
They have bounded right inverses onto their sum-zero spaces even when the first phase is fixed at zero. The Gaussian is invariant under the induced group action on the quotient by invariance of the Hessian, so the independence and scalar covariance argument applies unchanged. The outside factors divided by their real values have polynomial bounds in the scaled phases and tend to one on compact sets by the separation defining the groups. Use [the determinant division and transform](../exterior-boundary/Extraction.md) to conclude
\[
             T\sim D_\sigma D_\eta\,\mathcal E\,\mathcal A,\qquad
                       b^{-C}\le \mathcal A\le b^C,                  \tag{3}
\]
where $\mathcal A$ is exactly the factor following the real integrand in (2) of the shifted saddle with the stated substitutions. In particular it is positive. The powers of $b$ follow from $a\le b$, $H\le a^d$ and integer row gaps after the Weyl shift. The integral with absolute values **after** symmetrization is bounded by a fixed multiple of the right hand side.

In comparisons with a different site degree $F$ we symmetrize that integral in its own homogeneous variables, then restore its own chart $W_0=1$ and compare on the common angular box. The internal determinants and the spatial mean phases coincide because $\Lambda$ is identical. There is no requirement that the two count phases transform identically under a permutation moving the first row.

