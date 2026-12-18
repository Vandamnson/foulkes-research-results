# A sharp transition for the fraction surviving the degree cap

Local research draft, 14 December 2026. We sharpen the upper end of the first-row window in [Window](Window.md) and prove that the actual invariant fraction changes there. This concerns the target relative to its unrestricted centered space. It does not determine the sign of the ordinary Foulkes difference through the transition.

Use $\lambda=(L,\rho)\vdash ab$, $\ell(\lambda)\le a<b$, $r=b-1$, $\xi=|\rho|/r$, $G=a-\xi=(L-a)/r$, $x=v_r(\rho)$, $F=B_r(\rho)$ and $w=x/F^2$. Let $D=D_r(\rho)$ and $T=[s_\lambda]h_b[h_a]$.

**Theorem.** Suppose $b\to\infty$ and $w/\log b\to\infty$. Then for any fixed $0<\epsilon<\sqrt2$,
\[
  \frac{b!\,T}{D}\ \longrightarrow\
       \begin{cases}
       1 & G\ge(\sqrt2+\epsilon)\sqrt{x\log b},\\[2mm]
       0 & G\le(\sqrt2-\epsilon)\sqrt{x\log b}.
       \end{cases}                                                \tag{1}
\]
Each line applies when its inequality holds eventually. No limit at equality is asserted. In the first range the proof of [Window, Section 3](Window.md) gives $T\ge b^{100(b-a)}[s_\lambda]h_a[h_b]$ for sufficiently large $b$.

In particular on the adjacent family of Section 4 of Window with $m_0=\lfloor\sqrt a\rfloor$ and $t=o(m_0)$, the transition is at $t\sim\sqrt{8m_0\log a}$ in the sense of fixed relative margins. For $t$ below it the normalized target tends to zero even in the smaller range where the ordinary ratio is $4^{a+o(a)}$. This distinguishes the two comparisons.

## 1. Operators for the site degrees

Write $H_b=\mathbf1^\perp\subset\mathbb C^b$, $V=\mathbf S_\rho H_b$ with a unitary form, $Z=V^{S_b}$ and $I=\dim Z$. For each site $i$ let
\[
                 u_i=(e_i-\mathbf1/b)/\sqrt{1-1/b}.
\]
For any unit vector $u\in H_b$ write $P(u)$ for orthogonal projection on degrees greater than $a$ along $\mathbb C u$ in $V$. These are the weight spaces of the circle rotating $u$ and fixing its perpendicular complement. Set $P_i=P(u_i)$ and $N=\sum_i P_i$. It is positive and commutes with site permutations. By the splitting in (5) of Window,
\[
              T=\dim\ker(N|_Z),\qquad I=(1+o(1))D/b!.              \tag{2}
\]
Indeed the other summand in the splitting is orthogonal to $u_i$ and has zero coordinate at site $i$. The kernel consists exactly of invariant polynomials with all site degrees at most $a$.

Write $p=\operatorname{tr}_V(P_i)/D=\mathbb P(X>a)$, independent of $i$, with the random coordinate of [Levels](Levels.md). In the upper range of (1), (4) of Levels gives $bp=o(1)$. Then (5) of Window and the uniform invariant estimates for interlacing children in Section 2 there give $T/I\to1$.

For the lower range, (4) of Levels gives $p\ge b^{-1+\kappa}$ for some fixed $\kappa>0$ when $b$ is large. We will use the first two moments of $N|_Z$. The projections at distinct sites need not commute.

## 2. Comparing moments before and after taking invariants

Write $\tau(A)=\operatorname{tr}_V(A)/D$ and let $\Pi$ be the orthogonal projector onto $Z$. For $A=I_V,P_i,P_iP_j$, uniformly including $i=j$, we have for every fixed $M$,
\[
                 \frac{\operatorname{tr}_V(\Pi A)}{I}
                                     =\tau(A)+O_M(b^{-M}).         \tag{3}
\]
The normalization follows first for the identity by averaging the character as in Section 2 of Window. For each projection use Fourier inversion on the circle to select all degrees from $a+1$ to $\rho_1$. The kernel is a sum of at most $b^2$ monomials so even the crude $L^1$ bound $b^2$ suffices.

For a nonidentity permutation moving $s$ sites, the resulting unitary on $H_b$ in a trace is the permutation times at most two rotations along the marked directions $u_i,u_j$. Extend by the identity on the constant line. Each marked rotation differs in Hilbert–Schmidt norm by $O(b^{-1/2})$ from the coordinate rotation on $\mathbb C e_i$ or $\mathbb C e_j$, uniformly in the angles, by the rank-one projection formula. Hence the full product differs by $O(b^{-1/2})$ from a monomial unitary of that permutation. Each rotation difference is also bounded in trace norm by $O(b^{-1/2})$, since its rank is at most two. Thus for $s\le b-2$ the full trace equals a sum of $b-s$ fixed phases, up to $O(b^{-1/2})$. At most two of these phases differ from 1. Subtract one for the constant line. When $b-s\ge3$, an unchanged fixed phase can be removed, giving modulus at most $b-s-1+O(b^{-1/2})$ on $H_b$. When $b-s\le2$ the modulus is at most $3+O(b^{-1/2})$. In all cases the dispersion $r-|\operatorname{tr}|^2/r$ on $H_b$ is at least $c' s$ for large $b$. Hence [Relative, (1)](../balanced-flags/Relative.md) makes every nonidentity contribution at most $b^4 e^{-c''s w}$ in normalized modulus, including the Fourier kernels. Sum over at most $b^s$ permutations of support $s$ and use $w/\log b\to\infty$. This proves (3).

