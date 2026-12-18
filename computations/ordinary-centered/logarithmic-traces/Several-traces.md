# Permutation traces with several leading rows

Use [Allocation-path](Allocation-path.md), with fixed $t\ge2$, $Q=(\log b)^B$ and $B\ge1$ fixed. For initial and subsequent labels let $n$ be the full rank, $r=n-t$ the tail rank, $x=v_r(\tau)$, $\sigma=\sqrt{x}$, $\xi=|\tau|/r$, $F\ge B_r(\tau)$ and $w=x/F^2$. Put
\[
                   m_i=(\alpha_i-\xi)/(n\sigma).
\]
Let $\chi$ denote the action trace of a permutation $\pi$ on the full balanced weight of dimension $K$. Write $k=|\operatorname{supp}\pi|$.

**Proposition.** There is a constant $A_t>4200$ such that for sufficiently large $b$, at any initial $n,a\le b$ satisfying
\[
               w\ge Q^{4101},\qquad x\ge Q^{A_t},
                           \qquad m_t\ge 2/Q,                       \tag{1}
\]
one has $|\chi|/K\le e^{-k(\log b)^2}$ for every $k\ge2$. In particular
\[
                 [s_\lambda]h_n[h_a]=(1+o(1))K/n!>0 .
\]
The implicit onset can depend on $B$. The exponents in the hypotheses give room for the successive estimates and are not optimized.

## 1. One restriction under the balanced law

For a single step of the iteration assume $w\ge Q^{4000}$ and $m_t\ge1/Q$. Use the actual balanced law of Section 4 of Allocation-path to go to $n'=\lfloor n/2\rfloor$ sites, with tail rank $l=n'-t$. Put primes on the new statistics including $m_i'=(\alpha_i'-\xi_l)/(n'\sqrt{x_l})$. If
\[
             Q^{-1}\le\eta\le1/4,\qquad n\eta^3\ge C_t w ,
\]
then except for probability at most $e^{-c_t n/Q^{18}}$,
\[
 \left|x_l/x-1\right|\le Q^{-500},\qquad
 |\xi_l-\xi|\le Q^{-7}\sigma,\qquad
              |m_i'/m_i-1|\le Q^{-3},\qquad B_l(\tau')\le(1+\eta)F. \tag{2}
\]

The variance exit estimate follows from the ordinary estimate and (3) of Allocation-path, with the cost $e^{C_t nH}$ as there. For the mean, use (7) of that note on the first exits of $|z_j-z_0|\le Q^{-7}$. Up to that exit $z_j\ge Q^{-2}$. By (4) there and [Allocation-step, (4)](Allocation-step.md) the measure $R$ is dominated by the normalized tilted law times $e^{C_t n Q^{-350}}$ on each prefix, including its exit step. Additional restrictions on the step may be dropped in this upper bound. The conditional drift of $Y$ is $O_t(Q^{-350})$, and the centered log moment of $Y$ at a parameter $u$ is at most $C_t Q^4u^2$ for $|u|\le c_t Q^{-2}$ by (5) of Allocation-step and the exponential remainder. The stopped mean sum uses $Y/(j-1)$ with $j\ge n/3$ in this half block. Use both signs at parameter $c'_t n Q^{-11}$ for the sum. The resulting exit cost is at most $2e^{-c_t n/Q^{18}}$ before the comparison factors. These factors are absorbed by reducing $c_t$.

On the same stopped process the conditional mean of $U_i/m_i$ differs from one by $O_t(Q^{-6})$, by (2)–(3) of [Allocation](Allocation.md) and (4) of Allocation-step. Its centered log moment has the same bound as for $Y$. Taking parameters $\pm c'_t Q^{-6}$ in the sum yields deviations larger than $n Q^{-4}$ with probability at most $2 e^{-c_t n/Q^{12}}$. At the end $\alpha_i'=\alpha_i-\sigma\sum U_i$, with exactly $n-n'$ summands. Subtract $\xi_l$, divide by $n'\sqrt{x_l}$ and use the mean and variance windows and $m_i\ge Q^{-1}$. This proves the claim about $m_i'$.

