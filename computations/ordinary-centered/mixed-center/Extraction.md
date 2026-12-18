# Extracting a fixed number of lower rows

Research draft. The number of variables $s$ is fixed. The degree of the requested Schur coefficient can grow linearly with $N$. For $Y=(y_1,\ldots,y_s)$ write
$G(Y)=\prod_i(1-y_i)^{-1}$. Let $\beta$ be a partition of length at most $s$ with $\beta_1\le 1.1 N$. Put
\[
              B_i=\beta_i+s-i,\qquad z_i=B_i/(N+B_i),\qquad
              J_N(\beta)=s_\beta(1^N).
\]
Empty alphabets are allowed, with the evident conventions.

**Lemma.** For a symmetric function $f$ analytic on a neighborhood of the closed polydisk of radius $7/10$ let $\|f\|$ be its supremum there. Uniformly for large $N$,
\[
  \frac{[s_\beta]G(Y)^N f(Y)}{J_N(\beta)}
                       =f(z)+O_s(\|f\|/N).                         \tag{1}
\]
No spacing of the parts is required. In particular the left side is a bounded linear functional in this norm. We also record for use with an absolute bound that
\[
    \prod_i t_i^{-B_i}(1-t_i)^{-N}\le N^{C_s}J_N(\beta),
             \qquad t_i=\frac{\max(1,B_i)}{N+\max(1,B_i)}.          \tag{2}
\]

## 1. The determinant ratio

For $f=s_\gamma$ the coefficient equals $s_{\beta/\gamma}(1^N)$ by Cauchy and the Schur product rule. Write $k_j=\gamma_j+s-j$, $k^0_j=s-j$, and
\[
      h_b=\binom{N+b-1}b\ (b\ge0),\quad h_b=0\ (b<0),\qquad
      R_k(x)=\prod_{l=0}^{k-1}\frac{x-l/N}{1+x-(1+l)/N}.
\]
By Jacobi–Trudi the ratio is
\[
         \frac{\det(h_{B_i-k_j}/h_{B_i})}
              {\det(h_{B_i-k^0_j}/h_{B_i})}.                      \tag{3}
\]
For $k=O_s(\log N)$ the entry is $R_k(B_i/N)$, including zero if $k>B_i$. Put $w(x)=x/(1+x)$. On a fixed small complex neighborhood of $[0,1.12]$ we have, for such $k$,
\[
      |R_k(x)|+|w(x)^k|\le C(0.58)^k,\qquad
      |R_k(x)-w(x)^k|\le (C k^2/N)(0.58)^{k-1}
                              \quad(k\ge1).                       \tag{4}
\]
Indeed $|w|<0.56$ there for a small enough neighborhood, and each factor differs from it by $O((1+l)/N)$. Use telescoping. At $k=0$ the difference is zero. The constants can be taken uniform for every fixed choice of the implied upper cutoff in $k=O_s(\log N)$, once $N$ is large enough.

With $x_i=B_i/N$, divide each determinant by $\Delta(x)=\prod_{i<j}(x_i-x_j)$. The normalized determinant is bounded by $C_s$ times the product of the column suprema on the complex neighborhood. Indeed replacing rows successively by divided differences on $x_1,\ldots,x_i$ divides by the Vandermonde up to a fixed sign. Each entry is bounded by the contour integral of its column function divided by $\prod_{j\le i}(u-x_j)$ on a fixed contour around the real interval, times $1/(2\pi i)$. This bound holds for arbitrarily close real nodes.

The denominator of (3) after this normalization equals
\[
           \Delta(w(x))/\Delta(x)+O_s(N^{-1})
                  =\prod_i(1+x_i)^{1-s}+O_s(N^{-1}).
\]
It is bounded away from zero. In the numerator replace one column at a time using (4). The monomial ratio is $s_\gamma(z)$ by the alternant formula, since $w(x_i)=z_i$. Therefore for $|\gamma|\le C_s'\log N$,
\[
 \left|\frac{s_{\beta/\gamma}(1^N)}{J_N(\beta)}-s_\gamma(z)\right|
            \le C_s N^{-1}(1+|\gamma|)^2(0.58)^{|\gamma|}.          \tag{5}
\]
In particular the bound also works when the skew shape is impossible and the first term is zero.

## 2. Summation and the coarse bound

For all $k$ each entry $h_{B_i-k}/h_{B_i}$ lies in $[0,(0.56)^k]$ for large $N$. This follows by the decreasing ratios $(B_i-l)/(N+B_i-1-l)$ while $l<B_i$, and the convention for negative degrees. Since the $B_i$ are distinct integers, the lower bound for the denominator gives
\[
      s_{\beta/\gamma}(1^N)/J_N(\beta)
                       \le C_s N^{s(s-1)/2}(0.56)^{|\gamma|}.
\]
Also $|s_\gamma(z)|\le C_s(1+|\gamma|)^{s(s-1)/2}(0.56)^{|\gamma|}$ by Schur positivity on nonnegative inputs and the Weyl dimension formula.

For the analytic $f$, the coefficient of $s_\gamma$ is bounded by $\|f\|(0.70)^{-|\gamma|}$ by unitary character orthogonality on the scaled torus and Cauchy–Schwarz. There are at most $(1+j)^s$ partitions of size $j$ here. Thus taking $C_s'$ sufficiently large the tail $|\gamma|> C_s'\log N$ contributes $O_s(\|f\|/N)$ by geometric decay. Sum (5) for the rest. This proves (1).

Finally (3)'s denominator gives $J_N(\beta)\ge c_s N^{-s(s-1)/2}\prod_i h_{B_i}$. Stirling's bounds yield $t_i^{-B_i}(1-t_i)^{-N}\le C\sqrt{N+1}\,h_{B_i}$ uniformly when $B_i>0$, since $B_i\le1.12N$. For $B_i=0$ the left side is bounded. This proves (2).

