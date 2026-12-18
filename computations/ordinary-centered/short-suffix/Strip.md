# The subquadratic range with a suffix

Use the notation of [Theorem](Theorem.md) along a sequence with $r=a^{o(1)}$, tail bound $a^{-\delta}\sqrt A$ and $a<b<a^2$. Suppose $m\le a^{2-\omega}$ with fixed $0<\omega\le1/10$. We prove $S\le T$. We take $0<\delta\le1/10$. All subpower losses are along this sequence.

For $m\le a$ the degree increments vanish by the strip bound in [the finite comparison](../growing-height/Theorem.md), Section 2. The count increments are nonnegative. The diagonal is legal since the total height is $o(a)$. For $a<m\le3a/2$ use [the short second-row cancellation](../binary-asymptotics/Growing-tails.md) if the size below row two is at most $a/4$. Otherwise $k\ge a^{1-o(1)}$ by the tail bound. For $m>3a/2$ we may assume $k\ge2$ by column cancellation in that same note.

Write $\mu=(m,k,\ldots)$. For now assume
\[
      k\ge a^\sigma\sqrt m,\qquad 0<\sigma\le\min(\omega,\delta)/10.
                                                                    \tag{1}
\]
The remaining case is covered in [the shifted calculation](Shift.md). Here $A=\sqrt m$. Put $U=\sqrt A\,a^{-\delta/2}$. Split $\mu=(\alpha,\nu)$ at the midpoint of a gap of length $\ge U/(r+1)$ in $[U,2U]$ free of row lengths in its interior. Such a gap exists since all rows after $r$ in the full label have total $\le U a^{-\delta/2}$. Both $m,k$ are retained. With $d=\ell(\alpha)$, $s=\ell(\nu)$ and $p=|\nu|$ we have
\[
 d=a^{o(1)},\quad s\le U a^{-\delta/3},\quad p\le U a^{o(1)},\qquad
 \alpha_d\ge U,\quad \alpha_d-\nu_1\ge U a^{-o(1)},                 \tag{2}
\]
using zero for the missing part.

## 1. Retained saddle and lower bound

Use [Choice](../growing-height/Choice.md) with $\alpha$ in place of $\mu$, its length $d$, parameter $\sigma$ there in place of the subquadratic exponent, and $\tau=\sigma/50$. Use the notation there of $n=a+1$, $D=m-n$, $v$, $\rho=\rho(v)$, $z=e^{-\xi}$, $x_i$, $\ell_i=\rho_i+d-i$, $M=z\prod_i(1-x_i)^{-1}$. Write $P_f(Z,X)=\prod_{2\le|\beta|\le f}(1-ZX^\beta)^{-1}$ and $P=P_\infty$.

