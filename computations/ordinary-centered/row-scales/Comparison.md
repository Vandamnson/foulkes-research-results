# A sufficient product condition in bounded height

Local research draft, 14 December 2026. Independent mathematical review is outstanding. Work in characteristic zero. For $1\le a<b$, $\lambda\vdash ab$ define
\[
    S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
                  V=\prod_{i\ge2}\left(1+\frac{\lambda_i}{b}\right).
\]

**Theorem.** For each fixed height bound $r$ there is a finite constant $C_r>1$ such that if $\ell(\lambda)\le r$ and $V\ge C_r b$, then
\[
              T\ge (V/b)^{(b-a)/2} S,\qquad T>0.                   \tag{1}
\]
In particular at $b=a+1$ with $\lambda_2$ of order $ab$ and $\lambda_3/a\to\infty$ this applies without constraints on the remaining parts beyond bounded height. It also allows one dominant row, for example $\lambda=(ab-2t,t,t)$ with $t=\lfloor a^{7/4}\rfloor$ at this gap. The constant is not explicit. No uniformity in the height is claimed.

It suffices to prove (1) eventually after taking a further subsequence of any sequence on which $V/b\to\infty$. Otherwise failing instances with $V/b$ unbounded would form a contrary sequence. Necessarily $b,a\to\infty$ since $V\le(1+a)^{r-1}$. Use [Radii](Radii.md) and [Integration](Integration.md) at $n=b,d=a$, for which $W\asymp V$ by construction. Take subsequences as there. Denote the corresponding real tilt by $(z,X)$ and put $q=b-a$.

## 1. Comparable ranks

Suppose $b\le 2a$ along the subsequence. Pass to one where $b/a$ converges. We can use the same row groups at $n=a,d=b$. The top proportions use the same total $ab$, the $\mu_i$ for the other rows change by the common factor $b/a$ and the bounded partition $\beta$ stays unchanged. The scales on comparable groups differ only by bounded factors. Thus $W/n$ also tends to infinity for the source, and both applications of Integration (1) have positive estimates.

In those two estimates the ratio of the factors $n^{|\beta|}\mathcal V_{n,d}\Delta(X)$ is bounded above and below by positive constants. Indeed this holds for the powers defining $\mathcal V$ and for every scale in (3) of Integration. For the within-group differences use (2) there, with the identical shifted part differences $b_i-b_j$ at both ranks. In particular even a tie of two parts does not change the order of the ratio. It remains to compare the minima
\[
                 \mathcal L_{n,d}
                  =\mathcal P_d(z,X)z^{-n}\prod X_i^{-b_i}
\]
over positive radii in the chosen gauge. The target radii are admissible also at the source. They satisfy $\max_i X_i\le e^{C/a}$, $z\asymp b/V=o(1)$ and $\prod_{i\in H} X_i=1$. In particular $z(\max X_i)^b<1$. The equality constraint is exactly the same gauge at both ranks, the other logarithms being unrestricted by the change of scales. Use the target values to upper bound the source minimum by convexity as in [Radii, Section 4](Radii.md).

For any positive list $U$ of length $w$, counting one distinguished unit of a monomial gives
\[
      (k+1)h_{k+1}(U)
         =\sum_{|m|=k}U^m\sum_i(m_i+1)U_i
         \le (k+w)\max_i U_i\, h_k(U).
\]
At $U=X^l$, iterating yields
$h_b(X^l)\le e^{C q l/a}h_a(X^l)$. Thus
\[
 \begin{split}
        \log\mathcal P_b(z,X)-\log\mathcal P_a(z,X)
        &\le\sum_{l\ge1}\frac{z^l}{l}h_a(X^l)(e^{Cq l/a}-1)\\
        &\le C' (q/a) \sum_{l\ge1}(C''z)^l W
         =O(q).
 \end{split}
\]
Here $q/a\le1$, $h_a(X^l)\le C_1^l W$ by Radii and $W z=O(b)$. The terms $\prod X_i^{-b_i}$ cancel exactly. We obtain
\[
             \log(T/S)\ge q\log(1/z)-O(q+1)
                         \ge q\log(V/b)-O(q+1).
\]
This proves (1) eventually since $q\ge1$.

## 2. Larger gaps

Suppose $b>2a$. The calculation of Integration still applies to the target since it only requires $d\to\infty$, $d=O(n)$ and the assumed growth of $W/n$. In particular
\[
                          \log T\ge b\log(V/b)-O(b).              \tag{2}
\]
Indeed $\mathcal P_a(z,X)\ge1$ and $z^{-b}\ge(c V/b)^b$. Every letter is at most $e^{C/a}$, so the negative log contribution from $\prod X_i^{-b_i}$ is bounded in magnitude on the loss side by $C'(ab+O_r(1))/a$. The remaining factors in (1) of Integration cost at most $O(\log b)$ in the logarithm by (3) there and the explicit powers in $\mathcal V$.

For the source use its torus weight multiplicity at $\lambda$ as an upper bound on $S$. Put
\[
    U=\prod_{i=2}^r(1+\lambda_i/a),\qquad
              x_1=1,\quad x_i=\exp(-1/(1+\lambda_i/a))\ (i\ge2).
\]
Then $\prod x_i^{-\lambda_i}\le e^{ra}$ and for every $l\ge1$
\[
             h_b(x^l)\le\prod_{i=2}^r(1-x_i)^{-1}\le C_r' U.
\]
Sum freely over the nonfirst indices for the first inequality. At $z'=a/U=o(1)$ the multiset series satisfies $\log\mathcal P_b(z',x)=O_r(a)$, since $U\ge V$. Its nonnegative coefficients therefore give
\[
 S\le (U/a)^a e^{O_r(a)},\qquad
       U/a\le (b/a)^r V/b .
\]
If $S>0$, subtraction from (2) yields
$\log(T/S)\ge q\log(V/b)-O(b)$ since $a\log(b/a)\le b$. Now $q>b/2$, which proves (1). If $S=0$ it follows immediately from (2). This finishes the proof.

## 3. Remaining restriction

In bounded height any unresolved sequence must, by this result alone, have
$\prod_{i\ge2}(1+\lambda_i/b)\le C_r b$. For instance at the adjacent parameters with $\lambda_2$ a positive fraction of $ab$, this forces $\lambda_3=O(a)$, even if the remaining rows have different orders of growth. The constant can depend on that fraction and the height. The [three-row condition](Three.md) removes the parameter-gap restriction in a different range.

