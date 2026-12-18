# Main integral with fewer pure sites

Use the [theorem notation](Theorem.md) and put $\epsilon=(-1)^c$. Use the pure product and main Weyl multiplier
\[
  \mathcal P_F(z,X)=\prod_{|t|\le F}(1-\epsilon z X^t)^{-\epsilon},
      \qquad D(X)=\prod_i(1-X_i)\prod_{i<j}(1-X_j/X_i).
\]
With $z=e^\tau$, $X_i=e^{-w_i}$, solve for expected count $n$ and spatial totals $\mu_i$ by differentiating the log product at $F=f$. A mode of argument $y=zX^t$ has mean $y/(1-\epsilon y)$, with Bernoulli occupations for $\epsilon=-1$ and geometric ones for $\epsilon=1$. The estimates below are on convergent subsequences.

## 1. Price scales

**First case.** For $P\asymp a$ and the price inequality (1) of Theorem, use [Tilt](../exterior-boundary/Tilt.md) and [Phases](../exterior-boundary/Phases.md). The arguments use only $n/a\to1$, $f/a\to1$ and (1) of Theorem, with the given bounds on the $R_i$. In particular the cost of the $n$th cheapest vector with prices comparable to $1/R_i$ is still bounded, so (1) gives the needed excess $\gtrsim a/R$. No step in those two proofs uses boundedness of $n-a$ or $f-a$ except for the optional final change of slope or cap. We treat such changes separately here. In their notation
\[
      L=\max(1,|\tau|,\max_i R_iw_i)=O(\sqrt R),\qquad
      w_i\asymp L/R_i,\quad N=a/L,\quad \tau-\max_i w_i\ge-C .
\]
In particular $N\gtrsim\sqrt a$.

**Second case.** At $P/a\to\infty$ set $L=1$, $N=a$. We use
\[
                e^\tau\asymp a/P,\qquad w_i\asymp1/R_i .           \tag{1}
\]
To justify this write $\tau=\log(a/P)+t_*$ and $w_i=k_i/R_i$. Take limits $h_i=\lim1/R_i$, $v_i=\lim\mu_i/(aR_i)>0$. For the spatial coordinates $u_i/R_i$ let $\nu_i$ be Lebesgue measure on the nonnegative half-line at $h_i=0$, and $h_i$ times counting measure on $h_i\mathbb N$ otherwise. Divide expected count and scaled totals by $a$. With derivatives on a neighborhood of any fixed $t_*,k_i>0$ (allowing arbitrary real $t_*$), these moments converge to the mass and first moments of
\[
                        e^{t_*-k\cdot y}\prod_i d\nu_i(y_i).
\]
Indeed the relative error in replacing each occupation by its argument is $O(a/P)$ and the same geometric sums with polynomial powers bound derivatives. Riemann summation applies with exponentially decreasing tails, and the omitted modes have $\sum u_i/R_i\gtrsim a/R\to\infty$. Choose each $k_i$ so that its normalized marginal has mean $v_i$, possible uniquely by $1/k_i$ or $h_i/(e^{h_i k_i}-1)$. Choose $t_*$ for total mass one. The Jacobian in $t_*,-k$ is positive definite by affine spanning. The limiting equations and derivative convergence give a nearby solution of the actual equations, for instance by a contraction after preconditioning by the inverse limiting Jacobian. The radii lie within the domain of both signs. The prices are nondecreasing by transposition symmetry and monotonicity of the mean.