In both cases of Choice,
\[
                           v,\ M\ge A\,a^{-o(1)}.                   \tag{3}
\]
In Case I the crossing $u$ has $u\gtrsim\sqrt{\max(k,D+u)}$. Use $D\gtrsim m$ if $m>3a/2$ and otherwise $k\ge a^{1-o(1)}$. In Case II use $v=n$. In both use $M\gtrsim v/\log a$. In particular $D+v\gg U$ with a power to spare. The greedy strip leaves the suffix entirely unchanged, so $(\rho,\nu)$ is the legal remainder and $\rho_d\ge\min(\alpha_d,D+v)$. Also
\[
            (v-1-d-s)a\ge |\mu|+m
\]
by (2), (3), $|\mu|\le d m+p$ and $\sqrt m/a\le a^{-\omega/2}$. This is the rank condition with **all** rows counted for [Peng, Lemma 2.2](https://hexagonmath.org/pdf/2612.01518v1#page=5). Hence the increment $K=M_{a+1,a}-M_{a,a}$ is bounded below by $[Z^v s_{(\rho,\nu)}] W P_a$ with $W=\prod(1-X_i)\prod(1-Y_j)$ on the full alphabet.

Set $B_0=z(\prod_i(1-x_i)^{-1}-1)$. We claim
\[
       K\ge e^{-a^{o(1)}} D_\nu B_0^p\,z^{-v}x^{-\rho}P(z,x).        \tag{4}
\]
In the strip calculation the $X$ letters alone determine the Hessian and the inverse monomial $x^{-\ell}$. Apply [Extraction, (8)](Extraction.md) to the lower coefficient and divide the integrand by $\Delta(X)P(Z,X)$. The remaining amplitude is
\[
 W(X)\frac{P_a(Z,X)}{P(Z,X)}
 [s_\nu(Y)]\prod_{i,j}(1-Y_j/X_i)\prod_j(1-Y_j)
                         \frac{P_a(Z,X,Y)}{P_a(Z,X)}.               \tag{5}
\]
Use the complex chart of [Prices](../growing-height/Prices.md), Section 2. All retained exponents are at least $U\gg a^\tau$. For the capped linear term $B=Z\sum_{1\le|\beta|\le a-1}X^\beta$ we have
\[
     B/B_0=1+O(a^{\tau/8+o(1)}/\sqrt M)+O(e^{-a^{14\tau}}).
\]
Indeed $y_i/\sigma_i\le1/\sqrt M$ in the notation of Prices, and $V\gtrsim\sqrt M$. The cap error and $P_a/P=1+O(e^{-a^{14\tau}})$ follow by the geometric tilt of [Short, Section 1](../growing-height/Short.md) on just the retained letters. For (5) of Extraction the absolute sums over the main monomials at every power are bounded after the count weight by $O(M)$, by the same chart.

With $X^*=(1,X)$ the centers $BX_i^*$ satisfy (3) of [Dual](Dual.md). Indeed $B_0\sim M$. At $x_i\le M^{-1/2}$ use $\ell_i=B_0 x_i(1+O(M^{-1/2}))$ by (3) of Prices, and $\rho_d-\nu_1\ge U a^{-o(1)}$. At larger radii $B_0 x_i\gg U$ with a power to spare by (3) here. Relative changes of the radii on the chart are $O(a^{-3\tau/8+o(1)})$. Also $p^2/M\le a^{-\delta+o(1)}$ and $p|B/B_0-1|=o(1)$. Consequently (5) equals
\[
        (1+o(1))\,W(x)D_\nu B_0^p r_\nu(B_0(1,x))
\]
uniformly by (6) of Extraction and the variation estimate of Dual. The product other than $D_\nu B_0^p$ is positive with absolute log at most $a^{o(1)}$.

All hypotheses of [Alternation, Sections 1–2](../growing-height/Alternation.md) now hold on the retained alphabet. In its integral (3) use amplitude (5), symmetric and holomorphic also at collisions, and no fixed short radii. The moving-gradient identity uses the exact integer slopes $\ell$. The Gaussian, Vandermonde and shifts cost $\exp(a^{o(1)})$ in either direction. In Section 3 there, after (7) of Extraction on the entire real torus, the additional cost is at most $D_\nu B_0^p\exp(a^{o(1)})$. The real loss of order $a^{\tau/12-o(1)}$ in log comes from $P$ on the retained alphabet alone, with the same uniform cap error. This proves (4).

## 2. Upper bounds with horizontal strips in the suffix

For the sum of degree increments $T_j=M_{a,j}-M_{a,j-1}$, $a<j\le b$, use (2) of [the finite comparison](../growing-height/Theorem.md). In Case I the upper series is $F=P(1)$, and in Case II bound the count extraction by $z^{1-a}$ times the series $F=P(z)/((1-z)\prod(1-zX_i)\prod(1-zY_l))$. For any remainder $(\alpha',\xi)$ in these sums,
\[
            [s_{(\alpha',\xi)}] F \le x^{-\alpha'}[s_\xi(Y)]F(x,Y).
\]
Use Schur positivity and the branching term $s_{\alpha'}s_\xi$ obtained by cutting the tableau under row $d$. This term occurs by filling the upper rows canonically and the translated bottom diagram with the other alphabet. Keep the cut fixed and allow zeros.

Assign price $-\log x_i$ on each retained row and the last such price on the entire suffix. These prices are nondecreasing. The greedy deletion of $n-v$ boxes uses retained rows alone. Any further $v$ boxes in the cheapest deletion must be priced at least $a^{20\tau}/v$ apiece by (5) of the finite comparison. Indeed any retained row available at that stage has $\rho_i\le D+v$. If none were available, all retained capacities would have been filled, which would imply $D+v=\nu_1$, impossible. In particular the last retained price suffices for the suffix. Thus
\[
       x^{-\alpha'}\le x^{-\rho}\exp(-a^{20\tau})\,
                                      x_d^{-|\nu/\xi|}.             \tag{6}
\]
There are at most $(1+m)^d$ retained choices per layer. For each, enlarge the suffix sum to all horizontal strips and use Pieri. This yields exactly
\[
       [s_\nu(Y)]F(x,Y)\prod_l (1-Y_l/x_d)^{-1}.
\]
Apply (7) of Extraction with $C=B_0 x_d$. In Case I the linear majorant is $B_0/z$ and $p\xi=o(1)$ by the crossing formula and (3). In Case II it is $B_0+z$, so the excess costs at most $\exp(pz/B_0)$. The main empty and singleton factors cost $\exp(a^{o(1)})$ by Choice. Thus the last display is at most $D_\nu B_0^p\exp(a^{o(1)})P(1,x)$ or $D_\nu B_0^p\exp(a^{o(1)})P(z,x)$ respectively.

Only $j\le m$ matter. Case I has $\log(P(1,x)/P(z,x))-v\xi\le a^{3\tau}$ by Choice. Case II has $v=n$ so $z^{1-a+v}=z^2\le1$. Combining (4) and (6) gives
\[
                  \sum_j T_j/K\le
             \exp(-a^{20\tau}+a^{3\tau}+a^{o(1)})=o(1).
\]
This proves strict comparison in (1).

## 3. Remaining subsequences

If $a<m\le3a/2$, the earlier reduction gives (1) whenever needed. For $m>3a/2$ pass to a subsequence where $\log(k/\sqrt m)/\log a$ converges. A positive limit gives (1) for a smaller fixed $\sigma$. A nonpositive limit gives the hypotheses of [Shift](Shift.md). This completes the comparison.