For width, use the test $M_\nu(u)=\mathbb E_\nu e^{u(X-\xi)}$ for one weight coordinate in the *tail* at a row $\nu$, with the original $\xi$. As in [Constant-gap, (5)](Constant-gap.md),
\[
                   \int M_{\tau'}(u)\,dR\le
                                e^{C_t n/Q^{350}} M_\tau(u).
\]
Indeed bound the potential increment by (4) of Allocation-path, drop the interface conditions and sum over all allocations. The multiplier then depends on $d$ alone for the fixed parent. Exchange $d$ with the test coordinate and use the upper bound of (4) of Allocation-step on every resulting child with the parent's centering. Iterate the inequality on the retained paths. The extreme part estimate of [Chain, Section 2](../balanced-flags/Chain.md) now applies with $l/r$ between $1/3$ and $2/3$. On the mean window take $e^{|u|}-1=(1-\eta/4)/F$. An extreme part in either direction gives a matching moment at least $\exp(c l\eta^2-C-Q^{-7}\sqrt{w})$ whereas the initial moment is at most $\exp(C w/\eta)$. Together with (7) of Allocation-path this gives the width failure bound
\[
          C_t\exp(-c n\eta^2+Cw/\eta+C_t n/Q^{30})+
                                           e^{-c r w/Q^{1120}} .
\]
This suffices under the stated condition on $\eta$. It proves (2).

## 2. The terminal character

Let $M=Q^{4100}$. Fix $\theta\ge1$ and $\delta>0$. Assume at a terminal label $w\ge\delta M$, $m_t\ge Q^{-1}$, $n\le\theta M\max(1,k/Q^2)$. Assume also $n\ge\theta M/3$ if $k\le Q^2$. Denote the single-row tail by $\rho=(\alpha_2,\ldots,\alpha_t,\tau)$, so its dimension uses rank $n-1$.

First,
\[
                        D_{n-1}(\rho)/K\le e^{C_t n\log Q}.         \tag{3}
\]
Indeed the ratio of $D_{n-1}(\rho)$ to $D_r(\tau)$ has at most $t^2$ factors among the leaders, each bounded by $1+b^2$. The product joining $\alpha_i$ to the tail is at most
\[
 \prod_{j=1}^r (1+(n\sigma m_i+2rF)/j)
                  \le \big(C_t(1+\sigma m_i+F)\big)^r
                  \le (C'_t\sigma m_i)^r ,
\]
by $r!\ge(r/e)^r$ and the hypotheses. Apply (1) of Allocation-path with its consequence there. The $O_t(H)$ logarithm of the factors between leaders is absorbed.

Use [Cap-complex](Cap-complex.md) on $\rho$, peeling only the first row for this final calculation. As in [Terminal](Terminal.md) the total cost of all stable marked sets and degree kernels is at most $2^n(C H)^n$. In every term we evaluate the normalized character of $\rho$ on a unitary $U$ with $|\operatorname{tr}U|\le n-k+1$.

If $k\ge Q^2$, replace $\rho$ in the **absolute flag integrand** by $\bar\rho=(\tau_1^{t-1},\tau)$, with $t-1$ repetitions before the original tail. In the flag formula [Flow, (4)](../balanced-flags/Flow.md) the leading minors of a unitary compression have modulus at most one. This replacement only removes powers from their product, so it gives an upper bound for the integral of the absolute value. The argument proving [Relative, (1)](../balanced-flags/Relative.md) bounds precisely that integral by $\exp(-c\,v_{n-1}(\bar\rho) E(U)/W^2)$ with $W=1+\mathrm{spread}(\bar\rho)/(n-1)$. The variance numerator cannot decrease on adding parts, $W\le3F$ and $E(U)\ge k-2$. Thus each normalized character of $\rho$ is at most $e^{-c k w}$ in modulus. By (3) and the kernel cost the result is
\[
                          |\chi|/K\le e^{-c_{\delta,t} k M},        \tag{4}
\]
since $n\log Q=o(kM)$.

For $2\le k\le Q^2$ assume $x\ge Q^{A_t-1}$ with $A_t$ chosen sufficiently large below. Here $r\asymp_\theta M$ and the spread of $\tau$ is at most $C_{\delta,\theta}\sqrt{r x}$. The scalar exception of Terminal is impossible. Indeed put $G=(\alpha_1-a)/(n-1)$ and $\bar\xi=a-G$. Then $G=\sigma(nm_1-\sum_i m_i)/(n-1)\ge\sigma m_1/2$ for large $n$, and
\[
      \bar\xi-\rho_{n-1}\le \sigma\sum_i m_i+2rF
                          <(n-2)G
\]
by $m_1\ge Q^{-1}$. Thus every nonzero term has two eigenvalues at least one apart.

We verify the cross-difference bound in [Terminal, Section 1](Terminal.md) with the $t-1$ extra parts, which may have arbitrarily large gaps. In every split of the $n-1$ row indices into two groups, a fixed fraction of cross pairs have absolute difference at least $c\sqrt{r x}$. If each side has at least half of its indices from $\tau$, apply the cross-variance proof of Terminal just to the induced split of $\tau$. Otherwise one side has at most $2(t-1)$ indices. For **every** real number $u$ a fixed fraction of the parts of $\tau$ are at distance at least $c\sqrt{r x}$ from $u$. Indeed the variance of these parts is at least $c r x$, as proved in Terminal. If $u$ lies within one spread of their interval, the differences are bounded by twice the spread and their mean square is at least that variance. Otherwise every difference exceeds the spread. Removing at most $2(t-1)$ parts from this conclusion preserves a fixed positive fraction. Apply this to each part on the small side. These estimates persist under the staircase shift of ordered parts.

Consequently the spectral split and alternant bound of Terminal give
\[
 \frac{|s_\rho(U)|}{D_{n-1}(\rho)}
   \le \max_{1\le l<n-1}\exp\{l(n-1-l)(C\log(2n)-c_{\theta,\delta,t}\log x)\}.
\]
Since $\log(2n)\le4101\log Q$ eventually, taking $A_t$ sufficiently large makes this at most $e^{-C' n\log Q}$ for any prescribed $C'$. Choose it to absorb (3) and the kernel cost, leaving
\[
                           |\chi|/K\le e^{-n\log Q}.                \tag{5}
\]

## 3. Iteration

Begin with the width bound $F_0=\sqrt{x_0/M}$ using subscript zero for the initial values. This is allowed by (1). At each rank $n>N_k=\theta M\max(1,k/Q^2)$ keep the moved sites in a half of size $\lfloor n/2\rfloor$, and use (2) with
\[
                     \eta=D_t(Q^{-1}+(w/n)^{1/3}).
\]
On retained children take $F'=(1+\eta)F$. Choose $D_t$ large enough in Section 1, then $\theta$ sufficiently large that $\eta\le1/5$ at splitting ranks, using $w\le2M$. This last inequality follows inductively since $F$ is nondecreasing and the total relative variance variation over at most $2H$ splits is $O(HQ^{-500})$. The sum of the $\eta$ is bounded by a constant depending only on $t$ since $H\le Q$ and the terms $(2M/n)^{1/3}$ sum geometrically. Therefore $w\ge\delta M$ for a fixed $\delta>0$. Also the total relative change of each $m_i$ is $O(HQ^{-3})$, so $m_t\ge Q^{-1}$. These prefix estimates justify the iteration and now fix $\delta$ before choosing $A_t$. We have $x\ge Q^{A_t-1}$ on all retained prefixes.

For $k\le Q^2$ the initial rank exceeds $\theta M$ by (1) and $w_{\rm initial}\le C n_{\rm initial}$ using the original width before increasing it. This gives the required lower terminal rank. For every $k$ there are enough retained sites for all moved sites at each split. The balanced normalized trace is the expectation of the child normalized trace by branching off only fixed coordinates, as in [Separated, Section 1](Separated.md). Discarded outcomes have trace ratio at most one and total mass at most $2H e^{-c_t N_k/Q^{18}}$. This and (4)–(5) give the proposition. Summing over at most $b^k$ permutations of support $k$ gives the stated invariant formula.

