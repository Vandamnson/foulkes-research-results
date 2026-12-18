# Bounds on the marked coefficient

Continue [the symmetric group calculation](Subsets.md). We give all estimates for the two regimes used in [the theorem](Theorem.md), on subsequences. Constants may depend on $d$ and the limiting data. The hypothesis used below is $m=o(B)$ together with $m=o(a)$.

## 1. Starting parameters

Tilt $\mathcal P_f$ alone to count $n=b-p-u$ and spatial totals $\mu$. Use $z=e^\tau$, $X_i=e^{-w_i}$. Write $L,N$ as in [the earlier main integral, Section 1](../many-changes/Integral.md). We use only the price, covariance and angular estimates there. They require $n\sim a$, $f\sim a$, the main row hypotheses, and the additional price inequality in case I.

* I. At $P\asymp a$ with odd $c$ and the price inequality, $1\le L=O(\sqrt R)$, $|\tau|\le L$, $w_i\asymp L/R_i$, $N=a/L$. If $L\to\infty$ then $\tau-\max_i w_i\gtrsim L$ by [the tilt argument](../exterior-boundary/Tilt.md). Put $T_0=\tau$.
* II. At $P/a\to\infty$ either sign is allowed. Use $L=1$, $N=a$, $w_i\asymp1/R_i$, $e^\tau\asymp a/P$. Put $T_0=0$.

Set
\[
 G=\prod_i(1-e^{-w_i})^{-1},\qquad B=G\min(1,e^\tau).
\]
In I we have $B\asymp G\asymp\prod_i(1+R_i/L)$, so
\[
   a^{1/(d+1)}\lesssim \max(L,a/L^d)
         \lesssim G\lesssim a/L=N .
\]
Indeed $R/L\gtrsim L$ and $R/L\to\infty$. In II, $G\asymp P$ and $B\asymp a=N$. In both cases $m=o(N)$.

Use complex coordinates $h=(s,y_0,y_2,\ldots,y_d)$ in a fixed small polydisc around zero with $y_1=0$,
\[
        \log z=\tau-T_0s+y_0,\qquad
        \log X_i=-w_i+w_i s+y_i/R_i .                              \tag{1}
\]
On this polydisc $-\log|X_i|\asymp L/R_i$. In I, $|z|$ stays bounded below, and $\log |z|-\max_i(-\log|X_i|)$ stays bounded below, by the strict margin when $L\to\infty$. In II we have $|z|\asymp e^\tau$ and $-\log|X_i|=O(1)$. These statements hold also after small real changes of center. In particular the new $G$ and $B$ are comparable with the original ones. We do not need $z$ itself to stay within a constant factor of its original value in I.

## 2. Bounds for the site sums

On (1) for $F=f,f+q$ and $i+j\le m$, all of $F-i+j$ are at least $a/2$ eventually. For $\ell\ge1$,
\[
 \begin{aligned}
 |E_{F-i+j}(X^\ell)|&\le C G,\\
 |E_{f+q-i+j}(X^\ell)-E_{f-i+j}(X^\ell)|
             &\le C q G(L/R)\exp(-\kappa L a/R)\le C(q/a)G,\\
                  |E_{F\pm1}(X)|&\asymp G .
 \end{aligned}                                                     \tag{2}
\]
For the first bound use geometric sums at $|X|$. On each extra layer the first coordinate is determined. Keep half the decay from $|X|^\alpha$ on that layer and sum the other coordinates, costing $O(GL/R)$. This proves the second estimate. For the third, at the real center the omitted tail is $O(G e^{-\kappa L a/R})$ by the same argument without fixing a layer. The first derivatives in (1) are $O(G)$ throughout a small disc by geometric sums with weight $\sum w_i\alpha_i$. Shrink the disc by a constant to obtain the lower bound. Thus each $\log(E_{F\pm1}/G)$ is bounded and holomorphic there with the real determination at zero.

## 3. The two norms

For the normalized activities of [Subsets, Section 2](Subsets.md), the bounds (6) there hold on (1). For a site term of degree $k=\ell(i+j)$ the sum of absolute power sum coefficients of $h_i(Z^\ell)h_j(Y^\ell)$ equals one. This follows from the permutation expansion of $h_i$ and $h_j$. Before the factorials the resulting norm is bounded by
\[
             C^k G^{1-k}|z|^{\ell-k}\le C_1^k B^{1-k}.
\]
The degree-one site terms have been subtracted. For the log prefactors the bound is $C^k B^{-k}$, since $|X_i|^{-1}/|z|\le C/\min(1,e^\tau)$. The number of possible terms at a fixed $k$ is at most exponential in $k$ and the color factorials have product at most $k!$. For the change $F=f$ to $F=f+q$ all these bounds gain a factor $q/a$ with possibly larger constants. For the numerator use the second line of (2). For the inverse normalizers telescope the $k$ factors using (2), absorbing $k$ in the exponential constant.

Consequently, for $M_T=M^f_{\sigma,\eta}$, $M_S=M^{f+q}_{\sigma,\beta}$ the real values are positive and the holomorphic log of $M_T/G^{p+u}$ is $O(m)$ on (1), with all fixed positive order derivatives $O(m)$ on a smaller disc. Moreover
\[
 \left|\frac{M_S}{M_T}\right|
       \le (C/G)^{qc}
       \exp\left[C\left(\frac{mq}a+\frac{m^2 q}{Ba}
                                      +\frac{qc\,m}B\right)\right]. \tag{3}
\]
Indeed compare the two caps first at label $\beta$ by (2) and the last assertion of Subsets. Then change $\beta$ to $\eta$ at the same cap by (8) there. The exponent is $o(q)+o(qc)$ with the last term zero for $c=0$.

A different estimate is needed over a full torus at real log radii $(\tau',-w')$ inside the disc. Denote the real point by $x'=(e^{-w'_i})_i$. For either choice of $F,\xi$,
\[
 \frac{|M^F_{\sigma,\xi}(z,X)|}
      {M^F_{\sigma,\xi}(e^{\tau'},x')}
                                  \le \exp(C m^2/B).                \tag{4}
\]
In the power sum expansion divide the variables by the **real** normalizers $e^{\tau'}E_{F\pm1}(x')$. Remove the linear site terms with their actual complex coefficients after this division. Each unused label now carries the corresponding coefficient of modulus at most one. The remaining $W(C)$ satisfy exactly the same norm bounds, since upper estimates for the numerators need only their moduli. By the trace formula the normalized coefficient is bounded by
\[
   \exp\left(\sum_{\varnothing\ne C\subseteq A}\|W(C)\|\right)
   \le\exp\left(C m/B+\sum_{k\ge2}m^k K^k B^{1-k}\right)
   \le\exp(C' m^2/B).
\]
To pass to the denominator in (4) use the lower bound for the real scalar from [Subsets, (8)](Subsets.md). This argument tolerates zeros of the complex site sums.

Finally the product for the extra pure layers satisfies uniformly on the same tori
\[
 \left|\prod_{f<|\alpha|\le f+q}(1-\epsilon zX^\alpha)^{-\epsilon}\right|
                                                        \le e^{o(q)}. \tag{5}
\]
Indeed the sum of the absolute arguments is at most $C q e^{\tau'}(P/R)e^{-\kappa L a/R}$ by fixing the first coordinate. This is $o(q)$ since $a/R\to\infty$ and either $P\asymp a$, $\tau'=O(L)$, or $e^{\tau'}P=O(a)$, $L=1$. Each argument tends uniformly to zero by its own degree bound.

