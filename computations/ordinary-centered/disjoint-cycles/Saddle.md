# Moving the critical point after extracting the smaller labels

Use the notation of [Bounds](Bounds.md) and the exact coefficient (5) of [Subsets](Subsets.md). The target integrand without $D$ is $Q=\mathcal P_f M_T$. The signed factor $M_T$ has positive real value near the initial point. Its log derivatives can be too large to discard in the linear term of Fourier inversion.

## 1. A real stationary point

In the coordinates (1) of Bounds form
\[
       \Psi=\log Q-n\log z-\sum_i\mu_i\log X_i .
\]
At zero the part without $\log M_T$ has gradient zero and Hessian between $\kappa N I$ and $C N I$. This is the covariance in [Phases, (4)](../exterior-boundary/Phases.md) for I and the [dilute estimate](../many-changes/Integral.md) for II.

The pure log has third derivatives $O(N)$ on a fixed smaller complex polydisc. Here are details because the count radius can vary exponentially across the disc. In I write $t=w\cdot\alpha-\tau$ and
\[
          C_\alpha=(t,1,(\alpha_i/R_i)_{i>1}).
\]
The mode log is $\log(1+\exp(-t+C_\alpha\cdot h))$. Since $\|C_\alpha\|\le C(1+|t|)$, choose the disc so the perturbation has modulus at most $(1+|t|)/8$. For $|t|\le2$ the mode stays away from the zeros, and for $|t|>2$ one can subtract the affine exponent on the positive log-odds side. The third derivatives are bounded by $C(1+|t|)^3 e^{-|t|/2}$. The interval estimate in [Tilt, Section 2](../exterior-boundary/Tilt.md) sums this to $O(N)$, since each interval of unit length at distance $j$ has $O(N(1+j)^{d-1})$ modes. In II each argument on the disc has modulus at most $C(a/P)\exp(-\kappa\sum\alpha_i/R_i)$. Multiplication by any fixed power of $1+\sum\alpha_i/R_i$ still gives a sum $O(a)$. This works for both signs.

By Bounds, the new gradient at zero has size $O(m)$ and the perturbation of the Hessian and third derivatives is $O(m)=o(N)$. On a fixed small real ball the Hessian of $\Psi$ is thus between positive multiples of $N I$. Minimize on a closed ball of radius $C_1 m/N$. For fixed sufficiently large $C_1$ the outward derivative is positive at the boundary by the gradient bound and the lower Hessian bound. The interior minimizer satisfies the full slope equations. Denote the new center by $(\tau_*,-w_*)$. It retains the scale and separation estimates of Bounds. In (1) of Bounds replace $(\tau,w)$ by this center, with $T_*=\tau_*$ in I and $T_*=0$ in II. The linear change to the original coordinates and its inverse have bounded norms. Indeed $w_{*1}/w_1=1-s_*$ and $w_{*i}=(1-s_*)w_i-y_{*i}/R_i$ for $i>1$, with $\tau_*=(1-s_*)\tau+y_{*0}$ in I.

For clarity about changes of coordinates, any log displacement with count component $O(\delta)$ and spatial components $O(\delta/R_i)$ has size $O(\delta)$ in (1). Solve for its first parameter using $w_1 R_1\asymp L$ and use $|T_0|=O(L)$. The same rule holds at the new center.

The new prices are nondecreasing. If $i<j$ violate the order, $w_i\le w_j$ initially implies $0<w_{*i}-w_{*j}=O((m/N)/\min(R_i,R_j))$. Their scales must be comparable by $w_{*i}R_i\asymp L$. Thus swapping the two spatial log coordinates stays in the small real ball of strict convexity, by the preceding rule. The gradient of $\log Q$ in the original log variables is $(n,\mu)$ and is permuted by this swap, since $Q$ is symmetric in $X$. Strict monotonicity of this gradient along the swap would imply $(\mu_i-\mu_j)(w_{*j}-w_{*i})>0$, a contradiction.

## 2. Averaging and the Gaussian estimate

Take subsequences on which $\min(R_i,R_j)\sqrt N\,|w_{*i}-w_{*j}|$ has an extended limit for every pair. Group indices for which it stays bounded, as in [Phases, Section 3](../exterior-boundary/Phases.md). Scales in a group are comparable, the groups are consecutive, and we use the arithmetic means $\bar w,\bar\mu$ within each group. Put $x_i=e^{-\bar w_i}$. The displacement from the averaged center to the exact stationary center is $O(1/\sqrt N)$ in (1) by the coordinate rule. The shear at the averaged point is again boundedly equivalent to the original one.

Write $H$ for the linear map (1) at $(\tau_*,-\bar w)$, omitting the constant part. In these coordinates let $\Sigma$ be the Hessian of $\log Q$ at the averaged point divided by $N$. We have $\kappa' I\le\Sigma\le C'I$. For $r_g=\max_{i\in g}R_i$,
\[
  \mu_i-\bar\mu_i=O(r_g\sqrt N),\qquad
  H^{\mathsf T}\big(\nabla\log Q(\tau_*,-\bar w)-(n,\bar\mu)\big)=O(1).       \tag{1}
\]
The gradient here is in the original log variables. For the first claim, test the gradient change on a spatial unit vector divided by $R_i$, which has bounded coordinates by the rule above. The Hessian bound gives $O(\sqrt N)$ and the averaged point has equal partial derivatives within each group. For the second claim project test directions $H v$ with $\|v\|\le1$ onto their group averages. They still have bounded coordinates by the rule, since the shear term is constant within groups. The difference of the two points sums to zero in each group and has count component zero. Its pairing with the Hessian applied to any invariant direction vanishes at the averaged point by symmetry. Taylor expansion of the gradient now costs $O(N(1/\sqrt N)^2)=O(1)$. Projection of the gradient at the exact center gives $(n,\bar\mu)$, proving (1).

