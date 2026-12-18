# A local integral with the count phase coupled to one coordinate

Use the setting of [Tilt](Tilt.md), and write $N=a/L$, so $N\gtrsim\sqrt a$ and $R/L\gtrsim\sqrt R\to\infty$. The estimates in Sections 1 and 2 hold also with $w$ replaced by any point on the segments to the group averages in that note. Only the exact means (3) there are specific to the critical point.

## 1. Angular coordinates and moments

For $u\in\mathbb N^d$, $|u|\le f$, use the independent Bernoulli variables $J_u$ with probabilities $\pi_u$ from Tilt. Define
\[
  C_u=(w\cdot u-\tau,\ 1,\ (u_i/R_i)_{i>1}),\qquad
  \Sigma=N^{-1}\sum_u\pi_u(1-\pi_u)\, C_u C_u^{\mathsf T}.
\]
Uniformly for each fixed $j\ge0$,
\[
 \sum_u\pi_u(1-\pi_u)
       (1+|w\cdot u-\tau|+\sum_i u_i/R_i)^j\le C_j N .              \tag{1}
\]
Indeed $\pi_u(1-\pi_u)\le e^{-|w\cdot u-\tau|}$. The interval count in Section 2 of Tilt applied to intervals of length $1/L$ gives the result by summing polynomial factors against exponential decay, since $L/R$ is bounded and $\sum_i u_i/R_i\le C(1+|w\cdot u-\tau|)$.

At $z=e^{\tau+i\phi_0}$, $X_i=e^{-w_i+i\phi_i}$ make the change of variables
\[
 \phi_1=w_1s/\sqrt N,\qquad
 \phi_i=(w_i s+y_i/R_i)/\sqrt N\ (i>1),\qquad
 \phi_0=(-\tau s+y_0)/\sqrt N .                                    \tag{2}
\]
Take $v=(s,y_0,y_2,\ldots,y_d)$ and use the box with
\[
    |w_1s|,\ |y_0|,\ |y_i|/R_i\ \le\pi\sqrt N\quad(i>1).
\]
This is a fundamental domain in the original phases, by first taking the first spatial phase and then an interval of length $2\pi$ for each other phase. The absolute Jacobian is
\[
                       J=w_1N^{-(d+1)/2}\prod_{i>1}R_i^{-1}.
\]
The phases in a single factor are $\phi_0+u\cdot\phi=C_u\cdot v/\sqrt N$. Centering each factor gives the characteristic function
\[
 \Phi(v)=\mathbb E\exp\left(i\sum_u(J_u-\pi_u) C_u\cdot v/\sqrt N\right).
\]
For $v$ in compact sets, (1) and the third-order Taylor bound yield
\[
                  \Phi(v)=e^{-v^{\mathsf T}\Sigma v/2}+o(1).        \tag{3}
\]
For example compare each centered variable with its centered normal of the same variance. Their third absolute moments are at most a constant times the Bernoulli variance before scaling, and telescoping products of characteristic functions gives $O(\|v\|^3/\sqrt N)$.

## 2. Decay on the full domain

We prove that for some $\kappa>0$,
\[
       |\Phi(v)|\le\exp[-\kappa\min(N,\|v\|^2)],
                      \qquad \kappa I\le\Sigma\le C I.             \tag{4}
\]
Use the lists of the last $d-1$ coordinates in Section 3 of Tilt. There are $\asymp a/R$ lists. At each list take a consecutive interval of $\asymp R/L$ nonnegative integers $u_1$ within distance $C R/L$ of $u_1^*$. Such an interval exists also for bounded $L$ since then $|u_1^*|=O(R)$ and $R/L\asymp R$. These modes satisfy $|u|\le f$ for large $a$ and have probabilities bounded away from zero and one. There are $\asymp N$ of them. The negative log modulus is at least a fixed positive multiple of the sum of $|1-e^{i(\phi_0+u\cdot\phi)}|^2$ there, since the squared modulus of a Bernoulli factor is $1-\pi_u(1-\pi_u)|1-e^{i(\phi_0+u\cdot\phi)}|^2$.

On any block of $M\ge2$ consecutive integers and for $|\psi|\le\pi$, the modulus of the mean of $e^{ij\psi}$ is at most $1-c_0\min(1,M^2\psi^2)$ for an absolute $c_0>0$. To verify this, for $M|\psi|\le 1$ average $1-\cos((j-k)\psi)$ over all pairs. For $M|\psi|\ge 2\pi$ use the geometric series and $|\sin(\psi/2)|\ge|\psi|/\pi$. On the intervening compact interval, as $M\to\infty$ the modulus converges uniformly in $M|\psi|$ to $|\sin(M\psi/2)/(M\psi/2)|<1$ there. The finitely many smaller $M$ have strict inequality by compactness.

