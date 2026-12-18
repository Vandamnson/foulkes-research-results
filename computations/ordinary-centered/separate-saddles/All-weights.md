# Relative integral bounds for the square-sum extension

Local research draft, 15 December 2026. In [Minima](Minima.md) and [Extraction](Extraction.md) replace the first condition of Minima (1) by
\[
                         \sum_i\beta_i^2=O(n^3).                  \tag{1}
\]
All other assumptions including $P=o(\sqrt n)$, $B/n\to\infty$ and $D\asymp n$ stay in force. We prove [Extraction, (1)](Extraction.md) under these hypotheses.

## 1. The exponential and the exact cutoff

All estimates for the central logarithms, critical points and alternants in Minima apply under (1). Indeed (3) there uses only $|k-\mu|\le 2\epsilon_0 n$ on its support. For larger displacements the logarithm contributed by that group is set to zero. The minimized operators of Minima now obey [Second](Second.md) by the intertwining proved there. In particular all the estimates (5)–(7) of Second apply with the law of the actual minimized weights.

Use the capped integral of [Cap, Section 1](../tilted-weights/Cap.md), with fixed factors
\[
            \widehat q_k(t)=H^{-1}e^{-a_0(k-\mu)}h_{d-k}(X)
                                  -\sum_j t_j e^{(k-\mu)b_j}
\]
and original moved factors $g_l(k)$, with both complete homogeneous rules zero above the cap. The approximation error is $O(J e^{-c n})$ in $\mathcal F$. Indeed the proof there applies without the stronger assumption on $B$ by using the revised profile estimates in [Extraction, Section 1](Extraction.md). The total $e^{o(n)}$ and tail $e^{-c n\log(B/n)}$ pay the required combinatorial costs exactly as there. In particular a single cap error is retained in $\widehat q$, so there is no need for a single-coordinate probability to pay the entire profile bound.

The compact and large angle estimates outside the local neighborhood also use only $e^{o(n)}$ and this tail, as explained in Extraction and [Cap, Section 3](../tilted-weights/Cap.md). These are absolute errors at most $J e^{f(w_*)-c n}$ up to polynomial factors before division by $n!$. We have $\mathcal Z\ge J e^{f(w_*)-o(n)}$.

## 2. Uniform estimates over all weights

In [Extraction, (3)–(4)](Extraction.md) use the capped factors above and include **every weight**. Retain $y=\sum_j t_j\le y_0$ as there. The excluded $y>y_0$ costs $O(J e^{-c n})$ in $\mathcal F$ by (3)–(4) of Cap. Indeed the fixed fraction of exponential decay pays the profile total when the support moved is less than $n/4$, and the other terms are negligible by the profile tail. These bounds are taken at the original tilt and its small complex neighborhood before translating contours.

Let $S_0=\sum_i\min(v_i^2,v_i)$ as in Second. With the hats on the fixed factors understood, the replacement for Extraction (5) is
\[
       |U_{K,\rho}(t)e^{-\ell_{K,\rho}}|
            \le C\exp(C S_0-c n y)\prod_i(1+C y b_i^*).            \tag{2}
\]
To see this, place an equal-content group in the exceptional class whenever its $v_i>\epsilon_0$ **or** $y b_i^*>\tau$. On every ordinary group the cap is inactive and $\chi=1$, so precisely the ordinary group estimates of Extraction, Section 2 apply, with $e^{C S_0}$ now in place of the bounded factor from the sum of squares. On an exceptional group the first term of $\widehat q$ is bounded by $C$ at every $k$, since the nonzero rule requires $k\le d$ and hence $|k-\mu|\le C n$. The same observation gives $|g_l(k)|\le C^l B^{1-l}$. Thus the exceptional group argument there gives a constant per exceptional coordinate times $\prod_{\rm exc}(1+y b_i^*)$, including the missing decay and the inverse class sum. For $v_i>\epsilon_0$ this constant is bounded by $\exp(C'\min(v_i^2,v_i))$. For the other exceptional indices incorporate the constant in $1+C y b_i^*$ using $y b_i^*>\tau$. This proves (2).

Let $M_K$ be $C' n^r$ times the integral of the right side of (2) over $y\le y_0$, with $C'$ covering the factors in Extraction (3). It dominates the absolute values of all the corresponding analytic amplitudes throughout the complex neighborhood. For any event $\mathcal E$, by [Second, (6)](Second.md),
\[
            \mathbb E_W[\mathbf1_{\mathcal E} M_K]
                                \le C\Pr_W(\mathcal E)^{1/3}.       \tag{3}
\]
Indeed integrate $n^r y^{r-1}\exp(-c n y+C' n y P/\sqrt n)$ and use $P/\sqrt n\to0$. The weights violating Second (7) therefore cost $O_L(n^{-L})$ for every fixed $L$ in (3). On the weights satisfying (7) we have the bounded holomorphic amplitudes and real positive lower bounds proved in Extraction, Section 3, because there $\widehat q=q$ exactly.

## 3. Translation before omitting the exceptional weights

No uniform $e^{o(n)}$ bound on $M_K$ is needed for individual weights. In the sphere estimate of [Extraction, Section 4](Extraction.md) sum first, using
\[
          \sum_{K,\rho} d_{K,\rho} M_K
                 \le e^{-f(w_*)+C\omega}\mathcal Z\,
                                      \mathbb E_W M_K.
\]
This follows from the lower eigenvalue bound in Minima (4). The full translation error summed over all components is therefore at most $C e^{-c n+C\omega}\mathcal Z$ by (3) with the whole event. After translation each exceptional component costs at most $C M_K$ times its own minimized weight before the common normalizing factors. Now (3) shows the sum over exceptions is negligible even after division by the polynomially small alternant. All remaining terms use [Extraction, Section 5](Extraction.md), including its alternating analytic error bound at ties. The weights of the good terms sum to $(1-o(1))\mathcal Z$ by Second (7). This proves the square-sum extension of the extraction estimate.
