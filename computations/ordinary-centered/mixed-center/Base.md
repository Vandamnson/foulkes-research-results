# Moving the base length closer to the site degree

The condition $a-c\ge\delta a$ in [Comparison](Comparison.md) can be relaxed when $r\ge4$. The key is to retain the exponential factor of [Local](Local.md) during the comparison. Its target gain cancels a loss in the dimension of the inner symmetric power.

**Extension.** Put $d=a-c$, fix $\delta>0$, and retain the other shape and centrality hypotheses of Comparison. Each of the following is sufficient for the same conclusion $T\ge a^{q/2} S>0$ for sufficiently large $a$:
\[
 \begin{array}{lll}
       r=4, & d\ge\delta a^{2/3},&
                          s+q\le\tfrac1{10}\log\log a,\\
       5\le r\le a^{1/100},& d\ge\delta a^{3/5},&
                          s+q=o(\sqrt{\log a}).
 \end{array}
\]
In particular bounded $s$ and $q$ are included.

## 1. Accuracy at smaller degree

At both endpoints the positive site degree $t$ is $d$ or $d+q$, and $t\ge c_\delta n^{3/5}$. In the first range $D(t)=\binom{t+r-1}{r-1}\ge c_\delta n^2$, and in the second it is at least $c_\delta n^{12/5}$. Thus the unsigned cycle estimates of [Growing, Section 2](Growing.md) remain valid. In the second range $n^2/D(t)=O(n^{-2/5})$ suffices since $(17/3)^{s+q}=n^{o(1)}$. In the first range use the stated logarithm of the logarithm for the same reason as at $r=3$ in that note.

Here are the error terms which use the lower bound on $t$. Set $U=n^{1/16}/(t\sqrt n)$. In the first expansion of Local (3), the relative error after taking the $n$-th power is bounded by a factor $n^{o(1)}$ times
\[
   n\left(r/t^2+t U^2+t^3 U^3+t^4 U^4\right)=O_\delta(n^{-0.19}).
\]
Indeed the first exponent is at most $1+1/100-6/5=-0.19$ and the other three are strictly smaller. The second expansion uses $\ell(t)\le r/t=O_\delta(n^{-0.59})$, and the contraction product costs $O((s+q)r(\ell(t)+U))=O_\delta(n^{-0.58+o(1)})$. The fixed-angle bound in [the upper-alphabet analysis, Section 2](../rectangular-labels/Local.md) for one symmetric power uses only $t\ge r$ in the composition estimate. The scaled outer-tail exponent $n^{1/8}/r^3$ is unchanged, since $t$ cancels in $t^2 U^2$. The logarithm of the Gaussian normalizing factor is still $O(r^2\log n)$ in magnitude. Extraction is unchanged since $c\le a$ and $n-r\sim n$. These bounds prove (1) of [the mixed local formula](Local.md) with the same error $O(n^{-1/10})$.

## 2. Compensation for the dimension ratio

Use the two labels $\beta,\beta'=(c^q,\beta)$ from Comparison. Let $\ell(x)=\sum_{i=1}^{r-1}1/(x+i)$ as there. Then
\[
 \begin{split}
   &\log\frac{D(d)^b}{D(d+q)^a}
                   +\ell(d)|\beta'|-\ell(d+q)|\beta|\\
      &\ \ge q\log D(d)-a q\ell(d)+q c\ell(d)\\
      &\ \ge q\big(\log D(d)-(r-1)\big).
 \end{split}
\]
The first inequality uses $\log(D(d+q)/D(d))\le q\ell(d)$ and monotonicity of $\ell$. The second uses $(a-c)\ell(d)=d\ell(d)\le r-1$. After the factorial cost of at most $q\log b$ the net gain is at least $(3/4)q\log a$ eventually. Indeed for $r=4$ use $D(d)\ge c_\delta a^2$, and for $r\ge5$ use
$\log D(d)\ge (r-1)(0.59\log a+\log\delta)$.
All estimates for $V_T/V_S$, the dimension on the smaller alphabet and the two central Gaussians in Comparison remain valid. This proves the extension.

