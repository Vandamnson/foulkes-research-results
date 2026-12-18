# The pure axis and the remaining sites

Use the label notation of [Theorem](Theorem.md) with
\[
      a\le n,f\le a^{1+o(1)},\quad m=a^{2+o(1)},\quad
      k=a^{1+o(1)},\quad d+1=a^{o(1)}.
\]
Assume the label of $M_{n,f}$ is legal. Take its [homogeneous saddle](../quadratic-scale/Homogeneous.md), with the first radius one. Write $U$ for the second variable, $Y$ for the other $d-1$ variables, and $Z$ for the count. At the real point $(z,u,v)$ put
\[
 \begin{gathered}
       p=-\log u=w/a,\qquad
       1-z\le a^{-\eta}\quad(0<\eta\le1/10\text{ fixed}),\\
       g=n+\binom{d+1}{2}/f,\qquad
       l_1=m+d-1,\quad l_{i+1}=\nu_i+d-1-i\quad (1\le i<d).
 \end{gathered}
\]
The derivatives of $\log P_f$ in $\log Z,\log U,\log Y_i$ are $g,l_1,l_{i+1}$ respectively. Split the degree-$f$ product with first letter one as
\[
 P_f(Z,1,U,Y)=D_f(Z,U)H_f(Z,U,Y),\qquad
 D_f=\prod_{i=0}^f(1-ZU^i)^{-1},\qquad
 H_f=\prod_{\gamma\ne0,\ i+|\gamma|\le f}(1-ZU^iY^\gamma)^{-1}.
\]
Use $J=\partial_{\log z}\log H_f(z,u,v)$ and $L=g-J$.

## 1. Scales

We have
\[
 \begin{gathered}
 w=a^{o(1)},\qquad a^{-1-o(1)}\le1-z,\qquad
     v_1\ge a^{-o(1)},\quad B=\prod_i(1-v_i)^{-1}=a^{o(1)},\\
 J=a^{1+o(1)},\qquad L=a^{1+o(1)},\qquad
          l_{i+1}=a^{1+o(1)}v_i .                                  \tag{1}
 \end{gathered}
\]
The empty mode gives the claimed bound on $1-z$ from $g$. By the conditional upper bound in [Homogeneous, (2)](../quadratic-scale/Homogeneous.md), valid without any distance from the pole, $l_1\le g\min(f,u/(1-u))$. Thus $p\le a^{-1+o(1)}$. Conversely $g\ge(f+1)zu^f/(1-zu^f)$ from the pure axis. Since $1-z\le a^{-\eta}$, we have $1-u^f\ge a^{-o(1)}$. This gives the lower bound on $w$.

The first powers of the axis modes alone have mass $a^{1+o(1)}$, so $z h_f(1,u,v)=a^{1+o(1)}$. By the lower bound in (2) there, which only uses first powers, $v_i/(1-v_i)\le a^{o(1)}$ since $l_{i+1}\le a^{1+o(1)}$. Hence (1) for the $l_{i+1}$ follows by using both bounds and $v_1\ge a^{-o(1)}$ follows from $k$. Under the product of geometric laws on the $\gamma$ indices the mean total degree is $a^{o(1)}$. Restricting to $|\gamma|\le f/2$ retains at least half of $B$, and summing the axis index through $f/2$ proves the bound on $B$. Finally $J\le g$ and the terms at $\gamma=e_1$ already give $a^{1-o(1)}$, as do the axis terms for $L$.

For use below, sums over $\gamma\ne0$ with weights $v^\gamma$ times any fixed power of $1+|\gamma|$ are $a^{o(1)}$ at most. Restricting to $\gamma_i>0$ gives the additional factor $v_i$ by shifting that index down. These statements persist on changing the secondary log radii by $O(a^{-\epsilon})$ each for a fixed $\epsilon>0$. Indeed all individual inverse distances from one are subpower and summing the changes of log geometric factors costs $a^{-\epsilon+o(1)}$.

## 2. The pure count

Let $h$ be a nearest integer to $L$. The identity
\[
  G_f(l;U)=[Z^l]D_f(Z,U)=\prod_{i=1}^f\frac{1-U^{l+i}}{1-U^i}
                  \quad(l\ge0)                                    \tag{2}
\]
follows by splitting the multisets at the last index, giving the Gaussian polynomial recurrence. In particular it has nonnegative coefficients. Define $s(l)=(1-u^l)/(1-u^{l+f})$, so $G_f(l-1;u)/G_f(l;u)=s(l)$. Monotone summation in $i$ gives
\[
         L=p^{-1}\log\frac{1-z u^f}{1-z}+e,\qquad
                       0\le e\le\frac{1}{1-z}.                     \tag{3}
\]
Consequently
\[
   u^h\le a^{-\eta+o(1)},\qquad |s(h)-z|\le a^{-1+o(1)}.             \tag{4}
\]
For the second bound the integral value in (3) has $s$ equal to $z$ exactly. The change in $u^L$ from its integral value is at most $(1-z)pe/(1-zu^f)$ by $1-e^{-t}\le t$, with an additional $O(p)$ for rounding. This remains valid even if the empty mode carries a substantial proportion of the count.

