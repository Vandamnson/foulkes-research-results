# An interval estimate with a varying list of weights

Use (1) of [Theorem](Theorem.md) on a sequence with $b>a$, subpower height, $z$ bounded away from zero, and $(1-z)^{-1}=a^{o(1)}$. We prove $S<T$. Put
\[
 R=b/a,\quad q=b-a,\quad w=-a\log x_1,\quad
             v=(x_2,\ldots,x_d),\quad c_\gamma=v^\gamma .
\]
Our parameters satisfy
\[
 w\le a^{o(1)},\quad B=\sum_\gamma c_\gamma=\prod_i(1-v_i)^{-1}
               =a^{o(1)},\quad v_1\ge a^{-o(1)}.                  \tag{1}
\]
Indeed the spatial slope at index one and (2) of [Homogeneous](Homogeneous.md) imply $y_1=a^{1+o(1)}$. At indices $\ge2$, $y_i\le a^{o(1)}$, with $y_2\ge a^{-o(1)}$ by the third-row assumption. In the independent geometric sums defining $B$ the expected total degree is at most $a^{o(1)}$. Thus restricting it to $\le a/2$ retains at least half the mass. Independently sum the exponent at index one through $a/2$. Since $A_a(x)\le n_*/z=a^{1+o(1)}$, this proves the claim on $B$.

## 1. Discrete and continuous pressures

Set $g(s)=\sum_\gamma-\log(1-s c_\gamma)$, so the entry at $\gamma=0$ is one. For $1\le l\le R$ with $al$ integral and $0<s\le1-a^{-o(1)}$ in the sense that $(1-s)^{-1}=a^{o(1)}$, we have
\[
 \log P_{al}(s,x)=a\int_0^l g(se^{-wt})\,dt+O(a^{o(1)}).           \tag{2}
\]
This holds also for the first two derivatives in $\log s$. For a fixed $\gamma$ the actual sum ranges over $0\le j\le al-|\gamma|$. Extending to $al$ and replacing the sum by the integral costs at most
$C(1+|\gamma|)c_\gamma(1-s)^{-3}$ for each of the three estimates by monotonicity of the summands. Sum using (1). For $q\le a^{\tau/8}$ with $\tau=1/500$, the more precise new-layer formula is
\[
 \log(P_b(z,x)/P_a(z,x))=
                q g(ze^{-w})+O(q(q+1)a^{-1+o(1)}).                 \tag{3}
\]
At degree $a+j$ the new index is $a+j-|\gamma|$ whenever nonnegative. Its rescaled distance from one is at most $(j+|\gamma|)/a$. Sum the derivative bound with (1), bounding the absent indices by the same first moment.

If $w\ge c\log a$ for a fixed $c>0$ then every new layer above $a$ has log cost $O(a^{-c/2+o(1)}+a^{-1+o(1)})$ at the target radii. Split at $|\gamma|=a/2$ and use the first moment in the upper tail. Since $-\log z\ge1-z\ge a^{-o(1)}$, (2) of [Coefficient](Coefficient.md) proves the comparison for $q\le a^{\tau/8}$. For larger gaps apply (1) there and $S\le z^{-a}x^{-\lambda}P_b(z,x)$. Hence we may take $w=o(\log a)$ by subsequences.

## 2. A quantitative gap

Define
\[
 U(l,n)=\min_{0<s<1}\left\{\int_0^l g(se^{-wt})\,dt-n\log s\right\}.
\]
We need
\[
   U(1,R)-U(R,1)\ \ge\ (R-1)a^{-o(1)}.                             \tag{4}
\]
We give the tracking of constants in [the interval argument](../large-leading-rows/Interval.md). During the argument scale all entries other than one by $h\in[0,1]$. Write $s_T,s_S$ for the minimizers at $(1,R)$ and $(R,1)$ and let
\[
         K=\frac{\int_0^R e^{-wt}\,dt}{\int_0^1 e^{-wt}\,dt}.
\]
The pointwise calculation in Sections 1 and 2 of that argument gives $s_T\ge K s_S$, equality of the minima for $h=0$, and nonnegative contributions from each additional entry and each power to the derivative of the gap in $\log h$. All sums converge for each finite input. For $1/2\le h\le1$ one has $s_S\ge1/(1+RB)$ by the count equation. Use just the power two on the entry $h v_1$. Its derivative contribution is at least
\[
     (h v_1 s_S)^2(K^2-K)\int_0^1 e^{-2wt}\,dt .
\]
Indeed the ratio of the length-$R$ integral to the length-one integral at twice the exponent is at most $K$. The last integral is $\ge e^{-2w}$, and
\[
                K-1\ge e^{-2w}\min(R-1,1)
                        \ge (R-1)a^{-o(1)}.
\]
Since $w=o(\log a)$ and $R=a^{o(1)}$, integration gives (4). The bound is uniform down to $R=1$ as a bound on the right derivative. At $R=1$ let $\zeta$ minimize $U(1,1)$. Differentiation of the two minima gives
\[
                -\log\zeta-g(\zeta e^{-w})\ge a^{-o(1)}.           \tag{5}
\]
Here the list and $w$ are held fixed for each such differentiation. The same explicit lower estimate applies when taking $R\downarrow1$.

## 3. Applying the gap

For $q\le a^{\tau/8}$ the integral count at $z$ in length one differs from one by $(q+a^{o(1)})/a$ in absolute value by (2) and $n_*=b+C/a$. Its derivative with respect to $\log z$ is at least the count. Thus $|\log\zeta-\log z|\le(q+1)a^{-1+o(1)}$. The radii still have inverse distance from one bounded by $a^{o(1)}$, so (3), (5) and the relative formula (2) of Coefficient prove $S/T<1$.

For larger $q$ use (2) and the target lower bound to obtain
\[
     \log T\ge-\lambda\cdot\log x+aU(1,R)-a^{o(1)} .
\]
To apply (2) to the source at its interval minimizer, the target interval minimizer has log distance at most $a^{-1+o(1)}$ from $z$ by the same count derivative argument with prescribed count $R$. The source minimizer is no larger by the $K$ inequality. Hence (2) and the positive weight upper bound give
\[
           S\le x^{-\lambda}\exp\{aU(R,1)+a^{o(1)}\}.
\]
Now (4) suffices since $q>a^{\tau/8}$. This proves the interval comparison in every case under the stated hypotheses.

