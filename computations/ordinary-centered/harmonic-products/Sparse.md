# Comparison below the finite-density threshold

Local research draft, 15 December 2026. Use the labels and size hypotheses of [Finite, (1)](Finite.md), now allowing $r=2$ as well as $r\ge3$. Suppose
\[
                   H_d=\binom{d+r-1}{r-1}=o(a).
\]
The ordinary comparison $T\ge S$ holds eventually. More precisely, an odd base $c$ gives $S=0$ eventually. For even $c$ let $p=q+l$, and let $L_0$ be the positive solution of
\[
                          L_0^{p+1}(d+L_0)^{r-1}=a.
\]
Then along such sequences
\[
            \log(1+S)=o(a/L_0),\qquad
                         \liminf\frac{\log T}{a/L_0}>0.             \tag{1}
\]

## 1. The source

Here $d=o(a)$ and $H=H_{d+q}=O((d+1)^{r-1})=o(a)$. Before contractions the source uses $a$ modes of $W_{d+q}$ with total deficit at most $la$. If the parity is odd these must be distinct, and at least half have total deficit at most $2l$. There are only $O(H)$ such modes, proving vanishing.

For the symmetric power there are at most $\binom{a+H}H$ ways to use the modes with zero deficit up to site count $a$. Its logarithm is $O(H(1+\log(a/H)))=o(a/L_0)$. Indeed $a/H\ge c_0 L_0^{p+1}$ for a fixed $c_0>0$ and $L_0\to\infty$. If $l=0$ this proves the source bound. Otherwise let $L'$ solve
\[
                            (L')^{l+1}(d+L')^{r-1}=a.
\]
Then $L'/L_0\to\infty$, since substitution of any fixed multiple of $L_0$ in the left side gives $O(a L_0^{-q})$. Bound the positive-deficit contribution by allowing all site counts, setting $X_i=z=1$ and $Y_j=e^{-1/L'}$ in these factors. Restoring the requested deficit weight costs at most $\exp(la/L')$. The logarithm of the product is bounded by a constant times
\[
       \sum_{k\ge1} k^{l-1}(d+1+k)^{r-1}[-\log(1-e^{-k/L'})]
                     =O((L')^l(d+L')^{r-1})=O(a/L').
\]
For $k\le L'$ use $O(1+\log(L'/k))$ for the bracket, summing for instance on dyadic intervals, and for $k>L'$ use exponential decay. Every highest vector contributes to the weight before contractions by [Algebra, Section 1](Algebra.md), so this proves the upper bound.

## 2. The target

It suffices to take subsequences with $\alpha/|\alpha|\to x$ and $\gamma/a\to y=(1^q,y')$, and distinguish $d=0$, $d=1$ and $d\ge2$. All limits have entries bounded below by a positive constant. Here $\gamma=(c^q,\beta)$ and
$|\alpha|=bd+|\gamma|$. Use the scales $L,D,N$ of [Reduced](Reduced.md) at a large fixed $C$. In particular $L_0\le L\le C^{1/(p+1)} L_0$ and $N=a/L$.

If $d\ge2$, put $F=(b-N)d/|\alpha|<1$ and let $J=L(d)=O_r(d)$ be the common rectangle step from [Algebra, Sections 3–4](Algebra.md). For $\alpha_{r+1}=\rho_{r+1}=0$, use the differences
\[
                 \rho_i-\rho_{i+1}
                    =J\left\lfloor F(\alpha_i-\alpha_{i+1})/J\right\rfloor .
\]
This is a multiplier at $m=|\rho|/d=b-N+O(1)$ sites. The remainder $\tilde\alpha=\alpha-\rho$ is a partition and differs from $(1-F)\alpha$ by $O_r(d)$ per coordinate. Its size is $(b-m)d+|\gamma|$ so its normalized proportions still tend to $x$. Put $\tilde\gamma=\gamma$. If $d=0$ use the generator $1$ in the site space $E_0$ to the power $m=b-\lfloor N\rfloor$ in its symmetric algebra. Both labels remain unchanged.

For $d=1$, [Degree one, Section 3](Degree-one.md) gives a multiplier at $m=b-N+O(1)$ sites, leaving $\tilde\alpha/|\tilde\alpha|\to x$ and $\tilde\gamma/a\to y-y^*>0$ entrywise. These new limits are independent of $C$. In all three cases choose $C$ sufficiently large for the limiting lists and then pass to any further subsequence with $d/D$ convergent. The multiplier and [Reduced, (1)](Reduced.md) give
\[
              T\ge M_{b-m}^+(\tilde\alpha,\tilde\gamma)
                                                  \ge\exp(c_1 N)
\]
for some $c_1>0$. The integer degree identity holds since the multiplier is in $\operatorname{Sym}^m E_d$. This excludes any subsequence contradicting the second assertion of (1). Both estimates are asymptotic, with no claimed effective onset.