## 3. Negative dependence for orthogonal directions

For orthogonal unit vectors $u,v$, their simultaneous degrees $X_1,X_2$ under dimension probability satisfy, for any thresholds,
\[
      \mathbb P(X_1\ge h_1,\ X_2\ge h_2)
                 \le \mathbb P(X_1\ge h_1)\mathbb P(X_2\ge h_2).     \tag{4}
\]
Branch away the first direction. The remaining interlacing label $\mu$ has the dimension law, which is positively associated in the entries of $\mu$ by [Chain, Section 3](../balanced-flags/Chain.md). Reversing all coordinate orders preserves positive association. The event $|\rho|-|\mu|\ge h_1$ is decreasing in $\mu$, while the conditional probability that $X_2\ge h_2$ is increasing. For the latter fact one may use the real flag formula of [Flow](../balanced-flags/Flow.md) at one variable. Given a random unit vector, the exponent has the distribution of a sum of independent Bernoulli variables, one per column of $\mu$, with success probability the partial sum of squared moduli through the column height. Enlarging $\mu$ increases each such probability, with missing columns assigned height zero. Common uniforms give the monotone coupling. Positive association applied to the negative of the decreasing function now proves (4).

## 4. The rotation between two sites

Fix $i\ne j$. Take $u=u_i$ and $v$ the unit vector in the direction of the orthogonal projection of $u_j$ onto $u^\perp$. Since $\langle u_i,u_j\rangle=-1/r$, a real rotation in their plane through angle of magnitude $\theta=\arcsin(1/r)$ sends $v$ to $u_j$ up to phase. Use the $\mathrm U(2)$ action in this plane. On an irreducible summand of highest weight $(c,d)$ let $J=c-d$. Its degrees $(X_1,X_2)$ are $(c-h,d+h)$ for $0\le h\le J$, each once. The infinitesimal rotation generator has operator norm at most $J$ and changes the second degree by one per step. Indeed the determinant twist is trivial on rotations and the other factor is $\operatorname{Sym}^{J}\mathbb C^2$.

For a sufficiently large fixed $D_0$, the fraction of dimension in summands with $J>D_0\sqrt{x\log b}$ is $O(b^{-10})$. In such a string at least a fixed fraction of the first degrees are at distance at least $D_0\sqrt{x\log b}/8$ from $\xi$, regardless of the midpoint of the string. Apply the two-sided moment bound of [Chain, (2)](../balanced-flags/Chain.md) and increase $D_0$. On the other summands put
\[
            \gamma=\theta D_0\sqrt{x\log b}
                           \le C\sqrt{\log b/w}=o(1)
\]
using $x\le Cr^2/w$ from Levels.

Compute the trace of $P_iP_j$ in the joint weight basis for $u,v$. Contributions with $X_1>a$ and $X_2>a$ are at most $p^2$ after normalization by (4). For $X_1>a$ and $X_2=a+1-h$, $h\ge1$, the second degree needs at least $h$ generator steps to exceed $a$. In the exponential series for the inverse rotation, the projected norm is at most $e^\gamma\gamma^h/h!$. Its square bounds the diagonal entry of the rotated projection. Consequently
\[
 \tau(P_iP_j)\le p^2+O(b^{-10})
 +p e^{2\gamma}\sum_{h\ge1}\frac{\gamma^{2h}}{(h!)^2}
                               \mathbb P(X\ge a+1-h),              \tag{5}
\]
using (4) with the relaxed threshold.

For $1\le h\le\lceil\log b\rceil$ the successive ratio assertion of Levels shows that $\mathbb P(X\ge a+1-h)\le 3^h p$. Indeed the threshold starts in the stated moderate range, the shift $\log b$ is $o(\sqrt{x\log b})$, and each new atom is at most twice the preceding endpoint atom. For larger $h$, the same bound is trivial since $p\ge b^{-1+\kappa}$ and $3^{\log b}> b$. Thus (5) gives $\tau(P_iP_j)\le(1+o(1))p^2$.

## 5. The fraction of invariant vectors in the kernel

By (3) the mean eigenvalue of $N$ on $Z$ is $(1+o(1))bp$ and the second moment is at most $(1+o(1))(bp+b(b-1)p^2)$. Since $bp\to\infty$, the variance divided by the squared mean tends to zero. The zero eigenvalues alone contribute at least their fraction times the squared mean to the variance. Hence $T/I\to0$, completing (1).

The result measures loss relative to the centered multiplicity. A conclusion that $T<S$ would require a separate comparison with the capped source.

