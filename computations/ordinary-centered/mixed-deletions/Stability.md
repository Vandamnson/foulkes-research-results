# Stability under changing the allowed sites

Use [Sites](Sites.md), retaining $K_\nu$ with no Weyl factors. We record the following estimates also on the complex charts used there, whenever specified. Throughout, $p\le a^{1-\epsilon}$ after decreasing $\epsilon>0$ if needed.

## 1. Comparing two suffix series

In (1) of Sites put $b_{kl}=Z^l A_{k,l}/l$. Suppose the original and new coefficients through $kl\le p$ satisfy
\[
  |b_{kl}|\le M C^{kl},\quad |b_{11}|\asymp M,\qquad
                 |\Delta b_{kl}|\le \omega M C^{kl}
\]
with $C=a^{o(1)}$ and $\omega\le a^{-\eta}$ for some $\eta>0$. Then
\[
                |\Delta\log K_\nu|\le \omega p\,a^{o(1)} .          \tag{1}
\]
For the proof interpolate the coefficients affinely with a complex parameter from zero to one. On a disc of radius $c/(C\omega)$, $c>0$ small, the linear coefficient stays within half of its original value. The other coefficients still have the same bounds with enlarged $C$. As in Sites the log normalized by $D_\nu b_{11,\mathrm{original}}^p$ is bounded by $O(p)+a^{o(1)}p^2/M$. Cauchy's estimate proves (1), taking the branches by continuation. If $p=0$ the assertion is exact.

Adding back suffix singleton sites to the strip costs $a^{o(1)}p/M$ in log by (1). Changing the count log radius by $h$ at real radii costs at most $p|h|$ by positivity and the count degree. This latter bound requires no assumption on $h$ within the real domain.

## 2. Capping a strip