Use angular coordinates $(\phi_0,\phi)=H v/\sqrt N$ on the fundamental domain of [Phases, (2)](../exterior-boundary/Phases.md), replacing $\tau$ there by $T_*$. With $z=e^{\tau_*+i\phi_0}$, $X_i=x_i e^{i\phi_i}$ put
\[
 U(v)=\frac{Q(z,X)}{Q(e^{\tau_*},x)}\,e^{-i(n\phi_0+\bar\mu\cdot\phi)} .
\]
Uniformly on compact sets $U(v)=\exp(-v^{\mathsf T}\Sigma v/2)+o(1)$ by (1) and the third derivative bound. Moreover on $\|v\|\le\delta\sqrt N$ for small fixed $\delta$ we have
\[
                    |U(v)|\le e^{-\kappa''\|v\|^2}.
\]
This follows from Taylor expansion of the real part since the linear term is imaginary.

Outside that ball the pure product divided by its real value is bounded by $e^{-\kappa_\delta N}$. The block proof in [Phases, Section 2](../exterior-boundary/Phases.md) uses only $w_i\asymp L/R_i$, $R/L\to\infty$ and the margin $\tau-\max w_i\gtrsim L$ for unbounded $L$ in I, all of which persist here. The box proof in [the dilute estimate](../many-changes/Integral.md) uses only comparability in II. The multiplier bound (4) of Bounds costs $\exp(O(m^2/B))=\exp(o(N))$. The domain has polynomial diameter and volume in $a$ and $N\gtrsim\sqrt a$. This proves uniform integrable tails against all fixed polynomial weights. We have used no interpretation of the signed coefficient as a probability.


## 3. The alternating extraction

Use [Extraction, formula (1)](../exterior-boundary/Extraction.md) with the replacements just made. For precision, define
\[
\begin{aligned}
 J_0&=\bar w_1 N^{-(d+1)/2}\prod_{i>1}R_i^{-1},\\
 \mathcal K&=
 \frac{Q(e^{\tau_*},x)\,e^{-n\tau_*+\mu\cdot\bar w}\,J_0 D_{\rm out}(x)}
      {(2\pi)^{(d+1)/2}\sqrt{\det\Sigma}}
 \prod_{g:\ k_g\ge2}
 \frac{\Delta(t_g)V_g^{H_g}}{(r_g\sqrt N)^{H_g}}
                         \exp(-V_g\|t_g\|^2/2).
\end{aligned}                                                       \tag{2}
\]
Here $D_{\rm out}$ omits the within-group pairs in $D$. For a group of size $k_g$, number its rows locally by $j$, let $H_g=\binom{k_g}2$, and take the entries of $t_g$ to be
\[
      \frac{\mu_i-\bar\mu_i+(k_g+1-2j)/2}{r_g\sqrt N}.
\]
They are bounded by (1) and strictly decreasing. Write $\Delta(t)=\prod_{i<j}(t_i-t_j)$. Under the Gaussian of precision $\Sigma$ in $v$, let $V_g$ be the scalar covariance on the sum-zero space of $Y_g=r_g\sqrt N(\phi_i-\operatorname{avg}_g\phi)_{i\in g}$. Symmetry of the Hessian under independent group permutations in original log coordinates gives this scalar form and independence across groups. The map to each sum-zero space has uniformly bounded norm and a bounded right inverse, since the common shear cancels and the pivot coordinate, when present, may be set to zero. Thus $V_g\asymp1$.

As in Sections 2–3 of Extraction, first average the torus integral over permutations within each group. The factors other than the internal Weyl factors and $X^{-\mu}$ are invariant. After removal of the group mean phase and division by $\Delta(t_g)/(r_g\sqrt N)^{H_g}$, the internal factor is polynomially bounded in $\|v\|$ on the whole domain. On compact sets it differs by $o(1)$ from
\[
      \frac{\mathrm i^{H_g}\Delta(Y_g)}{k_g!}
           \frac{\det[\exp(-\mathrm i Y_{g,i} t_{g,j})]}{\Delta(t_g)}.
\]
The analytic division bound there is uniform down to zero gaps. Also $D_{\rm out}(X)/D_{\rm out}(x)$ is polynomially bounded and tends to one on compact sets. The Gaussian expectation of the displayed factor is $V_g^{H_g}e^{-V_g\|t_g\|^2/2}$ by differentiation of the Gaussian transform. These positive quantities are uniformly separated from zero. By the estimates on $U$, restoring the Jacobian and the Fourier normalization gives
\[
                         T\sim D_\sigma D_\eta\,\mathcal K.          \tag{3}
\]

For $S$ use exactly the same radii and symmetrization. The extra phase $e^{-iq(c-1)\phi_0}$ has modulus one. On $\|v\|\le\delta\sqrt N$ use (3), (5) of [Bounds](Bounds.md) as multipliers of the target integrand. On the complement use (3) at the real point and (4) for $M_S$, times the extra layers and the normalized pure target product. The pure decay again absorbs $\exp(O(m^2/B))$, leaving the same explicit comparison factors. With $G$ as in Bounds, this proves
\[
 S\le C D_\sigma D_\beta\,\mathcal K
      e^{-q(c-1)\tau_*}(C/G)^{qc}
      \exp\left[o(q)+C qc\,m/B\right].                             \tag{4}
\]
In particular the estimate does not divide by a complex marked coefficient on the far part of the torus.

