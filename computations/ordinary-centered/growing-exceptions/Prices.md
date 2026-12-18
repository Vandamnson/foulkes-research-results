# Prices on both active alphabets

Assume (1), (2) in [the main proof](Theorem.md). The main prices are $w_i$, on coordinates with means bounded below, and the small active prices are $v_j$, on growing entries $p_j=o(a)$. We prove the properties used for the local calculation.

## 1. Minimization

Minimize the strictly convex function
\[
 \mathcal F(\tau,w,v)=
     \sum_{(u,l)\in\mathcal U_f}\log(1+e^{\tau-w\cdot u-v\cdot l})
                  -\tau n+w\cdot\mu+v\cdot p
\]
in the compact box
\[
              |\tau|\le a,\qquad a^{-1}\le R_iw_i,\ v_j\le a ,
\]
where the lower and upper bounds hold on both price lists. Absolute convergence with every fixed number of derivatives follows on neighborhoods of the box by geometric decay for each $a$. The origin and unit vectors of the mode set give strict convexity. At the minimum $\mathcal F\le C a$ by testing $\tau=0$, $w_i=1/R_i$, $v_j=1$. Define
\[
     L=\max(1,|\tau|,\max_i R_i w_i),\qquad
     h=\tau/L,\quad W_i=w_i/L,\quad V_j=v_j/L .
\]
The following estimates hold:
\[
 \begin{gathered}
        W_i\asymp 1/R_i,\qquad V_j\gtrsim1,\qquad L=O(\sqrt R),\\
        h\gtrsim1\quad\text{on subsequences with }L\to\infty .
                                                                    \tag{1}
 \end{gathered}
\]

For the lower bounds first ignore the small terms of the linear part, which are nonnegative. If $L$ diverges then $nh/a\ge\sum_i W_i\mu_i/a-O(1/L)$ gives $\liminf h>0$ by the definition of $L$ and $\mu_i/(aR_i)\asymp1$. Use the box argument in [the preceding tilt proof](../exterior-boundary/Tilt.md). If $R_i W_i\to0$ then for arbitrary fixed $B$ the box of main coordinates with side $B R_i$ in this direction and $\delta R_k$ in all others gives $\gtrsim B a$ log terms of size $\gtrsim L$ at small fixed $\delta$. Take all small coordinates zero. The box lies below the cap eventually. For bounded $L$ the same argument gives a positive lower bound on each summand. The objective bound precludes both possibilities. If instead $V_j\to0$, take the box with main sides $\delta R_i$ and let $0\le l_j\le B$ with all other small coordinates zero. This gives the same contradiction for either sign of $\epsilon_j$.

For $t=W\cdot u+V\cdot l$ the number of points of the full lattice orthant with $t\in[x,x+y]$, $0<y\le1$, is
\[
                    O\big(a(1+|x|)^{d+e-1}(y+1/R)\big).
\]
Indeed all coordinates except the first have the previous box bounds, now with $l_j\le C(1+|x|)$, and the first has at most $C(1+yR)$ choices. The $n$th cheapest price is bounded using only the main coordinates. Hence all $n$ cheapest points have total degree $O(R)=o(f)$, and (2) of the main proof gives
\[
                 W\cdot\mu+V\cdot p-\Omega_n(W,V)\gtrsim a/R .
\]
Apply the radial derivative at the minimum, admissible inward since the lower constraints are inactive. As in Section 2 of the preceding tilt proof,
\[
 \begin{split}
 0&\ge W\cdot\mu+V\cdot p-hn
           +\sum_{\mathcal U_f}\frac{h-t}{1+e^{L(t-h)}}\\
  &\ge W\cdot\mu+V\cdot p-\Omega_n(W,V)-C a(L^{-2}+(LR)^{-1}).
 \end{split}
\]
The error follows by summing $|t-h|e^{-L|t-h|}$ using the interval bound. This proves (1).

Every small price satisfies $v_j\le\tau+\log(C a/p_j)$ at the minimum. In fact even at the upper face
\[
         p_j\le\sum_{\mathcal U_f} l_j\pi_{ul}
                  \le C a e^{\tau-v_j},
        \qquad \pi_{ul}=(1+e^{w\cdot u+v\cdot l-\tau})^{-1},
\]
by the derivative sign, geometric summation, $w_i\gtrsim1/R_i$, $v_j\gtrsim1$. Thus no upper constraint is active. The equations are
\[
               \sum_{\mathcal U_f}(1,u,l)\pi_{ul}=(n,\mu,p).       \tag{2}
\]
The ordered entries of the positive alphabet have nondecreasing prices, as do the deficit entries, by pairing modes under transposition within each alphabet.

## 2. Separating main and small entries

At bounded $L$, $v_j\to\infty$ for every small entry. Otherwise take $l$ the corresponding unit vector and $u_i\le R_i$ to get $\gtrsim a$ contribution to its prescribed sum, impossible since $p_j=o(a)$. At diverging $L$ we have
\[
                   \tau-\max_i w_i\gtrsim L,\qquad
                        (\tau-v_j)_+=o(L).                        \tag{3}
\]
For the first assertion only bounded $R_i$ need checking. If $W_i\ge h-o(1)$, all points with $u_i>0$ have $t\ge h-o(1)$. Those with $t\le h+\delta$ contribute at most $C a(\delta+1/R)$ to the mean for each fixed small $\delta>0$, using $u_i=O(1)$ there. The others give $o(a)$ by the interval count with exponential decay. This contradicts $\mu_i\gtrsim a$ on letting $\delta$ decrease. For the second assertion, if $\tau-v_j\gtrsim L$, take $l$ equal to the $j$th unit vector and $u_i\le\delta R_i$ with $\delta$ sufficiently small. Again $p_j\gtrsim a$ would follow. In particular all small prices diverge and are separated from every main price by a difference tending to infinity.

When $c\to\infty$, a new deficit coordinate $p_j=c$ satisfies
\[
                              \frac{c v_j}{L+\log a}\longrightarrow\infty .         \tag{4}
\]
Indeed $v_j\gtrsim L$ suffices if $L\ge\log a$ or $c\ge\sqrt a$. In the remaining case use the modes with $l$ equal to that unit vector and $u_i\le R_i/L$. There are $\gtrsim a/L^d$ of them, and $\tau$ is bounded below. Thus $c\gtrsim e^{-v_j}a/L^d$ implies $v_j\ge(\log a)/3$ for large $a$.

## 3. Changing the cap

At all complex phases on these radii and for any fixed nonnegative integer $h_0$, the product of factors in $P_{f+h_0}$ outside $P_f$ is $1+o(1)$ uniformly. The total modulus of the added monomial arguments is at most
\[
                  C(a/R)\exp(L-\kappa L a/R)=o(1).
\]
On a specified layer the first coordinate is determined. The positive degree is at least $f$, so one can reserve half the exponential decay and sum over the other coordinates, including the small axes at bounded geometric cost. This remains true after deleting any small deficit coordinates. The same estimates hold at changes of the main prices by $o(1/R_i)$ and small prices by $o(1)$.
