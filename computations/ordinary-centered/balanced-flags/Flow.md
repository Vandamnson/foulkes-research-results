# A flag integral at the balanced weight

Research draft, 14 December 2026. Work over $\mathbb C$. This note supplies estimates used in [Balanced.md](Balanced.md). In particular the quadratic coefficient in the estimate retains the variation of the conditional mean on the flag variety. The distinction matters on rectangles of intermediate height.

## 1. Notation and estimates

For $\lambda$ of length at most $n\ge2$ write
\[
 d=|\lambda|/n,\quad
 L=\sum_i(\lambda_i-d)^2,\quad
 R=\sum_{i<j}(\lambda_i-\lambda_j),\quad
 v=\frac{L+R}{n^2-1},\quad W=1+\lambda_1/n .
\]
The mean $d$ need not be integral in this note. We use $\|\cdot\|$ for operator norm and $\|\cdot\|_2$ for Hilbert–Schmidt norm. Set
$\phi(g)=s_\lambda(g)/s_\lambda(1^n)$.
All unspecified constants below are absolute.

* For unitary $g$ and $E(g)=n-|\operatorname{tr}g|^2/n$,
\[
               |\phi(g)|\le \exp\left(-c\,\frac{(R/n^2)^2}
                                                {n W^2} E(g)\right).    \tag{1}
\]
* For traceless Hermitian $\Theta$, put $\delta=\|\Theta\|$, $s=\operatorname{tr}\Theta^2$ and $B=i\Theta$. Assume $W\delta$ is sufficiently small. For unitary $T$ with $\operatorname{rank}(T-I)\le k$,
\[
 |\phi(e^B T)|\le
 \exp\left\{-\tfrac12 v s+C n W^3\delta s+C n W^2 k\delta
               -c\,\frac{(R/n^2)^2}{nW^2}\, E(T)\right\}.              \tag{2}
\]
No commutation with $\Theta$ is required.
* With the same smallness assumption and $T=I$ we have also the additive estimate
\[
 \left|\phi(e^B)-e^{-vs/2}\right|
 \le e^{C nW^3\delta s}-1+C\sqrt n W^2\delta\sqrt s.                  \tag{3}
\]

