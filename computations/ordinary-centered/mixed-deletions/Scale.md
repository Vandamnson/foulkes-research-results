# Adjusting the size bound to the retained rows

The [main result](Theorem.md) has a refinement using the same numerical scale as [the fixed-prefix calculation](../arbitrary-leading-rows/Scale.md). Here the number of unrestricted leading rows can grow with $a$. All statements are subject to review of that main argument.

## 1. Statement

Take $m=\lambda_2>a$ and $r\ge2$. Use $D=m-a-1$, and put
\[
   \theta_i=\max(\lambda_{i+1},\min(\lambda_i,D))\quad (2\le i\le r),
\]
where only in this formula we set $\lambda_{r+1}=0$. These are the parts left by the greedy horizontal deletion of $a+1$ boxes from the prefix below the first row. Define
\[
   L=\prod_{i=2}^r\max(1,\theta_i/L),\qquad
   A_r=\min(a,\max(\sqrt m,L)).
\]
This means the unique positive solution in $L$, equivalently the maximum of one and
$(\prod_{i=2}^{j+1}\theta_i)^{1/(j+1)}$ over $1\le j\le r-1$. Indeed the right side of the root equation is the maximum of the corresponding prefix products divided by the powers $L^j$ and is nonincreasing.

**Refinement for review.** For each fixed $\delta>0$ there are $\kappa>0$ and $a_0$ such that for all $b\ge a\ge a_0$ and $2\le r\le a^\kappa$,
\[
     m>a,\qquad\sum_{i>r}\lambda_i\le a^{-\delta} A_r
                          \quad\Longrightarrow\quad S\le T .        \tag{1}
\]
At $m\le a$ the comparison holds without a tail condition since the source vanishes above height $a$ and the degree argument applies up to that height. At $m>a$ increasing $r$ increases $A_r$ weakly by the displayed formula, so one may use the largest allowed integer. All estimates are asymptotic.

## 2. Proof

As before take $0<\delta\le1/10$ and assume a sequence of failures with $r=a^{o(1)}$. If $A_r/A\le a^{\delta/2}$ on a subsequence, apply [Theorem](Theorem.md) with parameter $\delta/2$ since its cut eventually exceeds $r$. Thus we may suppose
\[
       A_r>A a^{\delta/2},\qquad A=\sqrt m,\qquad
            m<a^{2-\delta},\quad L\ge A_r .
\]
There is a simple upper bound $L\le\max(\sqrt m,k)$, since each product of length $j$ is at most $m k^{j-1}$ with the length-one bound $m$. Hence $k\ge A_r>A a^{\delta/2}$. In particular $r\ge3$. The short second-row and degree reductions at the start of [Strip](Strip.md) are unchanged since $p_r\le a^{1-\delta}$, where $p_r=\sum_{i>r}\lambda_i$. If $a<m\le3a/2$ and the finite cancellation does not already apply, $k\ge a^{1-o(1)}$ as there.

Use Strip with $\omega=\delta$, $\sigma\le\delta/100$, $\epsilon=\delta/6$ and change **only** the cut scale to $U=A_r a^{-\delta/2}$ and the start of the crossing interval to $u=A_r a^{-\epsilon}$. The bounds in (1) of Strip hold on the new cut. Both $m,k$ are retained since $k\ge A_r$. We prove the stronger mass bound needed for this substitution.

On the path $z=z_0(u)\to1$, write $d$ for the number of retained rows below the first and use $\ell_j(u)$ of Strip. Then
\[
                           \ell_j(u)\ge\theta_{j+1}\qquad(1\le j\le d).
\]
For $j<d$ this follows by increasing $D$ to $D+u$. At $j=d$ the next part in the original prefix, when present, is at most $2U<D+u$, so setting that next part to zero has no effect at the new threshold. The removed prefix parts $\theta_i$ for $i>d+1$ are all at most $2U<A_r$.

The pure spatial solution has $M\ge\sqrt m\,a^{-o(1)}$ as before. Hence the pure upper bound of [Prices](../growing-height/Prices.md) gives $\ell_j(u)\le C_1 M y_j$ with a fixed constant $C_1\ge2$. If $C_1 M<A_r$, then
\[
  M=z\prod_{j=1}^d(1+y_j)
    \ \ge\ \frac12\prod_{i=2}^r\max(1,\theta_i/A_r)
    \ \ge\ \frac12 A_r .
\]
The first inequality uses the omitted factors being one, and the second uses $A_r\le L$. This contradicts $C_1 M<A_r$. So the mass is at least $A_r/C_1$. During interpolation by $t\log K_\nu$ the same proof holds while $M\ge A_r a^{-\epsilon}$, since $p/M\le a^{-2\epsilon+o(1)}$ there and the extra slopes are at most $p a^{o(1)}y_j$. Increasing $C_1$ once gives the same lower bound throughout. This proves the needed continuation and ensures $g>u$ at the new left endpoint.

In Case II of Strip, while the count is at least $n$ we have $M\gtrsim n/\log a\ge A_r a^{-o(1)}$. In either case, at and after the crossing and integer retuning the selected $v,M$ are at least $A_r a^{-o(1)}$. All other uses of the scale in Strip are now justified as follows.

* The price and cap bounds still use $\sqrt m$, since $M\ge\sqrt m\,a^{-o(1)}$ and $k\ge a^\sigma\sqrt m$. The residual count and the integral bound use $p=o(u)$ at the crossing.
* The full rank cost is allowed by $s=o(v)$, $d=a^{o(1)}$ and $m/(av)\le(\sqrt m/a)a^{o(1)}\le a^{-\delta/2+o(1)}$. Also $D+v\gg U$ by a power.
* For the sparse center test use (2) of Strip when $x_i\le a^{-\epsilon}$. Otherwise $B x_i\gg U$ because $M\ge A_r a^{-o(1)}$. The size bounds in [Sites](Sites.md) hold since $p/M\le a^{-2\epsilon}$ eventually, and $p\le a^{1-2\epsilon}$. All retained exponents are at least $U$.

Thus the lower bound and the horizontal-strip summation in Section 2 of Strip give $T>S$, contradicting a failure. No change in the shifted singleton or homogeneous arguments is needed.

## 3. Examples

For $h\ge2$ rows of length $a+1$ after the first, $r=h+1$ gives
\[
           L=(a+1)^{(h-1)/h}.
\]
When $h=\lceil\log a\rceil$ this is asymptotic to $a/e$, so any suffix of size at most $a^{1-\delta}$ is allowed eventually, using (1) with $\delta/2$. The first part is filled from the area.

More generally fix $\delta>0$ and take a fixed integer $h>2/\delta$ with $h\ge2$. If $\lambda_{h+1}\ge c a$ for some fixed $c>0$, then at each $r\ge h+1$ the first $h-1$ entries of $\theta$ are at least $c a$. Thus $A_r\ge\min(a,(c a)^{(h-1)/h})$. Applying (1) with $\delta/2$ permits any suffix of at most $a^{1-\delta}$ boxes beyond a growing prefix of length $\lfloor a^\kappa\rfloor$. This condition on $\lambda_{h+1}$ is unnecessary when $m\le a$.

