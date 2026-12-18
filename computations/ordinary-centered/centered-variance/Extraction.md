# Extracting the upper rows with centered lower variance

Local research draft for review, 15 December 2026. Use [Integral](Integral.md) and all its scale and variance hypotheses. We prove a logarithmic estimate sufficient for comparison, retaining the actual critical value. Let
\[
      b_i=\alpha_i+r-i-\mu,\qquad
      f(w)=n\log H(w)-\sum_i b_i w_i/d_i,\qquad
      E=\{w:\sum_{i\le h} w_i=0\}.
\]
With the unperturbed finite real minimum $w_*$ specified below, we obtain
\[
       [s_\lambda]h_n[h_d]>0,\qquad
       \log [s_\lambda]h_n[h_d]=\log J-\log n!+f(w_*)+
                                   O(n^2/B+\log n).                \tag{1}
\]
Constants may depend on the subsequential scale limits. The error is $o(n)$. In particular no comparison of a varying central eigenvalue at different ranks is required if the dimension ratio pays $e^{c n}$ or more.

## 1. Critical points and the minimized weight

By [Integral, Section 1](Integral.md), $f/n-\log B$ tends with fixed derivatives to $\log g$ minus the linear form whose coefficients are $\lim \alpha_i/(n d_i)$. The $-\mu$ shifts contribute $O(1/d_i)$ after dividing by $n$ and tend to zero. The first $h$ coefficients are positive and sum to one. As in [Contour, Section 2](../intermediate-rows/Contour.md) there is a unique limiting critical point in the gauge and all intermediate parameters are strictly negative there. This uses only the strictly convex log Laplace transform of the simplex in its first gauge and the terms $-\log(-w_i)$ for the other parameters. If $h=1$ the first gauge has dimension zero, and if $h=r$ the intermediate list is empty. Use a fixed small ball about the limiting point. The critical point $w_*$ of $f$ in this ball is unique, lies in its interior and tends to its center.

In a slightly larger complex neighborhood use $H_0=H$ and $a_0=\mathcal D(z)/H$, so $|a_0|\le C/D$ and $c_H=1$ in Integral (4). Form the stabilizer logarithms of [Minima](../separate-saddles/Minima.md), with the cutoff there now applied to $v(k)=|k-\mu|/D$. On $v(k)\le 2\epsilon_0$ for sufficiently small fixed $\epsilon_0$, the cap is inactive and
\[
       p_k=H^{-1}e^{-a_0(k-\mu)}h_{d-k}(X)=1+O(v(k)^2)
\]
by (2) of Integral and centering. Hence the cycle weights $u_l(k)=\chi(v(k))h_{d-k}(X^l)/h_{d-k}(X)^l$ have the required bound $C^l B^{1-l}$ by (3) of Integral, with zero used outside the cutoff. The class sum logarithm $L_K$ is analytic of norm $O(\omega)$ with $\omega=n^2/B=o(n)$. Removing two letters changes it by $O(n/B)$ using [Minima, (2)](../separate-saddles/Minima.md).

Write $\rho$ for an isotypic component of the stabilizer on the weight space $V_K$, $\ell_{K,\rho}(w)$ for the scalar of $L_K$ there and $d_{K,\rho}$ for its dimension. On that component define
\[
             W=\exp\left(\min_w(f(w)+\ell_{K,\rho}(w))\right) I,
                        \qquad \mathcal Z=\operatorname{Tr}W ,
\]
minimizing on the chosen closed real ball. By the same Hessian argument the minimizing points differ from $w_*$ by $O(\omega/n)$ and
\[
                   J e^{f(w_*)-C\omega}\le\mathcal Z
                                      \le J e^{f(w_*)+C\omega}.
\]
The reduced operators $W^{ij}$ are defined on the same $V$ by deleting $i,j$ only from the stabilizer groups before minimization. The original and reduced families commute pointwise and jointly across the parameter ball, by centrality on the full and reduced groups. Thus the $O(n/B)$ bound on log differences passes to the minima, by using common eigenvectors. As in [Second](../separate-saddles/Second.md), the reduced operators commute with both transfers and the off-diagonal blocks of the centered $Q^2$ in [Weights](Weights.md). Each such block changes only the two specified contents and commutes with permutations off them. The joint eigenvalue functions of the reduced family are therefore preserved by these maps. This verifies all the hypotheses of Weights for $W$.

## 2. Local amplitudes

