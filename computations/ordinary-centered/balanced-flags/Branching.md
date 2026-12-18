# A lower estimate from a chain of restrictions

Local research draft, 14 December 2026. Use $L,R,v,W,\phi$ from [Flow.md](Flow.md). Write $D_n(\lambda)=s_\lambda(1^n)$, and let $K_n(\lambda)$ be the multiplicity of weight $(d^n)$ when $d=|\lambda|/n$ is integral.

We keep track of small powers for uniformity. Any fixed positive constants in the input bounds are allowed. Suppose
\[
          \lambda_1=O(n^{1.001}),\qquad
          c n^{0.999}\le v_n(\lambda)\le C n^{1.002}.                \tag{1}
\]
A subscript on $v$ gives the dimension in which it is computed. We prove
\[
            K_n(\lambda)/D_n(\lambda)\ \ge\
                 (2\pi v_n(\lambda))^{-n/2}\exp(-O(n^{0.990})).      \tag{2}
\]
No congruence condition on the shifted rows is used.

## 1. One coordinate

Restrict an irreducible polynomial representation of $\mathrm{GL}_j$ of type $\alpha$ to $\mathrm{GL}_{j-1}\times\mathrm{GL}_1$. Its summands are indexed by $\beta$ interlacing $\alpha$, and have last weight $s=|\alpha|-|\beta|$. Give each $\beta$ probability $D_{j-1}(\beta)/D_j(\alpha)$.

Suppose $n^{0.988}\le j\le n$, $\alpha_1=O(n^{1.001})$, $|\alpha|=jd$ and $v_j(\alpha)$ lies between $v_n(\lambda)/2$ and $2v_n(\lambda)$. Uniformly on such states,
\[
          p_j(\alpha):=\mathbb P(s=d)
                   =(2\pi v_j(\alpha))^{-1/2}(1+O(n^{-0.1})).        \tag{3}
\]
Indeed the characteristic function after centering at $d$ is $\phi(e^{i\Theta})$ with $\Theta=t\operatorname{diag}(1,0,\ldots,0)-(t/j)I$, using $\alpha$ and $j$ in the flag estimate. Here $W=O(n^{0.013})$. Since
\[
                 L=\frac1j\sum_{i<k}(\alpha_i-\alpha_k)^2
                               \le (\alpha_1/j) R,
\]
we have $R/j^2\ge c' n^{0.986}$. The decay coefficient in (1) of Flow is at least $c''n^{0.946}$. Also $E(e^{i\Theta})=2(j-1)(1-\cos t)/j$. Thus the range $n^{-0.42}\le |t|\le\pi$ contributes exponentially little to Fourier inversion.

On $|t|\le n^{-0.42}$, (3) of Flow gives a uniform additive error $O(n^{-0.221})$ from the Gaussian $\exp(-v_j(\alpha)(1-1/j)t^2/2)$. The error terms there have sizes $O(n^{1+0.039-1.26})$ and $O(n^{0.5+0.026-0.84})$. The error of the integral is $O(n^{-0.641})$ while the Gaussian integral divided by $2\pi$ is at least a constant times $n^{-0.501}$. Extending the Gaussian integral to the line and absorbing the factor $1-1/j$ proves (3).

## 2. A second-moment estimate for the change of $v$

Under the unconditioned restriction of Section 1 and for $j\ge3$ one has
\[
       \mathbb E v_{j-1}(\beta)=v_j(\alpha),\qquad
       \mathbb E|v_{j-1}(\beta)-v_j(\alpha)|^2
                            \le C\,(\alpha_1+j)^4/j^5.              \tag{4}
\]
For $\beta$ use its own mean, even if nonintegral.

Use the normalized trace on the representation of type $\alpha$. The quadratic Casimir $C_j=\sum E_{ik}E_{ki}$ has scalar $\sum_i\alpha_i(\alpha_i+j+1-2i)$. Removing the scalar Lie direction subtracts $|\alpha|^2/j$, giving $(j^2-1)v_j$. The normalized trace pairing of infinitesimal actions on traceless matrices is $v_j$ times the matrix trace pairing, by invariance and the Casimir computation. Restricting to the traceless $(j-1)$-by-$(j-1)$ subalgebra gives the first equality of (4).

