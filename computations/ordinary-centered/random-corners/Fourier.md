# Comparing a discrete restriction with a continuous corner

Local research draft. This note uses the ordinary branching measure in which every Gelfand–Tsetlin pattern is equally likely. The later application pays explicitly for changing the measure to fully balanced branching.

For a rank $R$ label $\nu$ write $\rho^{(R)}_i=(R+1-2i)/2$. Let $1\le r\le R$. Set
\[
 \begin{split}
  Y&=(U\,\mathrm{diag}(\nu+\rho^{(R)})\,U^*)_{[r],[r]},\\
  X&=V\,\mathrm{diag}(\mu+\rho^{(r)})\,V^* .
 \end{split}
\]
Here $U,V$ are Haar unitaries of their respective ranks and $\mu$ is the label at rank $r$ under ordinary restriction of $\nu$, independent of $V$. Use the Hilbert–Schmidt norm on Hermitian matrices and its Euclidean complexification when estimating polynomials.

**Lemma.** There are absolute constants $C,C'>0$ such that for $s\ge C'Rr^2$ and every Hermitian center $A$,
\[
 \mathbb E e^{-\|X-A\|^2/(2s^2)}
            \le 2\mathbb E e^{-\|Y-A\|^2/(4s^2)}
                    +(C Rr^2/s)^{r^2}.                            \tag{1}
\]
The power in the error allows a union bound over low-rank matrices. Only the joint Fourier transform on the space of matrices is used. We do not assume the two spectra admit a deterministic coupling.

## 1. Exact characteristic functions

With $\widehat X(T)=\mathbb E e^{i\operatorname{tr}(XT)}$ and $\operatorname{sinc}(z)=\sin(z)/z$ (value one at zero), we have
\[
          \widehat Y(T)=\widehat X(T)Q(T),\qquad
          Q(T)=\det(\operatorname{sinc}(T/2))^{R-r}.               \tag{2}
\]
To verify this, at any rank $l$ and real test spectrum $(t_i)$, the orbital integral for a shifted label $\gamma+\rho^{(l)}$ is
\[
        \phi_\gamma(e^{iT})\prod_{i<j\le l}
                                      \operatorname{sinc}((t_i-t_j)/2),
       \qquad \phi_\gamma=s_\gamma/s_\gamma(1^l).
\]
Indeed divide the [Harish-Chandra–Itzykson–Zuber determinant formula](https://terrytao.wordpress.com/2013/02/08/the-harish-chandra-itzykson-zuber-integral-formula/) for the shifted label by the one for $\rho^{(l)}$. The alternant ratio is $s_\gamma$ by Weyl, and the ratio of Vandermondes of the two labels gives the inverse dimension. The integral for $\rho^{(l)}$ itself is the displayed product by its equally spaced exponents, with normalization at $T=0$. Repeated test eigenvalues follow by continuity. At rank $R$ append $R-r$ zeros to the test spectrum. The cross pairs give $Q$, and the normalized character on the subgroup is the dimension-weighted average of the smaller normalized characters, proving (2).

## 2. Inversion near zero

Let $p=r^2$ be the real dimension. The Taylor series of $1/Q$ at zero has homogeneous terms $P_h$ of degree $h$, $P_0=1$, satisfying on the complexification
\[
                      |P_h(Z)|\le(C Rr \|Z\|)^h\quad(h\ge1).
\]
For $\|Z\|=1$ apply Cauchy's bound to $1/Q(zZ)$ on $|z|=c/(Rr)$. Every eigenvalue of $Z$ has modulus at most one, so the absolute logarithm of the product on this circle is bounded by $C R r |z|^2$, using the analytic log at zero. Increase the absolute constant in the coefficient bound to absorb the fixed prefactor.

Take $P=\sum_{h=0}^{p-1}P_h$. At every real Hermitian $T$,
\[
       |\widehat X(T)-\widehat Y(T)P(T)|\le (C Rr\|T\|)^p .         \tag{3}
\]
For $C_0Rr\|T\|\le 1/2$ use the geometric remainder with the coefficient constant $C_0$. Else use $|\widehat X|,|\widehat Y|\le1$ and the finite sum bound, increasing $C$ in (3). Thus zeros of $Q$ away from the origin present no problem.

## 3. Gaussian testing

Let $G$ be a standard real Gaussian in the Hermitian space with inner product $\operatorname{tr}(AB)$. Multiply (3) at $T=G/s$ by a unit phase $e^{-i\operatorname{tr}(AG)/s}$ inside the difference and average. The error is at most $(C Rr^2/s)^p$ since $(\mathbb E\|G\|^p)^{1/p}\le C\sqrt p$ by the chi-square moments. The term for $X$ gives the left side of (1).

For $B=(Y-A)/s$ held fixed, the Gaussian integral in degree $h$ for $Y$ is
\[
    \mathbb E_G e^{i\operatorname{tr}(BG)}P_h(G/s)
                 = e^{-\|B\|^2/2}\mathbb E_G P_h((G+iB)/s).
\]
This follows by differentiating the Gaussian generating function on the real coordinates for each monomial. For $1\le h<p$ its absolute value is bounded by
\[
     e^{-\|B\|^2/2}(C Rr(r+\|B\|)/s)^h
                     \le e^{-\|B\|^2/4}(C Rr^2/s)^h .
\]
Here $h\le r^2$ and $\sup_{x\ge0}e^{-x^2/4}x^h\le(C\sqrt h)^h$. Choose the constant $C'$ large enough to sum the geometric series including $h=0$. Average over $Y$ to prove (1).