Use the notation of [All weights, Section 2](../separate-saddles/All-weights.md) with the new $q_k,g_l$ in Integral (4). In particular $U_{K,\rho}(t)$ is the scalar of the stabilizer sum with fixed factors $q_k(t)$ and moved factors $g_l(k)$, before its trace. Put $y=\sum_j t_j$, $b_i^*=e^{C_2 P v_i}-1$, $v_i=v(K_i)$. Retain $y\le y_0$ for a sufficiently small fixed $y_0$. On this region
\[
  |U_{K,\rho}(t)e^{-\ell_{K,\rho}(w)}|
                  \le C e^{C S_0-c n y}\prod_i(1+C y b_i^*) .     \tag{2}
\]
We justify all changes of scale to the earlier argument. For equal-content groups with $v_i\le\epsilon_0$ and $y b_i^*\le\tau$ (small fixed $\tau$), one has $q_k=p_k-y+O(y b_i^*)$ and $|q_k|\ge1/2$. On factoring out their $q$'s, the change in their total log relative to $L_K$ is at most
$C(n/B)\sum_{\rm ord}(y+y b_i^*)$,
by [the log derivative argument](../separate-saddles/Extraction.md). The product of the fixed factors costs the fixed-site decay times $e^{C S_0}\prod_{\rm ord}(1+C y b_i^*)$ as in that proof.

For every other group the only new costs from Integral (3) and from centering are $e^{C l v_i}$ on a moved cycle of length $l$ and at most $e^{C v_i}$ in the first term of $q_k$. Every site in the cycle has the same $v_i$. When $v_i>\epsilon_0$ use $1+v_i\le C_{\epsilon_0}\min(v_i^2,v_i)$. Otherwise the constant per site is absorbed in $1+C y b_i^*$ since $y b_i^*>\tau$. The absolute permutation sum on these groups of total size $m_0$ and their inverse reference class exponential cost $C^{m_0}e^{C m_0^2/B}$ in addition to these factors. This is again a constant per such site. These estimates give (2), including the missing fixed-site decay there.

The part $y>y_0$ is negligible in the normalization of Integral (4). Indeed for fixed sites of small $v_i$ one has $|q_{K_i}|\le(1-y/2)e^{C v_i^2}(1+C y b_i^*)$. The estimate for arbitrary $v_i$ has $\min(v_i^2,v_i)$ in place of $v_i^2$ by (3) of Integral. Use the ordinary law and [Weights, (3)](Weights.md), extracting the fixed-site decay for profiles with fewer than $n/4$ moved points. On moved sites absorb $e^{C v_i}$ by $e^{C\min(v_i^2,v_i)}$ times a constant per moved site. The loss $e^{o(n)}$ from the profile sum is absorbed by the decay. On the larger supports take the profile tail of Integral, Section 3. This gives $O(J e^{-c n})$.

Consequently in [Extraction, (3)–(4)](../separate-saddles/Extraction.md) use every weight, the new factors, and omit $e^{a_0 r\mu}$ since $m=N\mu$. The integral of the bound (2) times $n!/N!$ is a common amplitude majorant $M_K$. By Weights (3),
\[
             \mathbb E_W[\mathbf1_{\mathcal E} M_K]
                                 \le C\Pr_W(\mathcal E)^{1/3}
\]
for any event, upon integrating $n^r y^{r-1}\exp(-c n y+C n y P/\sqrt n)$. The amplitudes at weights satisfying Weights (4) are bounded and holomorphic, with a uniform strictly positive lower bound on the real ball. For this use $y\le1/n$ in the factored integral for the positive lower bound, positivity throughout $y\le n^{-1/8}$ by the self-adjoint logs, and (2) with the small constant $\eta$ of Weights (4) to pay the rest, exactly as in [Extraction, Section 3](../separate-saddles/Extraction.md).

## 3. Exterior angles

Use [the gauge measure](../intermediate-rows/Fourier.md), fixing physical angle $\varphi_h=0$ by homogeneity and removing the common rotation by the first-block mean. With first-block maximum circular distance $\delta_H$ put $U_0=\max(D\delta_H,\max_{i>h} A_i|\varphi_i|)$ on principal representatives. For $U_0$ bounded, the scaled angles $\theta$ in the gauge are in a compact set. Outside the small ball about zero, $|H(w_*+i\theta)|\le(1-2\eta_0)H(w_*)$ for some $\eta_0>0$ by the nonconstant phases of the limiting simplex and exponential densities of Integral.

