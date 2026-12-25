# A multiplicity transition without a condition on the location of the area

We combine [the comparison at a polynomial gap](Proof.md) with an interpolation of the real minimum. The interpolation is used only to study the count radius. The argument is a research draft pending independent verification.

## 1. Statement

Use $S,T$ of [the main proof](Proof.md#1-statements). Let $b=a+g$ with $1\le g=o(a)$, $B=\lambda_2$, $R=a^2/B$, and let $\mu=(\lambda_3,\lambda_4,\ldots)$ have area $D_0$. Suppose
$$
 \begin{gathered}
 R\to\infty,\qquad R=O((\log a)^2),\qquad
        D_0/(a\log R)\longrightarrow\delta\in[1,\infty),\qquad
                \mu_1\gtrsim a/(1+\log R),\\
 \ell(\lambda)\le(1-\epsilon_0)a,\qquad
       \sum_i(\mu_i/a)^2+\sum_j(\mu'_j/a)^2=O(1)                              \tag{1}
 \end{gathered}
$$
for fixed $\epsilon_0>0$ and finite $\delta$. For $a<n\le b$ write
$$
 c_i=\mu_i/n,\quad h_j^0=\mu'_j/n,\quad
 \psi(u)=u-\log(1+u),\qquad \phi(u)=-\log(1-u)-u,
$$
$$
 B_n^*=\frac{D_0}n-\log\frac{n^2}B-\sum_i\psi(c_i)+\sum_j\phi(h_j^0),
       \qquad V(h)=\log\max_{|I|\ {\rm even}}\prod_{j\in I}\frac{h_j}{1-h_j}.
$$
Include the empty subset.

**Theorem 2.** Under (1) eventually $0<S<T$, and
$$
        \boxed{\displaystyle \frac{\log(T/S)}g
            =\frac1g\sum_{n=a+1}^b\max\{V(h^0),B_n^*\}+o(1).}                 \tag{2}
$$
At fixed gap one may evaluate both terms at $n=a$. This drops both conditions in (2) of [the earlier transition](../cycle-roots/Ratio.md#1-statement), including its lower bound on the area away from the two lists. The square sums in (1) allow the number of rows and columns carrying almost all that area to tend to infinity.

## 2. The margin and the count radius

The first row is asymptotic to $a^2$. The [comparison](Proof.md) applies. For the ratio we use each unit step $(n-1,f+1)\to(n,f)$ with $n+f=a+b$, changing only row one. The shape requirements in [the cut calculation](Cut.md#1-notation-and-the-real-estimates) follow directly with $r_*=0$, since $\mu_1=O(a)$ and $D_0=O(a\log R)$. There are no absorbed columns. The bounds on the height keep all deficits of order $a$. For each cut in that section write
$$
  C_i=M'_i/n\quad(3\le i\le t),\qquad H_j=h_j/n,\qquad
     D=D_+=D_0-\sum_{i=3}^t\lambda_i-\sum_{j=1}^m h_j .
$$
Only the positive diagram occurs. For a small color replace $D$ in the mark target by zero, calling the resulting target $D_{\rm L}$. Then $(D-D_{\rm L})/n\le O(a^{-10^5d})$ at final cuts, and zero at the reference cut. In particular
$$
  \sum C_i+\sum H_j+D_{\rm L}/n=D_0/n+o(1),\qquad
     \sum C_i^2+\sum H_j^2=O(1),\qquad H_j\le 1-\epsilon_0 .                  \tag{3}
$$

We check the first inequality of [the exterior margin (8)](../cycle-roots/Proof.md#4-the-real-minimum) directly. The sum of the individual minima $\sum_j\min(h_j,n-h_j)$ is at least $\epsilon_0\sum h_j$. Hence if $D_{\rm L}+\epsilon_0\sum h_j\ge 2a$ it suffices by itself. Otherwise $\sum_{i=3}^t \lambda_i/a\ge(1-o(1))\log R$. Restrict to indices with $v_i=\lambda_i/a\le \exp(-1000)$. The excluded sum is $O(1)$ by the square bound. For the remaining indices sample independent bits of means $v_i/10$, retaining only outcomes with at least $(\log R)/30$ ones. This event has probability $1-o(1)$ by the variance bound, and each retained outcome has probability at most $R^{-30}$. Give axis two independently a uniform exponent from $0$ to $\lfloor B/(10a)\rfloor$. Multiply the resulting **unconditioned restricted** probabilities by $3a$. Each tuple now has mass at most one, since the scalar range has size $\gtrsim a/R$. Exponent sums against mass are at most the available lengths, and total mass exceeds $2a$. For every nonnegative price vector $\pi$, applying $1\le \pi\cdot u+(1-\pi\cdot u)_+$ to each tuple proves $\mathcal C_t\ge2a$. This proves the margin. The capped estimate in (8) uses just the already checked sizes.

Thus [the cut](Cut.md), [tail](Tail.md) and [localization](Local.md) apply to these steps. For the real minimum $P_0$ of the final cut let $z_n$ be its count radius. We have
$$
      \text{old multiplicity}/\text{new multiplicity}=z_n(1+o(1)),             \tag{4}
$$
with both multiplicities positive. To see this, keep the empty-subset row unchanged in the character lists, as in [the earlier count calculation](../cycle-roots/Ratio.md#2-reduction-to-the-count-radius). Compare the old integral divided by $z_n$ with the new integral. The multipliers against the same new integrand on close lists are one and $(z/z_n)$ times the cap ratio including $Y_{\rm old}/Y_{\rm new}$. They agree relatively to $o(1)$ by the displacement bounds, [the localized cap estimate](Local.md#1-short-crossing-degrees-at-the-gamma-point) and $\mathcal E=o(1)$. The count derivative gives $l<n$ on those lists. The nonclose and pole bounds still apply since $\log z_n$ is bounded by a log power. This follows directly from (6)–(7) below at $\theta=1$, whose proof is independent of (4). The discarded high degrees are negligible even after the same rescaling. This proves (4) by the relative integral and the positive lower bound. No comparison with $x^{r_0}$ is made at the unit steps, so $n-a=o(a/R)$ is unnecessary here. For strict comparison one can also use the grouped steps of [the main proof](Proof.md#2-sizes-and-a-step) with this same direct margin, as the cuts exist for both kinds of steps.

## 3. Interpolating the minimum

Use the final positive product before targets, with the variables and first sums of [the cut calculation](Cut.md#1-notation-and-the-real-estimates). Set $p=p_+$, zero for a small color. Write $w_{I,u}=z_I x^u$ for an unmarked site, allowing all scalar exponents in the infinite first sum. For $0<\theta\le1$ replace its full log before targets by
$$
      (1-\theta)L_\infty+\theta A_F
          -\frac1\theta\sum_{I,|u|\le F-|I|}\epsilon_I
                         \log(1-\theta^2\epsilon_I w_{I,u}).                 \tag{5}
$$
At zero take $L_\infty$. Work in log coordinates with strictly positive scalar prices and $\theta^2 z_I<1$ on symmetric subsets. The log including targets is strictly convex, by the spanning site vectors and positive second derivatives in the log weights. We will continue its stationary point from zero to one. No bound on the speed of this continuation is needed.

Write
$$
 \ell=L_\infty/n,\qquad X=1/\alpha,\quad x=e^{-\alpha},\qquad
  d_i=x_i/(1-x_i),\quad r_j=y_j/(1+y_j),\quad
                  Y_0=\prod_{i=3}^t(1-x_i)^{-1}.
$$
Here $d_i$ is a geometric mean exponent, unrelated to the exponent $d$ in the size division. At $\theta=0$ the solution has
$$
   \ell=1,\qquad x/(1-x)=B/n,\quad d_i=C_i,\quad r_j=H_j,\quad p=D_{\rm L}/n.
$$
For all these parameters the count radius is given by
$$
          -\log z=p-\log(n\ell(1-x))+\log Y_0-\sum_j\log(1-r_j).              \tag{6}
$$
By (1) and (3) the initial $-\log z$ is $D_0/n-\log(n^2/B)+O(1)$, with lower bound $-o(\log R)$. This uses the square sums to bound all corrections of order two and higher.

Fix a large constant $L$ exceeding $10(1+\delta)$ and ten times the uniform bound for $1+\sum C_i^2+\sum H_j^2$. Continue as long as
$$
\begin{gathered}
  1/2\le\ell\le2,\quad B/(3n)\le X\le3B/n,\quad
      \sum d_i^2+\sum r_j^2\le L,\quad \max r_j\le 1-\epsilon_0/2,\\
   p+\sum d_i+\sum r_j\le L\log R,\qquad z\le R^{1/8}.                        \tag{7}
\end{gathered}
$$
Empty maxima are zero. All inequalities are initially strict. We show that all solutions within these bounds satisfy them with slack, uniformly as $a\to\infty$.

**First weights.** In the unrestricted product the second exponent, later exponents, bits and marks are independent geometric, geometric, Bernoulli and Poisson variables. The cap removes an $O(\exp(-c_0 R))$ fraction of total mass and of each positive first moment. Under a tilt by $\alpha/2$ the second-axis factor is bounded, the remaining cost is $\exp(O(\alpha L\log R))$ by (7) and bounded $d_i$, and the tilted first moments are within constant factors. Use $F-m\sim a$ and $\alpha\gtrsim R/a$. This argument holds also conditional on a bit subset.

**Higher powers.** Let $q_I$ be the extra count divided by $n$ on an even subset with $\theta^2 z_I>1/2$ from unmarked terms with all later scalar exponents zero. Explicitly it sums $\theta w(\theta^2 w)/(1-\theta^2 w)$ over those levels and divides by $n$. Put $q_I=0$ otherwise. These corrections are nonnegative. For all remaining sites the absolute error of the unmarked occupation from its first power in (5) is at most $C_L w_{I,u}^2$. Indeed at a positive later exponent the symmetric denominator stays bounded away from zero by the bound on $d_i$, and the exterior denominator is at least one. The unrestricted sum of squares satisfies
$$
   \frac{z^2}{1-x^2}\prod_{i=3}^t(1-x_i^2)^{-1}\prod_j(1+y_j^2)
                          \lesssim_L X R^{1/4} ,
$$
allowing constants also depending on $\epsilon_0$. The products are bounded by (7). The same sum with a later exponent or bit as multiplier costs an additional $O_L(d_i)$ or $O_L(r_j)$ respectively, and with the second exponent costs $O(X)$.

The exceptional even subsets are bounded in number and cardinality independently of $a$ and $\theta$. To verify this, each bit with $y_j>1$ has bounded odds, and there are boundedly many of them by (7). Since the empty subset is symmetric, $\theta^2z<1$. Thus a subset meeting $\theta^2 z_I>1/2$ can use only odds bounded below by a fixed positive constant, again bounded in number. Their extra contribution to the target on axis two is $O(R^{1/16}X^2)$ in total. each level $l\ge1$ gives at most $C l x^l/(1-x^l)$ since $\theta$ is bounded away from zero when $z$ is bounded, and in general at most $C R^{1/16}l x^l/(1-x^l)$ since $1/\theta\lesssim R^{1/16}$ on an exceptional subset. Accordingly we use the uniform bound $O(R^{1/16}X^2)$, sufficient below. Level zero contributes zero to this moment.

### 3.1. Closing the continuation

Put $\Delta=R^{-1/2}$, $q_j^*=\sum_{I\ni j}q_I$, $Q=\sum q_I$ and $U_q=\sum_j q_j^*$. At a solution the estimates above give
$$
 \begin{aligned}
      1&=\ell+Q+O(\Delta),& B&=n\ell X(1+O(\Delta)),\\
      C_i&=\ell d_i(1+O(\Delta)),&
             H_j&=\ell r_j(1+O(\Delta))+q_j^*,\\
      D_{\rm L}/n&=\ell p(1+O(\Delta)),& 0&\le U_q\lesssim Q .
 \end{aligned}                                                               \tag{8}
$$
For the scalar mean use $x/(1-x)=X+O(1)$, with $1/X=o(\Delta)$. For a small positive target the error in (8) is relative to its unrestricted mean, by the weighted square estimates. The exceptional levels have no later exponents or marks. The sum of all weighted errors on later coordinates and marks is $O(\Delta L\log R)=o(1)$.

Combine (6) and (8), using (3), to get
$$
 -\log z=\frac{D_0}{n\ell}-\log\frac{n^2}B-2\log\ell-\frac{U_q}{\ell}
                  -\sum_i\psi(C_i/\ell)+\sum_j\phi(r_j)+o(1).                \tag{9}
$$
Both correction sums are bounded by (7) and (3). If $Q=0$ then $\ell=1+O(\Delta)$. If $Q>0$ then $-\log z$ is bounded above by a constant by the lower bound on one $\theta^2 z_I$ and the bounded product of positive odds above one. Equation (9) implies $D_0/(n\ell)-\log(n^2/B)\le O(1)$. Since $\delta\ge1$ and $\ell\le1+O(\Delta)$, this forces $\ell=1+o(1)$ along any such subsequence. Consequently $Q,U_q=o(1)$ throughout, and $-\log z\ge-o(\log R)$ by (9). Now (8) gives $X\sim B/n$, $\sum d_i^2+\sum r_j^2\le(1+o(1))(\sum C_i^2+\sum H_j^2)$, $\max r_j\le1-\epsilon_0+o(1)$ and $p+\sum d_i+\sum r_j\le(\delta+o(1))\log R$. This proves all the required strict improvements in (7).

For each sufficiently large fixed $a$, these estimates permit continuation to $\theta=1$. Indeed all scalar prices and included mark variables remain inside their domains, with log coordinates bounded for that fixed $a$ by the positive targets in (8). The count radius is bounded below by (6). A bit with $r_j$ tending to zero cannot contribute to an exceptional subset by the fixed lower bound on its odds there. Hence (8) and $H_j>0$ keep all bit coordinates finite too. A symmetric pole at positive $\theta$ would give unbounded count in (5) at level zero, impossible at a stationary point. Thus continuation at the supremal parameter follows by compactness and the positive definite Hessian, using the removable series at zero. The uniform slack just proved precludes exit from (7). Strict convexity identifies the resulting point at one with $P_0$.

## 4. Evaluating the transition

At $\theta=1$ the vectors $(r_j)$ and $(H_j)$ differ by $o(1)$ in Euclidean norm by (8) and $U_q=o(1)$. By Cauchy–Schwarz and the derivative bounds $|\psi'(v)|\le v$ for $v\ge0$ and $|\phi'(v)|\lesssim v$ on $[0,1-\epsilon_0/2]$, (9) becomes
$$
               -\log z_n=B_n^*+(1/\ell-1)D_0/n+o(1).                         \tag{10}
$$
In fact the shifts in the retained lengths and heights are $O(t/n)$ per entry, and the omitted square sums are $O(a^{-\sigma}\log R)$ since the omitted sides are at most $1.1H$. The even maximum changes by $o(1)$ as well because the positive log odds are bounded in size and number. One can choose an optimizer with at most one further index and with no log odds below minus the sum of the positive ones. Thus any needed coordinates lie in a fixed compact subinterval of $(0,1)$, and the maximum is continuous under these sup norm perturbations, including padding by zeros.

The constraint gives $-\log z_n\ge V(h^0)-o(1)$. Away from the even poles the exceptional-level correction to count is $O(X/n)=O(1/R)$ by summing their geometric series with a fixed denominator bound. Then $\ell=1+O(\Delta)$ and the extra term of (10) is $o(1)$. If the largest even weight approaches one then $-\log z_n=V(h^0)+o(1)$, and the extra term is at least $-o(1)$ since $\ell\le1+O(\Delta)$. The two alternatives prove the maximum in (2) by subsequences. These arguments apply to every sequence of allowed steps, so summing the logs of (4) proves (2). For fixed $g$, changing $n$ to $a$ costs $O((1+\log R)/a)$ in the linear and logarithmic terms, $O(1/a)$ in the corrections by the square sums and $o(1)$ in the maximum by the continuity argument. $\square$

## 5. All the mass in the retained rows

For example take $g=1$, $B=\lfloor a^2/\log a\rfloor$, $L=\log R$, and $m=\lfloor L^2/4\rfloor$. Let $\mu$ consist of $m$ equal rows of length $\lfloor a(L+\beta)/m\rfloor$ for fixed real $\beta$. Fill the first row to the required total. Then $D_0/a=L+\beta+o(1)$, the row square sum tends to four and the column square sum tends to zero. The largest individual fraction in each direction tends to zero, so $V=0$ and (2) gives
$$
                        \lim_{a\to\infty} T/S=\max(1,e^{\beta-2}).
$$
The entire diagram below the second row lies in the retained rows eventually. In particular the previous residual-area hypothesis fails for every fixed positive choice of its exponent.
