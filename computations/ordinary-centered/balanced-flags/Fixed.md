# Deformation on the fixed coordinates

Research draft, 14 December 2026. The purpose is to retain the variance in the Gaussian estimate even for diagrams with very long rows. We strengthen (3) of [Relative.md](Relative.md). With its notation, for $k\le n/2$ the conclusion
\[
            |\phi(e^{i\Theta}T)|\le
                  \exp\big(-(1-CW\delta)vs/2-c v k/W^2\big)         \tag{1}
\]
holds as soon as $W\delta$ is sufficiently small. The previous hypothesis was smallness of $W^2\delta$.

Let $E$ project onto the moved $k$-space and $P=I-E$, $p=n-k$. Thus $B=i\Theta=PBP$ and $\operatorname{tr}B=0$. Use the holomorphic cycle deformation of [Flow.md](Flow.md) with
\[
 H_t=U(t)\operatorname{diag}((\lambda_j-d)/n)U(t)^{-1},
 \quad U'(t)=A_t U(t),\quad
                     A_t=\frac{n}{2p}[B,P H_t P].
\]
This acts only on the fixed $p$-space. The prefactor is at most one. The estimates ensuring existence of the flow and $\|V_t-I\|=O(W\delta)$ for $U(t)=V_t U(0)$ are unchanged up to absolute constants.

## 1. The Jacobian and quadratic term

The divergence is still $-n\operatorname{tr}(BH_t)$. In right trivialization, the derivative of the vector field coefficient takes values in the block Lie algebra on $P$. Its trace on the whole matrix space is therefore the trace of its restriction to that block. For variations $Z=PZP$, $P[Z,H_t]P=[Z,P H_tP]$. The trace of $-\frac n{2p}\operatorname{ad}_B\operatorname{ad}_{P H_t P}$ in dimension $p$ gives the assertion using $\operatorname{tr} B=0$. As before the linear term from the principal minors is $n\operatorname{tr} B H_1$. Differentiating $\operatorname{tr} B H_t$ now gives $-\frac n{2p}\operatorname{tr}([B,P H_t P]^2)$, since the motion is in the block. Thus (5) of Relative holds with
\[
 Q_P=\frac12\sum_h m_h\|(I-P_h)\Theta P_h\|_2^2+
                        \frac{n^2}{4p}\|[B,P H_0 P]\|_2^2.         \tag{2}
\]
In detail, $P H_tP$ evolves by commutation with $A_t$. The same Gronwall argument in the block bounds the change in $[B,P H_t P]$ by $CW\delta$ times its initial Hilbert–Schmidt norm $D$. Then $\|V_1-I\|_2\le CD$ and $\|B'-B\|_2\le C\delta D$. Substituting these bounds into (6) of Relative and its summed error estimates gives a total error at most $CW\delta Q_P$.

The mean of (2) is again $v s/2$. In a basis diagonalizing $B$ on the block, each off-diagonal entry of $H_0$ has expected squared modulus $L/(n^2(n^2-1))$. The sum of squared differences of the eigenvalues of $\Theta$ within that block is $2p s$ over ordered pairs, giving exactly $Ls/(2(n^2-1))$ from the second term. The bound $\|\nabla Q_P\|_2^2\le C n W^2\delta^2 Q_P$ follows as for $Q$ since $p\ge n/2$.

## 2. The exceptional directions

As in Section 3 of Relative take a complementary minor when $h>n/2$. For $P'_h$ denote the compression without $T$ by $M_0$ and that with $T$ by $M$, reversing $B$ and inverting $T$ in case of a complementary minor. Because $V_1$ is the identity on $E$ and preserves $P$, the difference is exactly $P'_h(T-I)P'_h$ on the compression space. Since $M_0^{-1}=I+O(\delta)$, the trace norm error in comparing $M_0^{-1}M$ with the undeformed compression of $T$ is at most $C\delta\operatorname{tr}(P'_h E)$. The sum of the errors with their multiplicities is $C\delta G$ with $G$ from Relative.

Consequently the desired absolute value is at most
\[
             \mathbb E\exp(-(1-CW\delta)Q_P-F_T+C\delta G).
\]
Apply Hölder and (4) of Relative. The three factors after taking cube roots are bounded respectively by
\[
      e^{-(1-C'W\delta)vs/2},\qquad
      e^{-c k R/(W n^2)},\qquad e^{C'\delta k R/n^2}.
\]
Indeed the parameter of the logarithmic Sobolev estimate on $G$ is $O(W)$ and its coefficient is now $O(\delta)$. Smallness of $W\delta$ absorbs the third factor in the second and proves (1).

