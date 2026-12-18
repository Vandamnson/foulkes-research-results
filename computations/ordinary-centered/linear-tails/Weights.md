# Concentration for the lower weight

Local research draft. Throughout these notes $r\ge3$ is fixed, $n$ tends to infinity, and $C$ in bounds may depend on the fixed constants. We use real constants in exponential moment bounds that can be arbitrarily large but fixed.

Let $\rho$ be a partition of length at most $M$, with $M\asymp n$ and $\rho_1\le C_0 n$. Give its contents $K=(K_1,\dots,K_M)$ the law of a uniformly random semistandard tableau on $M$ letters. In other words the probability of a weight is its multiplicity divided by $J_M(\rho)=s_\rho(1^M)$. Put $\bar k=|\rho|/M$.

**Lemma.** For every $v\in\mathbb R^M$ and every fixed $A>0$,
\[
     \mathbb E e^{\langle v,K-\bar k\mathbf1\rangle}
             \le e^{C n\|v\|^2},\qquad
     \mathbb E e^{A\sum_i(K_i-\bar k)^2/n^2}\le C_A                \tag{1}
\]
for sufficiently large $n$. Consequently
\[
   \Pr\{\max_i |K_i-\bar k|>t\}\le 2M e^{-ct^2/n},\quad
   \Pr\{\forall i\in I,\ K_i>\bar k+\delta n\}
                       \le e^{-c_\delta n |I|}                    \tag{2}
\]
for each subset $I$ and each fixed $\delta>0$.

**Proof.** Take the staircase $s=(M-1,\ldots,0)$ and let $I_z(v)$ denote the moment generating function of the diagonal of a Haar unitary conjugate of $\operatorname{diag}(z)$. From the [Harish-Chandra–Itzykson–Zuber formula](https://terrytao.wordpress.com/2013/02/08/the-harish-chandra-itzykson-zuber-integral-formula/) and Weyl's formula,
\[
             s_\rho(e^v)/J_M(\rho)=I_{\rho+s}(v)/I_s(v).
\]
Indeed the ratio of alternants gives $s_\rho(e^v)$ and the ratio of the Vandermondes in the spectra gives the inverse dimension. Both sides extend by continuity through repeated $v_i$. Center each orbital law by its mean, the constant vector with coordinate $\sum z_i/M$. The centered denominator is at least one by Jensen's inequality.

On the unitary group with Hilbert–Schmidt distance the function
$\operatorname{Tr}(\operatorname{diag}(v)U\operatorname{diag}(\rho+s)U^*)$
is $2\|v\|\|\rho+s\|_\infty$-Lipschitz by telescoping and Cauchy–Schwarz. The log-Sobolev inequality for Haar measure in [Meckes, Theorems 5.16–5.17](https://case.edu/artsci/math/mwmeckes/elizabeth/Haar_book.pdf#page=159) has constant $6/M$ for this metric. In particular a centered real $L$-Lipschitz function $f$ satisfies $\log\mathbb E e^f\le C L^2/M$. Indeed applying the inequality to $e^{t f/2}$ gives $t\psi'(t)-\psi(t)\le C t^2 L^2/M$ for $\psi(t)=\log\mathbb E e^{tf}$, and integrating $(\psi(t)/t)'$ from zero to one proves the bound. This gives the first inequality of (1).

For the second, insert $v=(\sqrt{2A}/n)Z$ with independent standard real Gaussians and average. The left side becomes the required square exponential moment. The right side is $(1-4CA/n)^{-M/2}=O_A(1)$. The two bounds in (2) follow by exponential Markov inequalities for one coordinate and for the sum on $I$.

We will also use (1) with a reference $\mu$ satisfying $|\bar k-\mu|\le C(1+p)$, $0\le p\le n$. It gives
\[
             \mathbb E e^{A\sum_i(K_i-\mu)^2/n^2}
                                  \le C_A e^{C_A p},             \tag{3}
\]
by the square bound and $(1+p)^2/n=O(1+p)$. If $p$ stays bounded then $\max_i|K_i-\mu|/n\to0$ in probability, and all fixed exponential moments of the sum of squares in (3) stay bounded.

