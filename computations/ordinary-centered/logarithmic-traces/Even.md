# The real part of the deformed integral

We sharpen [Fixed](../balanced-flags/Fixed.md) in its small-angle range. Use the notation there, except that the skew-Hermitian matrix is $X=i\Theta$ and the normalized width is $W=1+(\lambda_1-\lambda_n)/n$. Let $\delta=\|\Theta\|$, $s=\operatorname{tr}\Theta^2$. The unitary $T$ equals the identity except on a $k$-space on which it has trace zero, $k\le n/2$. The matrix $\Theta$ is Hermitian, traceless, and vanishes on that space. The case $k=0$ is included. For $W\delta$ sufficiently small,
\[
     |\phi(e^{i\Theta}T)|\le
        \exp\big(-(1-C W^2\delta^2) v s/2-c k v/W^2\big).          \tag{1}
\]
Here $\phi(g)=s_\lambda(g)/D_n$. The gain of a power of $W\delta$ is only asserted for the Gaussian coefficient in the absolute value.

In the flow of Fixed replace $X$ by $zX$ for complex $z$. Use the fixed-coordinate projector $P$, $p=n-k$, $H_0=U\operatorname{diag}((\lambda_i-d)/n)U^*$ and $H_t=V_t H_0 V_t^{-1}$ with
\[
     V_0=I,\qquad V_t'=\frac n{2p}[zX, P H_t P] V_t .
\]
At each initial flag let $F(z)$ be the logarithm of the deformed integrand **without** $T$, including the Jacobian, with $F(0)=0$. It is holomorphic for $|z|W\delta<c_0$ with $c_0$ absolute. Indeed the continuation argument of [Flow](../balanced-flags/Flow.md) holds with $|z|\delta$ in the norm bounds. The compressions of $V_1^{-1}e^{zX}V_1$ are near the identity and the logarithm of the Jacobian is the integrated divergence.

Writing $Q_P$ for (2) of Fixed, we have
\[
             |F(z)+z^2Q_P|\le C |z|^3 W\delta Q_P.                 \tag{2}
\]
For clarity, the commutator bound in Section 1 of Fixed now uses initial norm $|z|\|[X,P H_0P]\|_2$, and the change in that commutator is at most $C|z|W\delta$ times this norm. In the linear plus Jacobian term the quadratic trace is a trace of a square, so it scales by $z^2$. The cyclic-word remainder of (6) in [Relative](../balanced-flags/Relative.md) is valid for complex matrices and uses the same absolute norm estimates. Its quadratic trace also scales by $z^2$ before taking the real part. These give (2) without any Hermitian assumption on $z\Theta$.

We have $V_t(-\bar z)=V_t(z)^{-*}$ by differentiating the inverse adjoint and using uniqueness. Thus $H_t(-\bar z)=H_t(z)^*$ and the deformed exponential matrix at $-\bar z$ is the adjoint of the one at $z$. The divergence $-n\operatorname{tr}(zX H_t)$ has the corresponding conjugation property. Hence $F(-\bar z)=\overline{F(z)}$. In particular the cubic Taylor coefficient is purely imaginary. If $\delta>0$, use (2) on $|z|=c_0/(2W\delta)$, taken at least two. By Cauchy's estimates the sum of the absolute values of all terms of degree at least four at $z=1$ is at most $C(W\delta)^2 Q_P$. The zero case is immediate. Consequently
\[
                  \operatorname{Re} F(1)\le -(1-C W^2\delta^2)Q_P .
\]

Now restore $T$. Section 2 of Fixed bounds the integrand in modulus by
$\exp(\operatorname{Re}F(1)-F_T+C\delta G)$, using complementary minors where needed. The last two factors in Hölder's inequality give together $\exp(-c k v/W^2)$ exactly as there. For the first one use (4) of Relative with $A=C W^2\delta^2$ and mean $vs/2$ for $Q_P$. With Hölder exponent three the additional loss is $O(W^2\delta^2 vs)$ in the logarithm. This proves (1).