Apply the block bound with $\psi=\phi_1$ within each list. The mean squared chord is bounded below by a multiple of $\min(1,s^2/N)$. For $|s|\le\sqrt N$ replace $u_1$ in each phase by its real center $u_1^*$. This costs $O(|s|/\sqrt N)$ in each chord. Consequently the mean squared chord after replacement is at most a constant times its original value, using the bound just proved. The new phases are exactly
\[
                       (y_0+\sum_{i>1}y_i u_i/R_i)/\sqrt N .
\]
All lists can be taken at equal weight, since the block sizes are comparable. On the subbox with zero bounded coordinates use the block bound in each diverging direction to control $\min(1,y_i^2/N)$ for each such $i$. Comparing phases between the zero and each unit choice on the bounded coordinates controls $|1-\exp(iy_i/(R_i\sqrt N))|^2$ there. This is at least a constant times $y_i^2/N$ since $R_i$ is bounded and the angle lies in $[-\pi,\pi]$. Finally remove the spatial phases on the subbox with bounded coordinates zero by the triangle inequality, using $u_i/R_i=O(1)$. If any $|y_i|\ge\sqrt N$ the bound is already sufficient. Otherwise this comparison bounds $y_0^2/N$ by a constant times the same average, since $|y_0|\le\pi\sqrt N$. This proves the decay bound in (4). The lower covariance bound follows by the quadratic expansion at the origin. The upper one follows from (1).

Thus the integral of $|\Phi|$ times any polynomial in $\|v\|$ has uniformly negligible tails as the cutoff increases. Outside radius $\sqrt N$ this uses polynomial volume and diameter of the full domain, and $N\gtrsim\sqrt a$.

## 3. Averaging the real tilts of close rows

Start at the critical point and pass to subsequences. Put two indices in the same group if
\[
                  \min(R_i,R_j)\sqrt N\,|w_i-w_j|=O(1).
\]
Take limits of these quantities in $[0,\infty]$. Grouped scales are comparable by $w_i R_i\asymp L$ and $N\to\infty$. Hence this is an equivalence relation, with consecutive groups since the prices are ordered and all intermediate scales are comparable. Use $r_g=\max_{i\in g} R_i$. Replace $w_i$ within each group by their arithmetic mean $\bar w_i$. Let $\bar\mu_i$ be the analogous group average of $\mu_i$. Write $\bar\pi_u$ for the new probabilities.

One has
\[
 \begin{split}
   |\mu_i-\bar\mu_i|&=O(r_g\sqrt N) \quad(i\in g),\\
   \sum\bar\pi_u-n&=O(1),\\
   \sum\bar\pi_u\,u_i-\bar\mu_i&=O(R_i),\\
   \sum\bar\pi_u(\bar w\cdot u-\tau)
                           -(\bar w\cdot\mu-\tau n)&=O(1).        \tag{5}
 \end{split}
\]
To see this, expand the expectations at the averaged point toward the critical one. Along that segment the change in each log odds is $O(\sum_i u_i/R_i)/\sqrt N$. For the observables $1$, $u_i/R_i$, $\bar w\cdot u-\tau$, the first derivative of the sum is $O(\sqrt N)$ and the second is $O(1)$ by (1), using $|\pi''|\le\pi(1-\pi)$ in log odds. This proves the first bound by equal means within groups at the averaged point. For each invariant observable the first derivative there vanishes, since the displacement sums to zero in each group and the product is symmetric. Use this for $1$, the sum of $u_i/r_g$ within a group, and $\bar w\cdot u-\tau$ with the bar fixed. This gives the other bounds, using (3) of Tilt at the critical point.

In (2) now use $\bar w$. Against a phase with prescribed slopes $(n,\bar\mu)$, after centering the factors by $\bar\pi_u$ the remaining exponential is $1+o(1)$ on compact $v$ by (5). The same is true if the site slope is changed by a bounded integer and $L\le\log^2 a$, because $|\phi_0|=O((1+L)\|v\|/\sqrt N)$. This step uses the last estimate of (5) directly. Separate coordinate bounds there alone would lose a factor of $L$ in the first sheared direction.
