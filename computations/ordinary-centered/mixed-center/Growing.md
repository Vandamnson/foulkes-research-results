# Allowing the gap and the number of short rows to grow

Research draft. This note tracks the constants from [Extraction](Extraction.md), [Local](Local.md) and [Comparison](Comparison.md). Continue to assume a fixed $0<\delta<1$ and $c\le(1-\delta)a$. Then the conclusion of Comparison holds along any sequence under its other conditions, with **both** the gap $q\ge1$ and the number $s\ge0$ allowed to vary as follows:
\[
 \begin{array}{ll}
        s+q\le \tfrac1{10}\log\log a &\text{if }r=3,\\
        s+q=o(\sqrt{\log a})         &\text{if }4\le r\le a^{1/100}.
 \end{array}                                                       \tag{1}
\]
A sequence can use the two ranges at different indices. There is no new restriction on the sizes of the deficits. We detail the uniformity because an unspecified constant depending on the number of variables cannot simply be applied at a growing value.

## 1. Coefficient extraction

In Extraction take $s=o(\sqrt{\log N})$ and split now at $J=\lceil(\log N)^3\rceil$. The neighborhoods and the contour in Section 1 can be fixed once for $[0,1.12]$. For $k\le J+s$ every product factor on the neighborhood differs from $w(x)$ by $O((1+l)/N)$ and has modulus at most $0.58$, so (4) holds with absolute constants. A divided difference on the first $i$ nodes is bounded by $C^i$ times the column supremum, by the fixed contour. Consequently the Vandermonde-normalized determinant costs at most $s! C^{s(s+1)/2}=\exp(O(s^2+s))$ times the product of the suprema. The limiting normalized denominator is bounded below by $(2.12)^{-s(s-1)}$. The error on replacing the denominator columns is at most $N^{-1}\exp(O(s^2+s))$ by telescoping. Thus the reciprocal is bounded by $\exp(O(s^2+s))$ for large $N$. For the numerator, column replacement costs at most this same type of factor times $N^{-1}(J+s+1)^2(0.58)^{|\gamma|}$. It follows that (5) of Extraction holds with the bound
\[
                    N^{-1+o(1)}(0.58)^{|\gamma|}\quad (|\gamma|\le J).
\]
The number of partitions in these degrees together is at most $(J+1)^s=N^{o(1)}$.

For $j=|\gamma|>J$, the determinant ratio in absolute value is at most
$N^{s(s-1)/2}\exp(O(s^2+s))(0.56)^j$. The comparison value $|s_\gamma(z)|$ is at most $(1+j)^{s(s-1)/2}(0.56)^j$ by Weyl dimension. The number of partitions is at most $(1+j)^s$. After inserting the coefficient factor $(0.70)^{-j}$ all losses are absorbed by part of $(0.8)^j$ since $s^2\log N=o(J)$ and $s^2\log(1+j)=o(j)$ uniformly for $j>J$. Thus (1) of Extraction holds with error $N^{-1+o(1)}\|f\|$, and its bound (2) holds with $N^{C(s+1)^2}$ by the same denominator estimate and Stirling's inequalities.

## 2. Local estimates

In Local impose the bounds of (1) on its lower length, using $n$ in place of $a$. The dimension $D$ is at least $c_\delta n^2$ for $r=3$ and $c_\delta n^3$ for $r\ge4$. Geometric-product suprema and their reciprocals on $|Y_i|\le0.70$ cost at most $C^s$ each, and sums of absolute coefficients with any fixed power of the degree as weight cost at most $C^s(1+s)^C$, by differentiating $(1-t)^{-s}$ at $0.70$. These are $n^{o(1)}$. Thus (3) of Local still holds with errors $n^{-1-1/4+o(1)}$ and $n^{-1/2+o(1)}$, respectively. The estimate for the contraction product costs only an extra factor $s$ in the exponent $O(sr(\ell+U))$.

The possible large constant in the exponential series must be treated separately. We have $|A(Y)|\le(17/3)^s$ on this polydisk. Therefore
\[
                 |w_2|\le C_\delta n^2 D^{-1}(17/3)^s
                         =o(\log n).
\]
For $r=3$ this uses $(17/3)^{(\log\log n)/10}=(\log n)^{\log(17/3)/10}$ with exponent less than one. For $r\ge4$ the bound tends to zero. The sum for $l\ge3$ is at most $n^{-1+o(1)}$ even with the factor $l^2$, using a geometric series with ratio $n C^s/D$. The unsigned exponential series and its second moment in the occupied size are thus at most $n^{o(1)}$. The analytic error bound in Local (4) becomes $n^{-1/4+o(1)}$, and extraction by Section 1 preserves this bound since the main analytic factor has norm $n^{o(1)}$.

For the tail estimates of Local use $T_j\le0.56$, so $G(T)\le (1/0.44)^s$. The decay in $|U_1|/(DG(T))$ is at least $c(0.44)^s e$ with $e$ as there. Majorize singletons by $D G(T)\exp(-c'(0.44)^s e)$, bounded below by an absolute constant times $D G(T)$. The term of length two in the unsigned exponential sum is at most
\[
                  C\frac{n^2}{D}\frac{G(T^2)}{G(T)^2}\le C_\delta
\]
by (2) of Local, and all longer lengths sum to $n^{-1+o(1)}$. The remaining logarithmic costs are $O((s+1)^2\log n+rs)$ from coefficient extraction, the contraction polynomial and $G(T)^r$. The saving $c(0.44)^s n^{0.095}=n^{0.095-o(1)}$ still dominates these and $O(r^2\log n)$. Hence (1) of Local holds with its stated $O(n^{-1/10})$ absolute error for these growing lengths.

## 3. Comparison

At the two ranks $n=a,b$, the lower lengths are $s,s+q$ and the degree lower bound uses $\delta/2$. Since $q=o(\sqrt{\log a})$, we still have $(b/a)^{(r^2-1)/2}=1+o(1)$, and the real exponential factors involving $A(z)$ are bounded above and below uniformly by constants depending only on $\delta$. The dimension, factorial and monotonicity arguments in Comparison now apply verbatim with $\log b=\log a+o(1)$. This proves the stated extension.