Fix $0<\epsilon<\eta/10$. For $0\le j\le n$ set $l=n-j$. Then
\[
 \begin{aligned}
  G_f(l;u) z^l&\le G_f(h;u) z^h\exp(a^{o(1)}),\\
  G_f(l;u) z^l&=G_f(h;u) z^h
     \big(1+O(a^{-1/2+\epsilon+o(1)}+a^{-\eta+2\epsilon+o(1)})\big)
           &&(|j-J|\le a^{1/2+\epsilon}).                           \tag{5}
 \end{aligned}
\]
The log successive ratios decrease by monotonicity of $s(l)$. At $h$ and its neighbors they have modulus $a^{-1+o(1)}$ by (4), proving the global bound. In the indicated window $|l-h|\le a^{1/2+\epsilon}+2$, so the log ratios change by at most $a^{-1-\eta+o(1)}$ per unit by (4) and differentiation. Summation gives (5).

Also
\[
          G_f(h;u) z^h / D_f(z,u)\ge a^{-O(1)} .                   \tag{6}
\]
This is the central mass of an integer log-concave law with mean $L$ and second moment at most $2L^2+L$ by independence of its geometric occupations. Each side of $h$, including $h$, carries at least inverse polynomial probability. For example $\mathbb E[(h+1-N)_+]\ge h+1-L\ge1/2$ for the count $N$, and similarly $\mathbb E[(N-h+1)_+]\ge1/2$. Use Cauchy–Schwarz and the second moment. Truncate both sides at a sufficiently large power of $a$ by the same moment bound. Each side contains a point of inverse polynomial mass, and log concavity gives (6).

## 3. The pure spatial derivative

In the same window as (5), write $D=\partial_{\log u}$. We need
\[
 \begin{aligned}
       D\log G_f(l;u)&=D\log D_f(z,u)+O(a^{1+o(1)}
                                    +a^{3/2-\eta+\epsilon+o(1)}),\\
       D^2\log G_f(l;u)&=D^2\log G_f(h;u)+O(a^{5/2+\epsilon+o(1)}).
 \end{aligned}                                                       \tag{7}
\]
For the first line compare the continuum products at the matching count. For real $h>0$ one has
\[
 \int_0^f \log\frac{1-u^{h+t}}{1-u^t}\,dt
       =\min_{0<s<1}\left\{-\int_0^f\log(1-su^t)\,dt-h\log s\right\}.
\]
Indeed the minimizer is $s(h)$ by integration, both derivatives in $h$ equal $-\log s(h)$, and both sides tend to zero at $h=0$. Differentiate in $\log u$ at fixed $h$ using stationarity. The Riemann errors for the differentiated left side are $O(1/p)$ by monotonicity of $t/(e^{pt}-1)$. The right side uses $t/(s(h)^{-1}e^{pt}-1)$, bounded by $1/p$ and unimodal by differentiation, with the same error. Replacing $s(h)$ by $z$ costs at most
\[
   a^{-1+o(1)}\sum_{i=1}^f\frac{i u^i}{(1-u^i)^2}\le a^{1+o(1)}.
\]
For the change from $h$ to $l$, each log successive ratio costs $a^{1-\eta+o(1)}$ for the first derivative and at most $a^{2+o(1)}$ for the second by (4). This proves (7).

The second derivative of $\log G_f(h;u)$ is nonnegative by positivity in (2), and at most $a^{3+o(1)}$. The third derivatives of $\log G_f(l;U)$ are bounded by $a^{4+o(1)}$ also on $|\log(U/u)|\le a^{-3/2+\epsilon}$. Indeed (2) has $f$ log differences and for a factor of exponent $i$ the $r$th derivative is bounded by $C_r i^r |U|^i/(1-|U|^i)^r\le C'_r p^{-r}$ there for $r=2,3$.

## 4. The multiplicative constant for one more site

If $w\ge c\log a$ with fixed $c>0$, then with $\eta'=\min(\eta,c)$,
\[
         pJ=\log C_+(v)+O(a^{-\eta'+o(1)}),\qquad
          C_+(v)=\prod_{\gamma\ne0}(1-v^\gamma)^{-1}.              \tag{8}
\]
Indeed in $J$ sum the geometric means $zu^i v^\gamma/(1-zu^i v^\gamma)$ for $0\le i\le f-|\gamma|$. For the full ray $i\ge0$, multiplication by $p$ gives $-\log(1-zv^\gamma)$ with error bounded by $p v^\gamma/(1-v_1)$. Extending to the full ray costs in sum at most $a^{o(1)}u^f$ after multiplication by $p$, by geometric summation with $v/u$ in place of $v$, also for $|\gamma|>f$. Replacing $z$ by one costs $a^{-\eta+o(1)}$. All summations use Section 1.