Assume $Y_{\max}=\max_i y_i$, $a/(1+Y_{\max})\ge a^\eta$ with $\eta>0$, and retain the chart of Sites. Truncating to total degree $\le a$ changes $\log K_\nu$ by at most $\exp(-a^{\eta/2})$. Indeed in suffix degree $k\le p$ the omitted main degree is greater than $a-k\ge a/2$. At the tilted absolute radii increase each spatial log radius by $1/(8(1+Y_{\max}))$. The geometric product grows by at most $C^{\#X}$ with an absolute $C$, and the reserved exponential is at most $\exp(-a/(16(1+Y_{\max})))$. For powers $l\ge2$ use the first-power majorant on the omitted spatial monomials, absorbing the count tilt in $C^l$. This proves the claim by (1). The same comparison applies on real tori to positive upper bounds for an omitted layer. The pure retained product on the smaller chart of [Prices](../growing-height/Prices.md) has the same estimate by [Short, Section 1](../growing-height/Short.md). For the pure omitted modes the individual monomials are exponentially small. These arguments also apply to the marked products with a singleton excluded in [Shift](../short-suffix/Shift.md), since removal of the pure long singleton leaves the suffix series unchanged.

## 3. Homogeneous increments

Let $a\le f\le b=a^{1+o(1)}$ with fixed real radii and $x_0=1$. At fixed count $z$ write $K_{\nu,f}$ for the homogeneous suffix coefficient. Then
\[
       |\log(K_{\nu,f+1}/K_{\nu,f})|\le (p/a)a^{o(1)}.               \tag{2}
\]
It suffices in this section that the hypotheses of Sites hold at degree $a$ with $M_a=z h_a(x)$, since $M_f\ge M_a$. If $M_f$ ceases to be polynomially bounded, use the same estimates (1) with $M=M_f$. The proof uses only $p/M$ and the displayed coefficient bounds. For real radii use
\[
 h_{f+1-k}(x^l)-h_{f-k}(x^l)\le \frac{d}{f+1-k}h_{f-k}(x^l)
\]
by [Homogeneous, (3)](../quadratic-scale/Homogeneous.md), where $d$ is the number of letters besides index zero. Since $f-k\ge a/2$ and $x_0=1$, this gives (2) by (1).

For $0\le f-a\le a^{\tau/8}$ we need (2) also on the complex chart of [the regular proof](../short-suffix/Regular.md) with $M_a=a^{1+o(1)}$. Use
\[
    h_{r+1}(X^l)-h_r(X^l)
       =(X_0^l-1)h_r(X^l)+h_{r+1}(X_{\ne0}^l),\qquad r=f-k .
\]
The change of $\log X_0$ is $O(a^{-3/2+\tau/8+o(1)})$, so the first term gains $O(l a^{-3/2+\tau/8+o(1)})$ in the bound of Sites, allowing $C^l$. For the second term the first-power majorant at the real point satisfies $h_{r+1}(x_{\ne0})\le (d/(r+1))h_r(x)$ by the preceding real estimate. It remains to justify a comparable bound on the tilted absolute radii. Put $m_*=\max_i |X_i|$ and increase the zeroth coordinate in the absolute list to $\max(1,m_*)$. The second term is independent of that coordinate. After dividing all radii by this new maximum, apply the real estimate to the rescaled list. The maximum raised to the power $f+1$ is bounded by an absolute constant by the chart estimate. The degree-$r$ majorant is at most $C h_f(x)$ by the displacement estimate of Sites, or directly by increasing the zeroth coordinate by $O(a^{-3/2+\tau/8+o(1)})$ and applying the geometric first moment bound there. Higher powers again cost at most $C^l$. Finally $h_f(x)/h_a(x)=1+o(1)$ on this short range by the consecutive degree bound. Thus (1) gives the stated complex version.

## 4. Near the pole

Use $X=(1,u,v)$, $u=\exp(-w/a)$, $w=a^{o(1)}$, $\prod_i(1-v_i)^{-1}=a^{o(1)}$, $v_1\ge a^{-o(1)}$, $1-z\le a^{-\eta}$ and $w\ge c\log a$ for fixed $\eta,c>0$. The new layer in the homogeneous product at $f+1$ has total degree $f+1$ **in all letters except the first** after fixing the first letter to one. Let it contribute $R_{f+1}-1$ as in [Pole](../short-suffix/Pole.md). On the local chart there, with $Y=L/B(Z,X)$ inside the extraction, the rescaled multiplier satisfies
\[
    \left\|\frac{R_{f+1}-1}{u^{f+1} C_0(v)}-1\right\|_{2p}
                  \le a^{-\tau/4}                                  \tag{3}
\]
for sufficiently small fixed $\tau\le\min(\eta,c,\epsilon)/100$, provided $M=a^{1+o(1)}$ and each moving secondary scale is at least $a^{\tau/2-o(1)}$. Here $C_0(v)=\prod_i(1-v_i)^{-1}$. Indeed the constant term in the suffix obeys the retained geometric estimate of [Secondary, Section 3](../polynomial-height/Secondary.md). In log powers with positive suffix degree, the norm majorant comes from adjoining the single letter $2p/|B(Z,X)|$. The sum of these terms is bounded by
\[
             u^{f+1} a^{o(1)}\sum_{j\ge1}(2p/|B(Z,X)X_1|)^j
                           \le u^{f+1}a^{-\epsilon+o(1)}.
\]
Here the last inequality uses $p/M\le a^{-\epsilon}$ and $|X_1|\sim1$. Indeed factor out $|X_1|^{f+1}$ in the first-power sum, bound the other letter sums by the geometric product at $|X_i/X_1|$ and use $|X_1|^{f+1}/u^{f+1}=1+o(1)$. Higher powers sum geometrically, since all arguments are small. Exponentiation and division prove (3). The same majorant bounds the unnormalized marked factor by $u^{f+1}a^{o(1)}$ in (6) of Sites on the whole torus, also after count tilts $\exp(\pm a^{-1/2+e/2})$ with $0<e<\tau/10$. This retains the full small power $u^{f+1}$.

