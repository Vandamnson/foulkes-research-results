# A concentration estimate using the sum of squared parts

Local research draft, 14 December 2026. Take $r\ge3$ fixed, $N=n-r$, a partition $\beta$ with $\ell(\beta)\le N$, and put
\[
        m=|\beta|,\quad \mu=m/n,\quad D=d-\mu>0,\quad
        G=1+\frac{n^2}{D^2}+\frac{\sum_i\beta_i^2}{n D^2}.         \tag{1}
\]
Assume $D\le C_0 n$, $d\le C_0 D$ and $G\le\log n$. In particular $D\ge n/\sqrt{\log n}$. Some later conclusions require a smaller multiple of $\log n$. All constants can depend on $C_0,r$ but are uniform in the remaining parameters.

For any $\nu\subseteq\beta$ in rank $M\asymp n$, let $K$ have the content law of the uniform semistandard tableau of $\nu$ on $M$ letters. Write $\bar k=|\nu|/M$.

**Proposition.** There are constants $c,C>0$ such that
\[
 \mathbb E\exp(\langle v,K-\bar k\mathbf1\rangle/D)
         \le\exp(C+C G\|v\|^2/n),\qquad
                   \|v\|_\infty\le c\sqrt{n/G}.                   \tag{2}
\]
The constants can also depend on the bounds expressing $M\asymp n$. In ranks $M=n$ or $N$ put $u_i=|K_i-\mu|/D$,
\[
               \phi(t)=\min(t^2,|t|),\qquad S(K)=\sum_i\phi(u_i).
\]
If $|\bar k-\mu|/D=O(1/n)$, for every fixed $A>0$ we have
\[
                         \mathbb E e^{A S(K)}\le e^{C_A G}.        \tag{3}
\]
This applies at $\nu=\beta$ in rank $N$. If just $\bar k\le\mu+O(D/n)$, we have for every subset $I$
\[
              \Pr\{K_i>d\text{ for all }i\in I\}
                              \le C e^{-c |I|\sqrt{n/G}}.          \tag{4}
\]
At $\nu=\beta$ in rank $N$, except with probability $O(e^{-n^{1/20}})$,
\[
                  \max_i u_i\le n^{-1/4},\qquad S(K)\le n^{1/16}. \tag{5}
\]

## 1. Orbital inequality

By the [orbital integral identity](../linear-tails/Weights.md) it suffices to bound the moment generating function of the centered diagonal of a Haar unitary conjugate of $B=\operatorname{diag}(\nu_i+M-i)$. The identity is the ratio of the [Harish-Chandra–Itzykson–Zuber formulas](https://terrytao.wordpress.com/2013/02/08/the-harish-chandra-itzykson-zuber-integral-formula/) for this spectrum and the staircase, with the centered denominator at least one by Jensen. We have
\[
                 \|B\|_{\rm HS}^2\le C n D^2 G .
\]
Using the operator norm of $B$ alone in the ordinary Lipschitz bound would lose a factor as large as $n$ in the exponent.

Put $A=\operatorname{diag}(v)/D$. For Haar $U$ in the unitary group, let $Z$ be $\operatorname{Tr}(AUBU^*)$ minus its expectation and put $Y=\|AUB\|_{\rm HS}$. The tangent gradient of $Z$ has norm at most $2Y$ in Hilbert–Schmidt metric, by differentiating the two occurrences of $U$. Also
\[
    \mathbb E Y^2=\frac{\|A\|_{\rm HS}^2\|B\|_{\rm HS}^2}{M}
                          \le C G\|v\|^2,\qquad
     \operatorname{Lip}(Y)\le\|A\|_{\rm op}\|B\|_{\rm op}
                                  \le C\|v\|_\infty\sqrt{nG}.
\]
For a fixed sufficiently large constant $C_1$ we can make $\operatorname{Lip}(Y)\le c_1 n$ with $c_1$ as small as needed by choosing $c$ in (2) small. The Haar concentration bound of [Meckes, Theorems 5.16–5.17](https://case.edu/artsci/math/mwmeckes/elizabeth/Haar_book.pdf#page=159) then gives
\[
          \log\mathbb E e^{C_1 Y^2/n}\le C+C G\|v\|^2/n.           \tag{6}
\]
Indeed the tail for $|Y-\mathbb E Y|$ is at most $2e^{-c_2 n t^2/\operatorname{Lip}(Y)^2}$ at $t>0$. Integrate the square exponential with coefficient $2C_1/n$ and use $(\mathbb E Y)^2\le\mathbb E Y^2$.

For $\psi(t)=\log\mathbb E e^{t Z}$ let $\mathbb E_t$ denote expectation tilted by this exponential. The entropy of its normalized density is $A(t)=t\psi'(t)-\psi(t)$. The Haar log-Sobolev inequality with constant $6/M$ applied to $e^{t Z/2}$ gives
\[
                     A(t)\le (C_2 t^2/n)\mathbb E_t Y^2 .
\]
Jensen under the tilted law gives
$(C_1/n)\mathbb E_t Y^2\le A(t)+\log\mathbb E e^{C_1Y^2/n}$.
Take $C_1\ge 2C_2$ in (6). For $0\le t\le1$ it follows that $A(t)\le C t^2(1+G\|v\|^2/n)$. Integrating $(\psi(t)/t)'$ from zero to one proves (2) since $Z$ is centered.

## 2. A truncated square

For each fixed $A>0$ choose $L$ large enough that $\cosh(L t)\ge e^{A\phi(t)}$ for all real $t$. This follows from $\log\cosh x\ge c\min(x^2,|x|)$ by its behavior at zero and infinity and positivity between. Apply (2) with $v_i$ independent uniform signs times $L$, and then average in the signs. The possible mean shift costs only $O(L)$ in the logarithm, proving (3). The truncation defining $\phi$ matters because individual contents can greatly exceed $n$.

For (4) take the allowed positive value $c\sqrt{n/G}$ on $I$ and zero elsewhere. The log cost on the right of (2) is at most $C(1+|I|)$, while the desired event increases the exponent by at least $c' |I|\sqrt{n/G}$. For (5) use both signs on one coordinate and the union bound, obtaining $C n e^{-c n^{1/4}/\sqrt G}$, then (3) at $A=1$ for the second estimate. Only the case $\bar k-\mu=O(D/n)$ is needed for (5), which holds at $\nu=\beta$, $M=N$ by $m=O(nD)$.

