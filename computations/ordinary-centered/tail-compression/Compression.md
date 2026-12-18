# Deleting exceptional rows in a unitary character estimate

Local research draft, 14 December 2026. Let $\lambda$ be a partition padded to rank $n$. Delete $t$ leading rows to get $\rho$ of rank $r=n-t\ge2$. Write $\xi=|\rho|/r$,
\[
 x=\frac{\sum_i(\rho_i-\xi)^2+\sum_{i<j}(\rho_i-\rho_j)}{r^2-1},
 \quad F\ge\max(1,\max_i|\rho_i-\xi|/r),\quad w=x/F^2.
\]
For a unitary $g$ of any indicated rank $s$, let $\phi_\nu(g)=s_\nu(g)/D_s(\nu)$ be its normalized Schur character. On a list of unit eigenvalues put
\[
 p(z,y)=\frac{F^2|z-y|^2}{1+F^2|z-y|^2},\qquad
                  J_s(g)=\frac1s\sum_{i,j\le s}p(z_i,z_j).
\]
The following estimate uses only the variation of the remaining rows, with no upper bound on any deleted part:
\[
             |\phi_\lambda(g)|\le
                    \exp(C t w-c w J_n(g)).                        \tag{1}
\]
It suffices that the starting estimate of [Pairwise](../logarithmic-traces/Pairwise.md) holds at rank $r$. The constants in (1) are absolute. In particular no factor depending on $t$ multiplies the main exponent.

## 1. A rank-one compression

Consider first a label $(L,\nu)$ at rank $s$. Let $V$ be a Haar isometry from $\mathbb C^{s-1}$ into $\mathbb C^s$ and $A=V^*g^*V$. Put $\gamma=(L-\nu_{s-1},\ldots,L-\nu_1)$. Then
\[
             \phi_{(L,\nu)}(g)=(\det g)^L\,\mathbb E_V\phi_\gamma(A).
                                                                    \tag{2}
\]
Indeed the complement of the label in the $s$ by $L$ rectangle is $(\gamma,0)$. On the dual unitary this exchanges the two characters up to the determinant. The average of the orthogonal projections onto the copies of $\mathbf S_\gamma(\mathbb C^{s-1})$ along $V$ in $\mathbf S_\gamma(\mathbb C^s)$ is a scalar by unitary invariance. Its trace is $D_{s-1}(\gamma)$, and inserting $\mathbf S_\gamma(g^*)$ gives (2) by functoriality and cyclicity of trace. Equivalently use the flag integral with the final flag direction held apart.

Let $\alpha_i$ be the eigenvalues of $A$, counted with multiplicity. They lie in the closed unit disk. Give $\zeta_i$ independent laws on the circle with Poisson measures at $\alpha_i$ (point masses for boundary points), and denote the sum of these measures by $\mu$. We use
\[
            \log|\phi_\gamma(A)|
                        \le\mathbb E_\zeta\log|\phi_\nu(\zeta)| .    \tag{3}
\]
Indeed the normalized character on a matrix is its normalized symmetric polynomial on the eigenvalues, including on nondiagonalizable matrices. Apply the submean inequality successively to the logarithm of the absolute polynomial in each variable, then use $|\phi_\gamma|=|\phi_\nu|$ on the torus. One can first use $\log(|\phi_\gamma|^2+\epsilon)/2$, a continuous separately subharmonic function, and then decrease $\epsilon$ to zero.

## 2. A discrepancy bound on the circle

Let $\mu_0$ count the eigenvalues of $g^*$. Uniformly for every arc $I$,
\[
                         |\mu(I)-\mu_0(I)|\le 2 .                  \tag{4}
\]
Choose a unit vector $v$ orthogonal to the columns of $V$. For $|z|<1$ the cofactor formula gives
\[
        H(z)=\frac{\det(1-zA)}{\det(1-zg^*)}
            =\langle v,(1-zg^*)^{-1}v\rangle,\qquad \Re H(z)>1/2 .
\]
The inequality follows from the scalar resolvent on each eigenvalue. On $z=u e^{-i\theta}$, $0<u<1$, differentiation gives
\[
 \frac{d}{d\theta}\arg(1-u e^{-i\theta}\alpha)
      =\frac12\left(\frac{1-u^2|\alpha|^2}{|1-u e^{-i\theta}\alpha|^2}-1\right).
\]
Consequently the difference of the two Poisson-smoothed counts on an arc equals the change in $\arg H$ divided by $\pi$ minus the angular length divided by $2\pi$. The branch in $(-\pi/2,\pi/2)$ changes by at most $\pi$. Send $u$ to one, first with endpoints avoiding atoms and then by one-sided limits for arbitrary endpoints. This proves (4), which applies to every compression.

For each fixed $y$ the sets $p(z,y)>h$ are arcs or trivial. Layer integration of (4) shows that replacing either count measure by the other in one factor of $\iint p$ costs at most $2s$. In passing from $\mu\otimes\mu$ to the independent samples, the diagonal terms cost at most $s-1$ since $p$ lies between zero and one. Thus
\[
                 \mathbb E J_{s-1}(\zeta)\ge J_s(g)-C_0             \tag{5}
\]
with an absolute constant. The increase in the normalizing reciprocal from $1/s$ to $1/(s-1)$ only helps. Conjugating every eigenvalue leaves $J_s$ unchanged.

## 3. Iteration

At rank $r$ use Pairwise and $1+(\rho_1-\rho_r)/r\le3F$ to get $\log|\phi_\rho|\le-c w J_r$. Suppose the bound has been proved for the label with one fewer leading part. Apply it inside (3), then use (5). The resulting upper bound holds at every $V$ with loss $c C_0 w$ in the logarithm. Exponentiate and apply (2) and the triangle inequality. This proves (1) by induction.

The same deletion bound permits removing bottom parts, or mixing top and bottom deletions. For a bottom deletion subtract the smallest part by a determinant twist and apply (2)'s averaging argument directly without taking the dual. The remaining list changes only by a common shift, which preserves its variance and normalized width. Logarithmic subaveraging and (4) are unchanged.

