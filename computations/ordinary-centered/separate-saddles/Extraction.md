# Extracting the upper character with separate critical points

Local research draft, 15 December 2026. Under the assumptions (1) of [Minima](Minima.md), with the notation there, we claim
\[
        [s_{(\alpha,\beta)}] h_n[h_d]\ \asymp\
               \frac{\mathcal Z}{n!}
             D^{-(h-1)}\prod_{i>h}A_i^{-1}
                n^{-(r-1)/2}\Delta(e^{w_{*,i}/d_i})>0.             \tag{1}
\]
In particular $B/n$ can tend to infinity arbitrarily slowly. The estimate is along subsequences with the limiting upper ratios and scale groupings as in [Contour](../intermediate-rows/Contour.md). All constants may depend on those limits.

## 1. The local integral and absolute errors

Use $R(X)=[s_\beta(Y)]\prod_{i,j}(1-Y_j/X_i)h_n[h_d(X,Y)]$ and
$\mathcal F(w)=n!R(X)/(H^n\prod X_i^\mu)$. The [signed integral formula (4)](../signed-integral/Integral.md) holds with error $O(J e^{-c n})$ in $\mathcal F$ at complex tilts near the limiting tilt, $J=\dim V$. Here are the changes of estimates for $\omega=o(n)$.

* The profile sum of [Lower, (9)](../intermediate-rows/Lower.md) costs $e^{O(1+\omega)}=e^{o(n)}$. The tail at $f\ge n/4$ moved letters is $e^{-c n\log(B/n)}$. Indeed insert $x^f$ with $x=(B/n)^{1/4}$. The tilted log majorant is $O(x^2 n^2/B)=o(n)$ since $x n/B\to0$. This tail pays every fixed $e^{C n}$.
* The single cap errors in Integral, Section 4 still cost $e^{-c n}$ after summing profiles by $\beta_1=O(n)$ and [the linear concentration estimate](../linear-tails/Weights.md). The high Taylor degrees on either side are bounded as there since $P=o(\sqrt n)$. Alternatively keep the cap in each fixed rule by [Cap, Section 1](../tilted-weights/Cap.md) with the preceding profile bounds.
* All angles outside a fixed small ball in the scaled gauge have exponentially small contribution relative to $J e^{f(w_*)}$ before polynomial losses and division by $n!$. This follows from [the exterior estimates](../intermediate-rows/Fourier.md), including the $h=1,2$ cases of [Extension](../volume-gain/Extension.md). The compact exterior pays $e^{o(n)}$ profiles by its fixed exponential decay after choosing the allowed small loss. On the large-angle portion the revised large-support tail still pays $e^{C n}$ and all smaller supports use the separated-pair estimate there.

In the local formula put $v_i=|K_i-\mu|/n$, $y=\sum_j t_j$ and $b_i^*=e^{C_2 P v_i}-1$ as in [Transfer](Transfer.md), with $C_2$ sufficiently large. Retain only
\[
           \mathcal H=\{\max_i v_i\le\epsilon_0,\ 
                                     \sum_i v_i^2\le L_0\},\qquad
                         0\le y\le y_0,                            \tag{2}
\]
for fixed $L_0$ sufficiently large and $\epsilon_0,y_0$ sufficiently small. Use the same $\epsilon_0$ as in Minima (3). The cost is $O(J e^{-c n})$. In fact the dimension-law probability of violating the content bounds is $e^{-c n}$ by [Trace, Section 2](../signed-integral/Trace.md), using a fixed cutoff $\epsilon_0$ there. For $y\ge y_0$ retain half the exponential decay in $n y$ in that proof. All absolute subset estimates there apply by $P=o(\sqrt n)$ and pay the profile factor above. The omitted weight share of $\mathcal Z$ is also exponentially small since $\omega=o(n)$, by Minima (4).

## 2. Separating the exponential

For $K\in\mathcal H$, let
\[
      U_K(t)=\sum_{\pi\in S_K}\pi
            \prod_{i:\pi i=i} q_{K_i}(t)
                     \prod_{c:|c|\ge2}g_{|c|}(k_c)
\]
be the central group algebra element of the signed integral. All factors here use the original rules on the retained weights. Write $U_{K,\rho}$ for its scalar on a stabilizer component. With $\ell_{K,\rho}$ as in Minima define the analytic amplitude
\[
       A_{K,\rho}(w)=\frac{n!}{N!} e^{a_0 r\mu}
                   \int_{y\le y_0} U_{K,\rho}(t)
                                            e^{-\ell_{K,\rho}(w)}dt. \tag{3}
\]
The domain lies in the nonnegative simplex of the $r$ variables. Thus on the complex neighborhood
\[
       \mathcal F(w)=\sum_{K\in\mathcal H,\rho} d_{K,\rho}
             e^{\ell_{K,\rho}(w)} A_{K,\rho}(w)+O(J e^{-c n}).     \tag{4}
\]
All amplitudes are holomorphic and invariant under permutations within an upper scale group, by the joint permutation of subtracted letters and their simplex variables.