Use the same phases as [Phases, (2)](../exterior-boundary/Phases.md) but replace $\tau$ in the **angular transformation only** by zero in this second case. Thus the mode vector there has first coordinate $w\cdot u$ and the count phase is $y_0/\sqrt N$. The centered third-moment and covariance estimates in Section 1 there apply with $N=a$ since the sum of the arguments times any fixed power of $1+\sum u_i/R_i$ is $O(a)$, and the ratios on geometric modes are $o(1)$. For the modulus bound in Section 2 take the box $0\le u_i\le\lfloor R_i\rfloor$, containing order $P$ modes. Each has argument comparable to $a/P$, so the negative log modulus is at least a constant times $a/P$ times the sum of squared phase chords on this box for either sign. For the geometric case the expression per mode is $\tfrac12\log(1+y|1-e^{i\phi}|^2/(1-y)^2)$. The block estimate in that section gives the desired decay using the first phase and the other coordinate blocks. Equivalently the real fiber center $-\sum_{i>1}w_i u_i/w_1$ is within $O(R)$ of the first block, sufficient for its chord comparison. This proves the bounds (3), (4) of Phases here too. Averaging close prices proceeds exactly as in Section 3 there, with $w\cdot u$ in the last observable and no $\tau n$ term. The first and second log-odds derivatives of the geometric mean are $O(y)$, as needed for the Taylor bounds.

## 2. What is needed from inversion

Use the averaged radii $x_i=e^{-\bar w_i}$, with the groups of Phases. Put
\[
       G=\prod_i(1-x_i)^{-1}\asymp\prod_i(1+R_i/L).
\]
In the first case
\[
          G\gtrsim\max(R/L,a/L^d)\gtrsim\max(L,a/L^d)
                        \gtrsim a^{1/(d+1)},\qquad G=O(N).
\]
The upper bound uses $R/L\to\infty$. In the second case $G\asymp P$. Thus the assumptions ensure $m/\sqrt N=o(1)$, $m^2/G=o(1)$ and
\[
                         m^2 e^{\max_i\bar w_i-\tau}/G=o(1).       \tag{2}
\]
The last statement uses $e^\tau G\asymp a$ in the second case.

Let $K$ be [Extraction, (1)](../exterior-boundary/Extraction.md) using this pure product, its log objective at the averaged point, and the indicated angular coordinates in each case. The derivation by symmetrization and Gaussian integration in Sections 2–3 there gives the following two conclusions for any additional symmetric multiplier $B(X)$, possibly depending on $a$.

* For any integer $h$ the absolute value of
\[
                  [z^{n+h}X^\mu]\,\mathcal P_f D B
\]
is at most $C K e^{-h\tau}\sup |B|$ on the spatial torus. Indeed the additional count phase has modulus one and does not enter the internal alternation. The normalized angular integral is absolutely bounded after the internal determinants are divided by their differences.
* At $h=0$, if $B$ is uniformly bounded and tends uniformly to one on each compact set of scaled angles, the coefficient is $(1+o(1))K$. This follows from the uniform integrable tails and the positive Gaussian transform there.

The same absolute bound applies with a further symmetric factor depending also on the site angle, with its supremum on both tori. These conclusions use only the fixed $d$ main variables for the alternating integration.

## 3. The two caps

On the additional $q$ layers $f<|t|\le f+q$ one can fix all exponents but the first. Reserving half the exponential decay gives
\[
    \sum_{f<|t|\le f+q}e^\tau x^t
       \le C q\,e^\tau(P/R)\exp(-\kappa L a/R)=o(q).
\]
In the first case $P\asymp a$, $\tau\le L$, and in the second use (1). Every individual added argument is $o(1)$. Thus the additional product on the full torus has modulus at most $\exp(o(q))$ uniformly. This estimate allows $q$ to grow even when $a/R$ diverges very slowly.

For $F=f,f+q$ let $g_{F,\pm}=E_{F\pm1}(x)$. Then $g_{F,\pm}\sim G$ by the geometric tail bound $C G\exp(-\kappa L a/R)$ on omitted monomials. The sharper layer estimate is
\[
       |g_{f+q,\pm}-g_{f,\pm}|
            \le C q G (L/R)\exp(-\kappa L a/R).
\]
Use the same summation with $\prod_{i>1}(1-x_i)^{-1}\le C G L/R$. Consequently even at powers through $m$ the ratio of the two real values tends uniformly to one since $mq/a=o(1)$ and $t e^{-\kappa t}$ is bounded. On compact scaled phase sets $E_{F\pm1}(X)/g_{F,\pm}=1+O(1/\sqrt N)$. Indeed $|\phi_i|\le C\bar w_i/\sqrt N$ there and the sum of $x^u\sum_i \bar w_i u_i$ over the whole orthant is $O(G)$.
