# An upper bound on the tilt from the finite obstruction

Use (1), (2), (3) of [the theorem](Theorem.md). All estimates allow passage to subsequences, with constants depending on the limiting data. In particular $\mu_i/(a R_i)\asymp1$ and $\prod R_i\asymp a$. Take all limits of $1/R_i$ and of ratios of the scales when needed.

## 1. The finite critical point

Minimize
\[
 \mathcal F(\tau,w)=
   \sum_{|u|\le f}\log(1+\exp(\tau-w\cdot u))-n\tau+\mu\cdot w
\]
in the box $|\tau|\le a$, $0\le R_iw_i\le a$. Write
\[
 L=\max(1,|\tau|,\max_i R_i w_i),\qquad
 h=\tau/L,\quad p_i=w_i/L,\quad \kappa_i=p_i R_i.
\]
At a minimum $\mathcal F\le C a$ by testing $\tau=0$, $w_i=1/R_i$ and using geometric summation. We claim
\[
      \kappa_i\asymp1,\qquad L=O(\sqrt R),\qquad
        h\gtrsim1\ \text{ if } L\to\infty .                         \tag{1}
\]

First take limiting $h,\kappa$ and $L$ bounded or tending to infinity. If $L$ tends to infinity then the nonnegative summands in the log product imply
\[
        (n/a)h\ \ge\ \sum_i \kappa_i\mu_i/(aR_i)-O(1/L).
\]
The limiting $h$ is strictly positive by the definition of $L$. If some $\kappa_i$ tends to zero, take a box $0\le u_i\le B R_i$ with $B$ arbitrarily large but fixed, and $0\le u_j\le\delta R_j$ for $j\ne i$. This lies under the cap eventually since $R=o(a)$, and contains at least $c_\delta B a$ points. For sufficiently small fixed $\delta$ the log summands there are bounded below by a fixed multiple of $L$ for large $a$. This contradicts the objective bound, including its linear part, by choosing $B$ large enough. If $L$ stays bounded the same box argument works with a fixed positive lower bound on the log summands. This proves the claims about $\kappa$ and $h$.

## 2. Ruling out a narrow transition

For $t=p\cdot u$, the number of lattice points with $t$ in an interval $[x,x+y]$ of length $0<y\le1$ is at most
\[
               C a(1+|x|)^{d-1}(y+1/R).
\]
The other coordinates are at most $C(1+|x|)R_i$, and the first coordinate is then fixed to an interval of length at most $C R y$. Summing over intervals of length $1/L$ on either side of $h$ gives
\[
 \sum_{u\ge0}|t-h|e^{-L|t-h|}
                       \le C a (L^{-2}+(LR)^{-1}).                 \tag{2}
\]
The $n$ cheapest points for $p$ all satisfy the cap since the $n$th cost is bounded while $f\min p\to\infty$.

At the minimum the derivative in the outward radial direction is nonpositive, as one can decrease the radius. Consequently
\[
 \begin{split}
 0&\ge L^{-1}\left.\frac{d}{ds}\mathcal F(s\tau,sw)\right|_{s=1}\\
  &= p\cdot\mu-hn+\sum_{|u|\le f}\frac{h-t}{1+\exp(L(t-h))}\\
  &\ge p\cdot\mu-\Omega_n(p)-C a(L^{-2}+(LR)^{-1}).
 \end{split}
\]
Indeed the sum differs from $\sum_{|u|\le f}(h-t)_+$ by at most (2), and this latter sum dominates the sum of $h-t$ over the cheapest $n$ points. By [the price bound following (3)](Theorem.md), $p\cdot\mu-\Omega_n(p)\gtrsim a/R$. This proves $L=O(\sqrt R)$. The box constraints are therefore inactive for large $a$.

The Hessian is positive definite because the origin and the unit vectors occur. Hence the minimizer is unique and satisfies, with $\pi_u=(1+e^{w\cdot u-\tau})^{-1}$,
\[
                   \sum_{|u|\le f}\pi_u=n,\qquad
                   \sum_{|u|\le f} u\pi_u=\mu .                   \tag{3}
\]
The symmetry under swapping two coordinates gives $w_i\le w_j$ for $i<j$. Indeed in the second sum the difference of the two means is opposite in sign to $w_i-w_j$, by pairing each point with its transposition.

## 3. Each unit direction remains available

If $L\to\infty$ then
\[
                         \tau-\max_i w_i\gtrsim L .                \tag{4}
\]
For $R_i\to\infty$ this follows from (1). Otherwise pass to limits with $R_i$ bounded. If $p_i$ has limit at least the limiting $h$, all points with $u_i>0$ satisfy $t\ge h-o(1)$. Those with $t\le h+\delta$ have $u_i=O(1)$, and there are at most $C a(\delta+1/R)$ of them eventually for any fixed small $\delta>0$, by the interval bound. Those with $t>h+\delta$ contribute $o(a)$ to $\sum u_i\pi_u$ by $\pi_u\le e^{-L(t-h)}$ and the same bound on successive unit intervals. Letting $\delta$ decrease contradicts $\mu_i\gtrsim a$ in (3).

It follows that, for $L$ diverging, there is a box of lists $(u_2,\ldots,u_d)$ with side lengths comparable with $R_i$ containing both zero and all unit vectors, on which the real point
\[
                 u_1^*=(\tau-\sum_{i>1}w_i u_i)/w_1
\]
is between two fixed positive multiples of $R$, **or** a union of finitely many such boxes with the unit directions added separately. Here is the precise choice, to allow large prices on discrete axes. On each diverging axis after the first take $0\le u_i\le\lfloor\delta R_i\rfloor$ for fixed sufficiently small $\delta>0$. On the bounded axes take all zero, or exactly one unit in total. Equations (1) and (4) give the assertion on this product of an integer box and a finite set. When $L$ is bounded use the same set and $|u_1^*|\le C R$. All these estimates persist after averaging $w_i$ within groups with comparable scales whose differences are $O(1/(R_i\sqrt{a/L}))$.

## 4. Comparing the two caps

For $F=f+O(1)$ and $F\ge f$, on the complex torus at the chosen radii, or at the averaged radii just described, the additional factors of $P_F$ satisfy
\[
                P_F=P_f(1+o(1))
\]
as a product identity, including at zeros of $P_f$. In fact the extra factor itself is the product of $1+zX^u$ on the additional layers, and the sum there of $|zX^u|$ is
\[
         O\left( (a/R)\exp(L-\kappa L a/R)\right)=o(1)
\]
for some constant $\kappa>0$. At each fixed total degree the first exponent is determined by the others. Reserve half the exponential decay for the degree and bound the sum on the other coordinates by $C\prod_{i>1}R_i$. This step keeps the full common cap. Discarding all degrees above $f$ from an infinite product could cost much more when $a/R$ grows slowly.