There is a common bound on this neighborhood
\[
   |U_{K,\rho}(t)e^{-\ell_{K,\rho}}|
        \le C e^{-c n y}\prod_i(1+C y b_i^*) .                     \tag{5}
\]
Here is a proof that also controls small or zero $q$ factors. Call a group ordinary if $y b_i^*\le\tau$ there, with $\tau$ small and fixed. The remaining groups are exceptional. On ordinary groups
\[
        q_{K_i}=p_{K_i}-y+O(y b_i^*),\qquad
        p_{K_i}=1+O(v_i^2),\qquad |q_{K_i}|\ge1/2.
\]
The constant in the first error can be taken one by enlarging $C_2$. The product of ordinary $q$'s has modulus at most $C e^{-(N-m_0)y}\prod_{\rm ord}(1+C y b_i^*)$ by (2), where $m_0$ counts exceptional coordinates. After extracting the $q$'s one has the class sums on ordinary groups with cycle weights $g_l(k)/q_k^l$. By interpolating the denominator from $p_k$ to $q_k$, all intermediate values have modulus at least $1/2$ by the smallness conditions. The derivative bound of [Minima, (2)](Minima.md) shows that the total norm of the change of log relative to $L_K$ on these groups is at most
\[
                   C(n/B)\sum_{\rm ord}(y+y b_i^*) .
\]
Indeed a group of size $j$ costs $C(j^2/B)(y+y b_i^*)$, as the cycle derivative is bounded by $C^l B^{1-l}(y+y b_i^*)$. Thus the ordinary log change costs at most $e^{o(n)y}\prod_{\rm ord}(1+C' y b_i^*)$ in modulus.

On exceptional groups directly sum absolute permutation coefficients as in [Relative, Section 2](../tilted-weights/Relative.md), obtaining $C^{m_0} e^{C m_0^2/B}\prod_{\rm exc}(1+y b_i^*)$. Their inverse reference exponential costs at most $e^{C m_0^2/B}$ by Minima (2). Multiplying by $e^{m_0 y}$ from the missing fixed decay costs at most another constant per exceptional coordinate since $m_0/B=o(1)$. These constants enter the product in (5) using $y b_i^*>\tau$. On ordinary groups a fixed power of $1+C y b_i^*$ is bounded by $1+C' y b_i^*$ by the opposite inequality. This proves (5).

## 3. Bounds after summing and the real lower estimate

Call a retained weight good if
\[
                    \max_i b_i^*\le n^{1/32},\qquad
                              \sum_i b_i^*\le\eta n                \tag{6}
\]
for small fixed $\eta>0$. Write $\mathcal E$ for the other retained weights. From [Transfer, (5)](Transfer.md) applied to $W$ of Minima, $\Pr_W(\mathcal E)=O_L(n^{-L})$ for every fixed $L$. More precisely if $M_K$ is the integral of the bound in (5) multiplied by $C' n^r$ to cover the factors in (3), then
\[
    \sup_{\rho,w}|A_{K,\rho}(w)|\le M_K,\qquad
    \mathbb E_W[\mathbf1_{\mathcal E} M_K]=O_L(n^{-L}).             \tag{7}
\]
Indeed use the product estimate with the event $\mathcal E$ and integrate $y^{r-1}e^{-c n y+C n y P/\sqrt n}$ on $[0,y_0]$. The factor $n^r$ cancels. For any individual weight satisfying (2) the bound $M_K\le e^{o(n)}$ also holds uniformly. To see it, use $\prod(1+C y b_i^*)\le \exp(C'P\sum v_i)$, since $1+C(e^x-1)\le e^{\max(C,1)x}$ for $x\ge0$, and $\sum v_i\le\sqrt{N L_0}$.

On each good weight (5) is at most $C e^{-c n y/2}$ by choosing $\eta$ small. Thus $M_K=O(1)$, and for real parameters $A_{K,\rho}(w)\ge c'>0$ uniformly for large $n$. Indeed at $y\le n^{-1/8}$ all groups are ordinary, all $q$ are positive, and the class sums after factoring are exponentials of self-adjoint central logarithms. At $y\le1/n$ the product of $q$'s is bounded below by $e^{-O(1)}$ using (2) and (6), and the change of logarithm in Section 2 is $O(n/B)$. The volume $n^{-r}/r!$ therefore gives a positive constant lower bound in (3). For $y>n^{-1/8}$ the bound on the integral in absolute value tends to zero. This proves the real assertion.

## 4. Moving the local Fourier integral

Use the gauge and measure of [the separated Fourier integral](../intermediate-rows/Fourier.md). Fix a sufficiently small radius $\rho_0>0$. In unscaled imaginary displacement $\theta$ of $w$ in this gauge, the local integral of one summand, apart from the constant measure, $d_{K,\rho}$ and $1/n!$, is
\[
       \int_{\|\theta\|\le\rho_0}
              e^{F_{K,\rho}(w_*+i\theta)}
                  A_{K,\rho}(w_*+i\theta)\,
                  \Delta(e^{(w_{*,i}+i\theta_i)/d_i})\,d\theta.     \tag{8}
\]
The error in (4) on this ball is exponentially negligible because $\operatorname{Re}f(w_*+i\theta)\le f(w_*)-c n\|\theta\|^2$ there and $\mathcal Z\ge J e^{f(w_*)-C\omega}$. Recall $w_*$ is the critical point of the unperturbed $f$.

In (8) replace $w_*$ by $w_{K,\rho}$, the minimizer of $F_{K,\rho}$. This is a local contour translation inside the holomorphic neighborhood. For a direct bound, differentiate (8) along the segment of real centers and use the Cauchy–Riemann equations to express the result as a boundary integral on the sphere. Throughout the translation the change of real center is $O(\omega/n)=o(1)$, so on that sphere the real part of the exponent is at most $f(w_*)-c' n$ by the uniform Hessian bound, $\rho_0$ fixed, and $\ell=O(\omega)$. The amplitudes are bounded by $e^{o(n)}$ by Section 3. Since the sum of the component dimensions is at most $J$, the combined translation error is exponentially negligible. This step requires no periodic extension of a fractional power.

After translation the real exponential is exactly the corresponding eigenvalue of $W$. For each exceptional weight the integral in modulus is at most this eigenvalue times $C M_K$, by the negative quadratic decay of the real part on the translated ball. Summing shows that the cost of these weights is $O_L(\mathcal Z n^{-L})$ for every $L$ by (7). This pays all polynomial losses including division by the alternant.

## 5. Good weights and tied rows

On a good summand put $G=(\log H)+\ell_{K,\rho}/n$ and $Q(w)=\Delta(e^{w_i/d_i})\prod_{i<j}d_j$. All fixed derivatives of $G$ after subtracting $\log B$, and of $A_{K,\rho}$ and $Q$, are uniformly bounded on a smaller complex neighborhood. The real part of $G''|_E$ is uniformly positive on real directions. Integrate after writing $\theta=u/\sqrt n$ at the new center $w=w_{K,\rho}$, factoring out the exponential in (4) of Minima. The linear term cancellation is exact by the critical equation. The region $\|u\|>n^{1/16}$ in the ball is negligible by Gaussian decay. On the remaining ball continue the following expression in $w$:
\[
 \int_{\|u\|\le n^{1/16}}
 e^{n(G(w+i u/\sqrt n)-G(w)-i\langle\nabla_E G(w),u/\sqrt n\rangle)}
 A_{K,\rho}(w+i u/\sqrt n)Q(w+i u/\sqrt n)\,du .
\]
The uniform Taylor estimate gives
\[
           (2\pi)^{(r-1)/2}
              \frac{A_{K,\rho}(w)Q(w)}{\sqrt{\det(G''(w)|_E)}}
                                  +O(n^{-1/2}).
\]
Indeed the cubic error is $O(\|u\|^3/\sqrt n)$ and the amplitude change is $O(\|u\|/\sqrt n)$, both integrable against the Gaussian majorant. The alternating error division of [Integration](../row-scales/Integration.md) applies on a fixed smaller ball invariant under exchanges of coordinates with equal limiting tilt in the same group. Both $G$ and the amplitude are symmetric there and the gauge is invariant under those exchanges. Thus the error divided by the product of the tied parameter differences is still $O(n^{-1/2})$. By [Minima, Section 4](Minima.md) at the new real point this gives $O(n^{-1/2} Q(w_{K,\rho}))$ and the original alternants at the two centers have bounded positive ratio.

The leading terms are real positive with uniform lower and upper bounds after removing $Q(w_{K,\rho})$. Their weights add up to $(1-o(1))\mathcal Z$ by (2), (6) and Section 3. The sum of their errors is negligible by the same uniform estimates. Undoing the scales in $Q$, the measure and the power $n^{-(r-1)/2}$ proves (1).

