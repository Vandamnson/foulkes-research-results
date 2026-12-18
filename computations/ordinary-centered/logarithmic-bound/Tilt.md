# Transferring a test of the largest part

Use [Parity](Parity.md) with a reference width $F\ge1$ and allow actual width up to $(1+\eta)F$ as in [Two, Section 2](../conditional-moments/Two.md). Let $w=x/F^2\ge A H$, $0<\eta\le1/5$, $n\eta^3\ge w$, $H\ge\log(2+n+F)$, with $A,H$ sufficiently large. Fix $e^t-1=(1-\eta/4)/F$ and put $M=\mathbb E e^{tX_2}$ and $M_\mu=\mathbb E(e^{tX_2}\mid\mu)$, centered throughout at the parent mean.

**Proposition.** For either the positive test or its negative,
\[
 \mathbb E\left[\mathbf1_{X=0}
             \frac{P_{n-1}(\mu)}{P_n(\lambda)}\frac{M_\mu}{M}\right]
                   =1+O(w^{-2}+1/n+\eta/w).                       \tag{1}
\]
The negative test follows by taking the determinant-twisted dual. We give the positive case. Write $E_*=w^{-2}+1/n+\eta/w$. All estimates from Parity using an upper bound on the width apply with $(1+\eta)F$ at a constant loss absorbed in the hypothesis.

## 1. The first three Fourier coefficients

Repeat [Test-moment, Sections 1–4](../conditional-moments/Test-moment.md) to compare the level-zero coefficients of the three transforms for $1,D/(nx),D^2/(nx)^2$ under the extra density $e^{tX_2}/M$ with the corresponding ordinary coefficients. We claim their differences, after multiplication by $\sqrt{2\pi x}$, are $O(E_*)$. We spell out all changes needed for the smaller error. The independent variable $t$ is now real at the indicated value after differentiation. The scaled derivative at the tilted coordinate is $T=\partial_t/(n\sqrt x)$.

* In (3) of Two the last line actually has bound $C(1/n+\eta/w)$, as is seen by multiplying the three Lipschitz bounds there by $CnF\eta$ and adding the ordinary errors $C/n$. In (3) of Test-moment one $T$ on the transform costs $O(\eta/\sqrt w)$, two or more cost $O(\eta/w)$, times the polynomial times Gaussian envelope used there. The outer-segment errors remain negligible by choosing $A$ sufficiently large, as in Parity.
* In Section 3 of Test-moment all terms discarded from $\mathcal A,\mathcal A^2,\mathcal B$ already cost $O(1/n+\eta/w)$. In $n[\mathcal A,\mathcal B]$ the term there estimated simply as $O(w^{-3/2})$ comes from $eT$ hitting a coefficient involving $g$. That part of $\mathcal A$ is $g(n^{-1}D_u-T)$. Thus the remaining derivative on the transform brings either $1/n$ or $O(\eta/\sqrt w)$. For $T^2$ hitting $g$ once the remaining derivative includes $T$ and the coefficient is $O(1/w)$. Two hits cost $O(1/n)$. A derivative on $e$ gives $O(1/w)$ with a remaining $T$ or $O(1/n)$. The terms with $n^{-2}eD_u$ retain at least $1/n$. This justifies the reduction to (4) of Test-moment with error $O(E_*)$.
* When replacing $\psi_\omega$ by the parent transform in Section 4 there, retain the fifth term of the log expansion in Parity. At every interlacing child the change of the fifth cumulant in the common normalization $x^{5/2}$ is at most $C w^{-5/2}$. Indeed the formula in the notation of [Potential](../conditional-moments/Potential.md) is
\[
 \kappa_5=\frac{24 S_5}{(n)_5}
       +20 S_2 S_3\left(\frac1{(n)_5}-\frac1{(n)_2(n)_3}\right)
\]
by taking the logarithm of the series in Contour. Odd staircase terms vanish. Interlacing and the change of mean by $O(F)$ give $\sum_{i<n}|a_i-a_i'|\le C nF$ for the two centered shifted lists, hence $|\Delta S_j|\le C_j(nF)^j$ including the removed entry. The bracket has size $O(n^{-6})$ and change $O(n^{-7})$ by its rational formula. Since $|S_j|\le C_j n(nF)^j$, the change in $\kappa_5$ is $O(F^5)$. The new remainders with their first two derivatives are $O(w^{-2}(1+|u|)^6)$ in the log. Interpolating the exponents as there proves the replacement at the required precision.
* The last exponential shift in Section 4 there already costs $O(\eta/w+1/n)$ on integration, since its linear term times the leading Gaussian has zero integral. These are all uses of the older error tolerance in the three Fourier coefficients.

Since $Y$ at $X=0$ is affine in $D/(nx)$ with bounded coefficients, the same comparison follows for $1,Y,Y^2$. In particular it is for the unnormalized central mass and its moments, without changing the normalization $M$.

## 2. Change of measure for higher errors

For the cubic term and the change of $R$, it suffices to have
\[
            \left(\mathbb E_0 |M_\mu/M-1|^2\right)^{1/2}
                             \le C\min(1,\eta\sqrt w).             \tag{2}
\]
Two (2) gives $M_\mu/M\le C$ on the full child box. We show that the unit differences of $\log M_\mu$ are at most $C\eta/F$.

At any child of rank $m=n-1$ the mean is within $C F$ of $d$, its variance parameter is at most $2x$ and its maximum deviation from its own mean is at most $(1+C\eta)mF$ since $1/n\le\eta$. In the flag formula of [Chain, Section 1](../balanced-flags/Chain.md) the one-coordinate integrand is a product of $1+r p_h$, $r=e^t-1$, with $p_h=\sum_{i\le h}u_i$ for uniform Dirichlet proportions $u$. Use $p_0=0$. The addition of one box at row $i$ multiplies this integrand by
\[
                    1+\frac{r u_i}{1+r p_{i-1}}.
\]
Under the probability tilted by the old integrand, $\mathbb E_{\rm flag,t}u_i\le C\eta$. Here are details. Center the integrand at the child's own mean, so its integral is at least one. Insert $\exp(\eta m u_i)$ in the integral. In the linear majorant $\sum c_j u_j$ used in Two, Section 2, this adds $\eta m$ to $c_i$. Thus
\[
    \max c_j/m\le1+C\eta,\qquad
    \sum c_j/m\le Cw,\qquad \sum c_j^2/m^2\le Cw.
\]
Subtracting $C_1\eta m$ from every coefficient as there gives log integral at most $C(m\eta^2+w/\eta)\le C'm\eta^2$. Jensen under the tilted flag law proves the asserted bound on $u_i$. Taking the log of the ratio of integrals proves the unit-difference bound. Shifting back to the original center has no effect on a ratio of moments computed at a common center.

Apply (2) of Parity to $U=\log(M_\mu/M)$ with $L=C\eta/F$. Its conditional and ordinary deviations in $L^2$ from the ordinary mean are at most $C\eta\sqrt w$. Exponentiation is Lipschitz on $(-\infty,\log C]$ and $\mathbb E e^U=1$ by branching. Comparing both exponentials with $e^{\mathbb EU}$ proves (2).

## 3. Conclusion

By (2), Cauchy–Schwarz, and the absolute moments in Parity, inserting $M_\mu/M$ into the conditional expectations of $Y^3$ or $V$ changes them by at most
\[
          C\min(1,\eta\sqrt w)(w^{-3/2}+1/n)\le C(\eta/w+1/n).
\]
The absolute remainders in Section 5 of Parity keep their bounds by the uniform bound on the density. Combining this with Section 1 and the central mass estimate proves (1).