Here are details of the variance estimate. Regarding the generators as operators on the representation, let $\mathcal M=(E_{ik})_{1\le i,k\le j}$ be a block operator. It is self-adjoint in a unitary model and has norm at most $A=\alpha_1+j$. Indeed on the dual defining module tensored with the representation it is minus the cross term of the Casimir (using one half the difference of the diagonal and the two separate Casimirs). Dual Pieri gives the possible labels $\alpha-e_i$, hence eigenvalues $\alpha_i+j-i$. This calculation allows negative last parts.

Both $\mathcal M$ and $\mathcal M^2$ transform on their matrix indices by unitary conjugation, up to transpose of the conjugating unitary, when the representation is conjugated. Their diagonal sums are the scalar operators $|\alpha|$ and $C_j$. For either block operator $G$, the normalized trace variance of $G_{jj}$ is at most $\|G\|^2/(j+1)$. In fact average $u^*G u$ over unit vectors $u$ in the matrix index. Its normalized trace moments are the same as those of $G_{jj}$ by conjugation. Subtracting the scalar mean, the second moment is bounded by
\[
       \frac{1}{j(j+1)}\sum_{i,k}\operatorname{tr}_{\rm norm}(G_{ik}G_{ki})
                         \le\frac{\|G\|^2}{j+1},
\]
using the fourth moments of $u$. Thus $E=E_{jj}$ and $F=(\mathcal M^2)_{jj}$ have standard deviations at most $A/\sqrt j$ and $A^2/\sqrt j$.

Direct commutation gives
\[
 C_j-C_{j-1}=2F+|\alpha|-jE-E^2,\qquad
 ((j-1)^2-1)v_{j-1}=C_{j-1}-(|\alpha|-E)^2/(j-1).
\]
The last equality is an operator equality on the interlacing summands. Since $\|E\|\le A$, $|\alpha|\le j A$, each polynomial in $E$ on the right has standard deviation $O(A^2/\sqrt j)$, by its Lipschitz constant on $[-A,A]$. Dividing by $(j-1)^2-1$ proves (4).

## 3. Conditioning along the chain

Start at $\lambda$ and at each dimension choose the next row according to the restriction probabilities **conditioned on $s=d$**. Such a choice exists at every state of size $jd$. Indeed the constant weight occurs, since a weight can be balanced one unit at a time by two-coordinate $\mathfrak{sl}_2$ strings. Stop the estimates at $j_0=\lceil n^{0.988}\rceil$ or at the first exit from the variance window of Section 1. While the estimates apply, Cauchy–Schwarz with (3) and (4) gives
\[
 \mathbb E\bigl(|v_{j-1}-v_j|\mid s=d\bigr)
        \le C\frac{(\alpha_1+j)^2}{j^{5/2}\sqrt{p_j(\alpha)}}
        \le C n^{-0.2}.
\]
In particular the expected stopped total variation is $O(n^{0.8})$. With probability at least $1-O(n^{-0.1})$ it is at most $n^{0.9}$, in which case the chain reaches $j_0$ without exiting the window.

The unconditioned probability of the balanced weight is the expectation under this conditioned chain of
\[
       \prod_{j=j_0+1}^n p_j(\alpha^{(j)})
                 \ \cdot\ K_{j_0}(\alpha^{(j_0)})/D_{j_0}(\alpha^{(j_0)}).
\]
This follows by iterating branching. On the good paths the product is at least $(2\pi v_n)^{-(n-j_0)/2}\exp(-O(n^{0.901}))$ by (1), (3) and the variation bound. For the remaining probability use the fact that the balanced weight is a weight of maximum multiplicity by the same strings. There are at most $(1+\lambda_1)^{j_0}$ possible weights by branching. The final cost in the logarithm is therefore $O(n^{0.988}\log n)$. Keeping just the good paths proves (2).