Apply (4) of Integral with $H_0=(1-\eta_0)H(w_*)$ and $a_0=0$. Now $|c_H|\le1$ even at a zero of $H$. When $v_i\le\epsilon_0$, $q_{K_i}=c_H(1-y)+O(v_i+y b_i^*)$ by the uniform contour variation estimate. At other sites use the actual rule (3) of Integral. This gives
\[
                  |q_{K_i}|\le(1-y/2)e^{C v_i}(1+C y b_i^*)
\]
by increasing $C$. On moved sites the same $e^{C v_i}$ can be used, in addition to the profile factor. For any fixed $\epsilon>0$,
$C\sum_i v_i\le \epsilon n+C_\epsilon S_0$,
by a quadratic bound below one and the linear truncation above. By Weights (3) in the ordinary law the sum costs at most $e^{\epsilon n+o(n)}J$ after normalization, including all profiles and the simplex polynomial volume factors. The gain $(1-\eta_0)^n$ pays this with exponential decay.

When $U_0$ is larger than a fixed large cutoff, the actual rule at a fixed point of content $k$ has bound
\[
               C B\,e^{C v(k)}/U_0 .                             \tag{3}
\]
For a pair attaining the largest first-block distance use the geometric sum over their exponents at a fixed combined degree. Its cost is $C e^{C v(k)}/\delta_H$, since the first-block powers up to degree $d-k$ are bounded by $e^{C(1+v(k))}$. The remaining first-block choices cost $C D^{h-2}(1+v(k))^{h-2}$ and the other letters sum geometrically. When an intermediate letter attains the maximum, pair it with letter $h$ instead. Now the geometric sum costs $C e^{C v(k)}/|\varphi_i|$ with remaining choices bounded by $C D^{h-1}(1+v(k))^{h-1}\prod_{j>h,j\ne i} A_j$. The two bounds prove (3), including $h=1$ when only the second type of pair is available and $h=r$ when only the first is needed.

Expand the signed lower alphabet by first taking the subtracted part out, as in Integral, Section 3. The dimension and variation costs are $e^{C n}J$, and the subtracted factors and divisions by the twist cost at most $e^{C n P/D}=e^{o(n)}$. Use (3) on all fixed sites with the centered cost on all sites covered by Weights, Section 3. For fewer than $n/4$ moved sites take the large angle cutoff sufficiently large to pay the fixed $e^{C n}$ loss. For larger supports the profile tail in Integral suffices. This gives the required exponential estimate at all exterior angles.

## 4. Local integration and positive extraction

We can now apply [All weights, Section 3](../separate-saddles/All-weights.md) and [Extraction, Sections 4–5](../separate-saddles/Extraction.md). We spell out what is needed from those arguments. For each stabilizer component translate the local contour by its real minimum displacement, of size $O(\omega/n)=o(1)$, using the boundary integral on a fixed small sphere. The boundary loss after extracting $e^{f(w_*)}$ is $e^{-c n}$ times the amplitude bound. The total of these bounds times component dimensions is at most $e^{-f(w_*)+C\omega}\mathcal Z\,\mathbb E_W M_K$. Thus the translation error is negligible. At the new points the exceptional weights in Weights (4) contribute $O_L(n^{-L}\mathcal Z)$ for every $L$ before common normalization, by Section 2 above.

For the remaining weights the same Taylor expansion with scale $\sqrt n$ applies to $\log H+\ell_{K,\rho}/n$. This has uniformly positive real Hessian on real directions in a small neighborhood in $E$. The analytic Gaussian error alternates at ties of limiting parameters in the same group. Dividing by those parameter differences gives a relative $O(n^{-1/2})$ error in the scaled alternant by [the analytic division argument](../row-scales/Integration.md). The alternants at the shifted and original centers have positive bounded ratios by [Minima, Section 4](../separate-saddles/Minima.md). In fact at a tie $(w_i-w_j)\asymp(\alpha_i-\alpha_j+j-i)/(n d_i)$ as before, and between groups the scaled differences have positive limits. All measure factors and alternants are bounded below by inverse powers of $n$ since $1\ll d_i\le C n$ and $r$ is fixed. In particular the retained real leading coefficients have the same sign. Restoring the measure and summing gives
\[
        [s_\lambda]h_n[h_d]\asymp
              \frac{\mathcal Z}{n!}D^{-(h-1)}
                \prod_{i>h} A_i^{-1} n^{-(r-1)/2}
                           \Delta(e^{w_{*,i}/d_i}).
\]
Together with Section 1 this proves (1).