We use the standard concentration bound on $\mathrm{SU}(n)$ with Hilbert–Schmidt distance. For any real $A$-Lipschitz function $f$,
\[
       \mathbb E e^{t(f-\mathbb E f)}\le e^{C t^2 A^2/n}.
\]
This follows from [Meckes, Theorem 5.16 and the Herbst argument](https://case.edu/artsci/math/mwmeckes/elizabeth/Haar_book.pdf#page=158). Conjugation by a unitary has the same law as conjugation by a special unitary, so the bound applies on $\mathrm U(n)$ to the scalar-invariant functions below. We also use the immediate variance bound $C A^2/n$.

## 2. The real flag

Write $m_h=\lambda_h-\lambda_{h+1}$ with $\lambda_{n+1}=0$. Let $U$ be Haar unitary, $U_h$ its first $h$ columns, $P_h=U_hU_h^*$. Then
\[
                 \phi(g)=\mathbb E_U\prod_h
                    \det(U_h^*gU_h)^{m_h}.                          \tag{4}
\]
Indeed the tensor product of the unit highest wedges generates the irreducible highest weight summand indexed by $\lambda$. Averaging the projector onto the orbit of its unit vector gives the identity on that summand divided by its dimension. Taking the trace against $g$ proves (4).

For any unitary $T$ define
\[
              F_T=\frac12\sum_h m_h\|(I-P_h)TP_h\|_2^2.
\]
The integrand of (4) in absolute value at $T$ is at most $e^{-F_T}$ by the bound $\log x\le x-1$ on the squared singular values. We have
\[
 \mathbb E F_T=\frac{R}{2(n^2-1)} E(T),\qquad
             \operatorname{Lip}(F_T)\le C nW\sqrt{E(T)}.              \tag{5}
\]
For the mean, the expected squared modulus of any off-diagonal entry of $U^* T U$ is $E(T)/(n^2-1)$. More generally replace $E(T)$ by the squared Hilbert–Schmidt norm after subtracting the scalar part of any normal matrix. This follows by summing all squared entries and subtracting the diagonal terms, using $\mathbb E |u_i|^2|u_j|^2=(1+\mathbf1_{i=j})/(n(n+1))$ for a random unit vector $u$. The count of off-diagonal entries between the two subspaces is $h(n-h)$, and $\sum m_h h(n-h)=R$. For the Lipschitz estimate subtract the scalar part of $T$, use $\|P_h(U)-P_h(U')\|_2\le 2\|U-U'\|_2$ and the operator norm bound two for the remaining matrix.

Since $F_T\ge0$, estimate $\mathbb E e^{-2F_T}$ by $\mathbb E e^{-\alpha F_T}$ for $\alpha=c_0 (R/n^2)/(nW^2)$ with sufficiently small $c_0>0$. This parameter is at most one as $R\le n^3 W$. By (5) and concentration,
\[
                   \mathbb E e^{-2F_T}\le
             \exp\left(-c\frac{(R/n^2)^2}{nW^2} E(T)\right).          \tag{6}
\]
The same reasoning works for exponent $-1$, giving (1).

## 3. Moving the integration cycle

In (4) the expression $U_h^*gU_h$ is the leading $h$-by-$h$ block of $U^{-1}gU$, so the integrand extends holomorphically to $\mathrm{GL}_n(\mathbb C)$. The group has the invariant holomorphic volume form given by the exterior product of the entries of $dU\,U^{-1}$. Normalize this form to restrict to Haar probability with a fixed orientation on $\mathrm U(n)$. This is possible since the skew-Hermitian tangent space is a real form of the full complex matrix space. Multiplying by the holomorphic integrand gives a closed top holomorphic form. Stokes' theorem allows deformation of the compact real cycle by the following flow for $0\le t\le1$:
\[
 H_t=U(t)\operatorname{diag}((\lambda_j-d)/n)U(t)^{-1},\qquad
 A_t=\tfrac12[B,H_t],\qquad U'(t)=A_t U(t),\quad U(0)=U.              \tag{7}
\]
Write $H=H_0$. Uniformly in the initial unitary, $U(t)=V_t U$ with
\[
 \|V_t-I\|+\|V_t^{-1}-I\|\le C W\delta,\quad
 \|H_t\|\le 2W,\qquad \|H_t-H\|\le C W^2\delta.
\]
These follow by continuation, using $H_t'=[A_t,H_t]$ and $\|H_t'\|\le 2\delta\|H_t\|^2$ until time one. They justify existence on the whole interval under the smallness assumption.

The complex Jacobian $J$ relative to the invariant form satisfies
\[
                     \log J=-n\int_0^1\operatorname{tr}(BH_t)\,dt.   \tag{8}
\]
To see this, in right trivialization an infinitesimal change $Z$ of the point changes $A_t$ by $-\tfrac12\operatorname{ad}_B\operatorname{ad}_{H_t}Z$. The constant right-invariant vector fields have zero divergence. The trace of $\operatorname{ad}_B\operatorname{ad}_{H_t}$ on all matrices is $2n\operatorname{tr}(BH_t)$, since both matrices are traceless. Integrating the divergence gives (8), with the continuous logarithm starting at zero.

## 4. The quadratic term

Use $V=V_1$ and $B'=V^{-1}BV$. For $T=I$ the deformed flag integral has the form
\[
                \phi(e^B)=\mathbb E_U\exp(-Q(U)+\mathcal E(U)),\qquad
                |\mathcal E(U)|\le C n W^3\delta s,                 \tag{9}
\]
where
\[
 Q=\frac12\sum_h m_h\|(I-P_h)\Theta P_h\|_2^2+
                         \frac n4\|[B,H]\|_2^2.                    \tag{10}
\]
Here and below error bounds on complex logarithms control both real and imaginary parts.

Indeed $B'$ has operator norm at most $2\delta$ and Hilbert–Schmidt norm at most $2\sqrt s$. The logarithm of each compressed determinant is
\[
 \operatorname{tr}(P_h B')+
    \tfrac12\operatorname{tr}(P_h B'(I-P_h)B' P_h)+O(\delta s).
\]
Use the convergent series for the exponential and matrix logarithm. In every trace of a product of at least three factors use Hilbert–Schmidt norms on two of them and operator norms on the rest, with all projections of norm at most one. Replacing $B'$ by $B$ in the quadratic term costs $O(W\delta s)$ since $\|B'-B\|_2\le C W\delta\sqrt s$. This gives the negative of the first term in (10).

The sum of the linear terms with multiplicities is $n\operatorname{tr} B H_1$, since $B$ is traceless. Adding (8) gives
\[
 n\int_0^1 t\,\frac{d}{dt}\operatorname{tr}(BH_t)\,dt
                   =-\frac n2\int_0^1 t\,\operatorname{tr}([B,H_t]^2)\,dt .
\]
At $t=0$ the commutator is Hermitian. Replacing $H_t$ by $H$ costs $O(nW^3\delta s)$ in this equation by (7). This proves (9).

One has the exact mean and a concentration bound
\[
       \mathbb E Q=vs/2,\qquad \operatorname{Lip}(Q)
                         \le C n W^2\delta\sqrt s .                 \tag{11}
\]
For the first term of (10) use the off-diagonal formula in (5) with $\Theta$. For the second use the same formula in the basis diagonalizing $H$, with
$\sum_{j,k}(\lambda_j-\lambda_k)^2=2nL$.
For the Lipschitz estimate use the projection estimate of (5), now with $\|\Theta\|=\delta$, and $\|H(U)-H(U')\|_2\le 2W\|U-U'\|_2$ in the commutator. The additive estimate (3) follows from (9), (11), and the fact that $e^{-x}$ is 1-Lipschitz for $x\ge0$.

## 5. A perturbation in a few directions

For general $T$ the deformed compressed factors are
\[
 M=U_h^*V^{-1}e^B T VU_h,\qquad M_0=U_h^*V^{-1}e^B VU_h .
\]
Here $M_0=I+O(\delta)$ in operator norm. Put $D=M_0^{-1}M$. Then
\[
 D=I+M_0^{-1}U_h^*V^{-1}e^B(T-I)VU_h
            =U_h^*T U_h+E_h,
 \qquad \operatorname{rank}E_h\le 2k,\quad \|E_h\|\le C W\delta.
\]
Thus $\operatorname{tr}(D^*D-I)$ differs from $-\|(I-P_h)TP_h\|_2^2$ by at most $CkW\delta$, by the rank and norm bounds. This remains useful even if $D$ is singular, since $|\det D|\le \exp(\operatorname{tr}(D^*D-I)/2)$.

Taking the product and using (9) bounds the absolute value in (2) by
\[
  \exp\{C n W^3\delta s+C nW^2 k\delta\}\,
                        (\mathbb E e^{-2Q})^{1/2}(\mathbb E e^{-2F_T})^{1/2}.
\]
By (11) and concentration the first expectation after its square root is at most
$\exp(-vs/2+C nW^4\delta^2 s)$. Apply $W\delta=O(1)$ and (6) to finish (2).

## 6. A limit of this deformation

The small-angle hypothesis in Section 3 matters. For $n=2$, $\lambda=(r,s)$ and $B=i\operatorname{diag}(\theta,-\theta)$, let $P(t)=U(t)\operatorname{diag}(1,0)U(t)^{-1}$ and $x(t)=P(t)_{11}$. Then
\[
                  x'=i\theta(r-s)x(1-x).
\]
This follows from (7) and $P^2=P$. At $x(0)=1/2$ one obtains $x(t)=e^{i\theta(r-s)t}/(1+e^{i\theta(r-s)t})$. For example $r=9,s=1,\theta=0.43$ gives a pole before time one. An exploratory quadrature including that angle failed. The test [flow_check.py](flow_check.py) uses small angles for (7) and applies the additional phase through $T$. Estimate (1), which is used for large angles in the proof, involves no deformation.

