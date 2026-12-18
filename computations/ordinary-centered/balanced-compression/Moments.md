# Additional checks on balanced restriction

This note is separate from the proof of [Comparison](Comparison.md). Its concentration result uses a theorem on ordinary Kostka numbers. No convex-order conjecture is assumed in the other files.

## 1. Three moments and a stronger question

At a label $\nu$ of rank $j$ and integral mean $d$, let $X_\nu$ be a coordinate in the ordinary dimension law and let $m_h(\nu)=\mathbb E(X_\nu-d)^h$. From rank $n\ge3$ take the first **balanced** child $\mu$ of $\lambda$. We have
\[
            \mathbb E_{\rm bal} m_h(\mu)=
           \left(1-\frac{h(h-1)}{n(n-1)}\right)m_h(\lambda)
                               \qquad(1\le h\le3).                \tag{1}
\]
The first moment is zero and the second follows from [Polynomial, (2)](Polynomial.md). For the third set $a_i=\nu_i-d+(j+1-2i)/2$ and $Q_\nu(z)=\prod_i(z+a_i)$. In this centering Polynomial (1) becomes
\[
             \mathbb E Q_\mu(z)=
             \frac{Q_\lambda(z+1/2)-Q_\lambda(z-1/2)}n .
\]
The cubic elementary coefficient has expected value $(n-3)/n$ times the parent coefficient since the first elementary coefficient vanishes. For $n=3$ the child coefficient is zero. Since $\sum a_i^3=3e_3(a)$ and $m_3(\nu)=2\sum a_i^3/(j(j+1)(j+2))$ by [Contour](../logarithmic-traces/Contour.md), this gives (1).

For comparison, for a nonnegative integer $X$ of integral mean $d$,
\[
      \mathbb E(X-d)^3+(d-1)\mathbb E(X-d)^2
                                =\mathbb E[X(X-d)(X-d-1)]\ge0.
\]
Consequently the binomial moments of orders two and three of the mixture of child coordinate laws are at most those of the parent by (1). A stronger question is whether for every integer $j$ one has
\[
       \mathbb E_{\rm bal}\mathbb E(X_\mu-j)_+
                                 \le\mathbb E(X_\lambda-j)_+ .     \tag{2}
\]
These inequalities, with the common means, are equivalent to convex order by expanding the successive differences of any convex function on the integer interval. [moments.py](moments.py) verifies (1) and searches (2) at all 32,064 nontrivial integer cuts on its grid. [Results](moments.txt). The question in (2) remains open here.

## 2. Direct concentration of the variance parameter

There is a separate unconditional bound **for the balanced chain**, with no width hypothesis. Write $Z_j=(1+1/j)v_j$ along the chain. For $0<\eta\le1$ and $n\ge R\ge2$,
\[
 \Pr_{\rm bal}\{\max_{R\le j\le n}|Z_j-Z_n|>\eta(1+Z_n)\}
      \le C\exp[-c\min(\eta^2 R,\sqrt{\eta R})] .                  \tag{3}
\]
The constants are absolute. We include the proof to isolate how much follows without the width transport problem.

At a current rank $j$ write $x=v_j$ and let $Z$ denote the balanced weight space. With the unitary inner product, on $Z$ consider
$A_{il}=(E_{il}E_{li}+E_{li}E_{il})/2$ for $i\ne l$. It is positive with eigenvalues $J(J+1)$ by two-coordinate strings of spin $J$ (the two weights agree). Write $\Pr$ for spectral probabilities with normalized trace on $Z$. For integers $h\ge0$,
\[
        \Pr(J\ge h)=K_\nu((d^j)+h(e_i-e_l))/K_\nu(d^j).            \tag{4}
\]
Indeed each string through the balanced level has one slot at shift $h$ exactly when $J\ge h$. The right side is log-concave in $h$ by [Huh, Matherne, Mészáros and St. Dizier, Theorem 2](https://web.math.princeton.edu/~huh/SchurLorentzian.pdf#page=2). By the Casimir sum and symmetry, $\mathbb E J(J+1)=(1+1/j)x$. Markov gives tail at most $1/2$ at $h=\lceil2\sqrt{1+x}\rceil$. Log-concavity and the value one at zero give $\Pr(J\ge t)\le C e^{-c t/\sqrt{1+x}}$. In particular for $p\ge1$ the normalized Schatten norm of $A_{il}$ of order $p$ is at most $C p^2(1+x)$ by integration.

For deletion of the last coordinate, put $D=2\sum_{i<j}A_{ij}$ where in this sum $j$ is the fixed last index. Its scalar on the central child of parameter $x'$ is $(j^2-1)x-j(j-2)x'$ by the two Casimirs. Thus the balanced law of this scalar is exactly its normalized trace distribution. The triangle inequality for the Schatten norm gives $\|D\|_p\le C j p^2(1+x)$, without requiring commuting summands. Hence the increment $Z_{j-1}-Z_j$ has conditional mean zero by Polynomial (2) and conditional $L^p$ norm at most $C p^2(1+x)/j$ for $j\ge3$.

Here are details of the maximal inequality. Normalize by $1+Z_n$, and stop immediately after the first deviation exceeding $\eta$. Each stopped normalized increment $Y_j$ then has conditional tail at most $C e^{-c\sqrt{j t}}$ at absolute size $t$, by Markov with order a small multiple of $\sqrt{jt}$ when this exceeds one. Assume $\eta^2 R$ exceeds a sufficiently large absolute constant, since otherwise (3) follows by increasing $C$. The probability that any step exceeds $\eta$ in modulus is at most
\[
              C\sum_{j>R}e^{-c\sqrt{j\eta}}
                         \le C'e^{-c'\sqrt{R\eta}} .
\]
Indeed integration gives a prefactor of order $(1+\sqrt{R\eta})/\eta$, absorbed as $\eta\ge R^{-1/2}$. Replace the increments by $V_j=Y_j\mathbf1_{|Y_j|\le\eta}$. The accumulated absolute conditional means are at most $C\sum_{j>R} j^{-1}e^{-c'\sqrt{j\eta}}\le\eta/4$ after increasing the starting constant, by Cauchy–Schwarz with the second moment bound. For $|t|\le c_2\sqrt{R/\eta}$, $|t V_j|\le c_2\sqrt{j|V_j|}$, so the conditional expectation of $V_j^2 e^{|tV_j|}$ is at most $C/j^2$ by the tail integral. Taylor's bound yields a sum of centered conditional log moment bounds at most $C t^2/R$. Test both signs of a small constant times $\min(\eta R,\sqrt{R/\eta})$, stopping on first crossing of $\eta/2$ by the centered sums. This proves (3) after adding the large-step probability.

Estimate (3) controls the total quadratic variation of the rows in the sense of the statistic $v_j$. It does not show that the variation is distributed over many different rows. The proof of the intermediate-index comparison uses the logarithmic tests in Transport to obtain precisely that information.

