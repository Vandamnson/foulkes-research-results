# Evaluating covariants of symmetric tensors and correcting leading rows

Research draft, 1 January 2027. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

Given a plethysm $h_b[h_r]$, we want to recover the multiplicity of a prescribed partition from nearby types, even when some of its rows are much shorter than others. Two tools are useful. The first is a polynomial bound for prescribing values at one symmetric tensor, with the number of letters and the inner degree independent. The second is a comparison of weights and highest weights which measures each error on the scale of the row in question.

## 1. Evaluation and a multiplicity inequality

Write $V=\mathbb C^n$, $W=\operatorname{Sym}^r V$, $G=\mathrm{GL}(V)$, with $n\ge2$, $r\ge17$. For a fixed tensor $F\in W$ and $d,\ell\ge0$ consider evaluation
$$
   \operatorname{Hom}_{G}\left(\operatorname{Sym}^d W,
           \det(V)^j\otimes V^{\otimes\ell}\right)
        \longrightarrow\det(V)^j\otimes V^{\otimes\ell},
          \qquad A\longmapsto A(F^d),\quad
                       j=(rd-\ell)/n.                              \tag{1}
$$

**Theorem 1.** Put $B=(16(n+r))^{16}$. There is a single explicit unit tensor $F$ for which (1) is onto for every pair of integers $d,\ell$ with $rd\equiv\ell\bmod n$ and either
$$
            0\le\ell\le n,\quad d\ge B,
         \qquad\text{or}\qquad
            \ell\ge0,\quad d\ge (B+n)(1+\ell).                     \tag{2}
$$
In particular, for any such pair, evaluation is onto on a nonempty Zariski open set. The condition on the residue is forced by scalar matrices.

For $\lambda\vdash br$, write $m_r(\lambda)=[s_\lambda]h_b[h_r]$. Let $\sigma\vdash (b-d)r$, with both lengths at most $n$, and suppose there is a nonnegative integer $j$ with
$$
  \lambda_i-\sigma_i\ge j\quad (1\le i\le n),
                 \qquad \ell=rd-nj,\quad (d,\ell)\ \text{satisfies (2)} .
$$
Then
$$
     \boxed{\qquad m_r(\lambda)\ge (1+\ell)^{-\binom n2}
                                             m_r(\sigma).\qquad}    \tag{3}
$$
The same comparison permits a change only in the first $n$ rows, with further rows shared by both shapes. It applies to a general polynomial algebra with these symmetric tensors among its generators as described in Section 4. In particular, it does not require a gap between consecutive rows of $\sigma$.

For example, take $n,r=a^{o(1)}$, $d\ge a^\gamma$, and suppose
$\lambda_i-\sigma_i=rd/n+O(a^{\gamma'})$ uniformly on the first $n$ rows, with $0<\gamma'<\gamma$ fixed. Take $j$ to be the smallest difference. Then $\ell=O(na^{\gamma'})$, and (3) retains the multiplicity up to a factor $\exp(a^{o(1)})$ when $b$ is polynomial in $a$.

The [earlier evaluation at equal degree and dimension](../fermat-lifts/Fermat.md#3-a-basis-of-covariants-at-a-generic-point) has a smaller degree cost for that case. Here we quantify the [balanced form argument](../reverse-growth/Balanced.md) using an explicit tensor and a two-letter marginal. The [weight estimate](Weights.md) is independent of Theorem 1. The results are tools for the ordinary Foulkes comparison. The unrestricted conjecture remains open in this work.

## 2. A balanced tensor with quantitative rigidity

Use the unitary structure on $W$ from tensor powers, and let $|m\rangle$ be the normalized symmetrization of a word of content $m$. Take cyclic coordinate indices from $1$ to $n$. Put
$$
 \begin{aligned}
      c_i&=1+i/n,\qquad \delta=1/100,\\
      w_i^2&=1-\delta^2\left(1+\frac{r-3}r c_i^2
                                           +\frac3r c_{i-1}^2\right),
                   \qquad w_i>0,\\
      F&=\frac1{\sqrt n}\sum_i\Big(
           w_i |r e_i\rangle+
           \delta c_i |(r-3)e_i+3e_{i+1}\rangle+
           \delta |(r-7)e_i+7e_{i+1}\rangle\Big).
 \end{aligned}                                                       \tag{4}
$$
The $e_i$ denote unit vectors. The $3n$ contents have pairwise $\ell^1$ distance at least six, including when $n=2$, since $r\ge17$. Summing the squared coefficients gives norm one, and the mean occupancy of each letter is $r/n$. Off-diagonal first moments vanish by the distance condition. In particular for the differential action $D$ on $W$,
$$
                   \langle F,D(X) F\rangle=(r/n)\operatorname{tr}X. \tag{5}
$$

The two-letter density matrix $M$, obtained from $FF^*$ by tracing out all but two factors, is diagonal in the symmetric monomial basis. Indeed a cross term would require two contents to agree after the removal of two letters from each. For content $m'$ of weight two the diagonal entry is
$$
           \sum_m |\langle m|F\rangle|^2\,
              \frac{\prod_i\binom{m_i}{m'_i}}{\binom r2}.
$$
Every eigenvalue on $D_0=\operatorname{span}\{e_i^{\otimes2}\}$ is at least $0.99/n$, and each on its orthogonal complement is at most $0.01/n$, since only the small terms involving that pair can contribute there.

Take $K=\mathrm{SU}(n)$ and $\varphi(U)=\langle F,UF\rangle$ with inner product linear in the second entry. Put $e=\sqrt{1-|\varphi(U)|}$. We claim
$$
                 \min_{\zeta^n=1}\|U-\zeta I\|_{\rm F}
                             \le 10^4 r n^{7/2} e ,                 \tag{6}
$$
where $\|\cdot\|_{\rm F}$ is the Frobenius norm. The claim is immediate if $e\ge(1000rn^3)^{-1}$, since the left side is at most $2\sqrt n$.

Otherwise choose a phase $\xi$ with $\|UF-\xi F\|=\sqrt2 e$. By testing two-letter observables of norm one, the reduced density matrices differ by at most $2\sqrt2 e$ in operator norm. Thus $\|[M,U^{\otimes2}]\|_{\mathrm{op}}\le3e$. Apply the commutator to $e_i^{\otimes2}$ and use the eigenvalue separation. We get
$$
    1-\max_j|U_{ji}|^2\le1-\sum_j|U_{ji}|^4
       =\|\operatorname{proj}_{D_0^\perp}(Ue_i)^{\otimes2}\|^2
       \le(4ne)^2 .
$$
Each column is within $6ne$ of a coordinate vector times a phase. These coordinate vectors are distinct since two entries of squared modulus greater than $1/2$ cannot lie in one row. The resulting monomial unitary $U_0$ satisfies
$$
   \|U-U_0\|_{\rm F}\le6n^{3/2}e,\qquad
       \|U_0F-\xi F\|\le8rn^{3/2}e
$$
by telescoping the $r$ factors.

The nonzero coefficients with secondary exponent three have moduli separated from one another and from zero by at least $0.01n^{-3/2}$. The last bound is strictly smaller than this. Thus the underlying permutation fixes each such content, hence every primary letter. Write $U_0=\operatorname{diag}(z_i)$. Comparing the pure and mixed coefficients in (4) gives
$$
       |z_i^r-\xi|\le 9rn^2 e,\qquad
       |(z_{i+1}/z_i)^l-1|\le 810rn^2e\quad(l=3,7).
$$
By $7-2\cdot3=1$, $|z_{i+1}-z_i|\le2430rn^2e$. Consequently
$\|U-z_1I\|_{\rm F}\le2500rn^{7/2}e$.
Telescoping the eigenvalue product gives
$|z_1^n-1|\le\sqrt n\|U-z_1I\|_{\rm F}$.
The nearest $n$-th root of unity $\zeta$ satisfies
$|z_1-\zeta|\le\pi |z_1^n-1|/(2n)$.
This proves (6).

## 3. Averaging and the degree bound

First take $0\le\ell\le n$, $d\ge B$. Write $A=V^{\otimes\ell}$. For each $v\in A$ average the map $x\mapsto\langle F^d,x\rangle v$ under $K$ acting on both domain and target. The result is $K$-equivariant, hence $G$-equivariant with the determinant power in (1), by complexification and equality of scalar degrees. Its value at $F^d$ is
$$
                    B_0v=\int_K \overline{\varphi(U)}^{\,d}
                                            U^{\otimes\ell}v\,dU
$$
for Haar probability. The integrand is invariant under the center by $rd\equiv\ell\bmod n$.

Consider first the region $e\le d^{-3/8}$. By (6) write
$U=\zeta\exp X$ with $X$ skew Hermitian and
$$
        \|X\|_{\rm F}\le 2\cdot10^4 r n^{7/2}d^{-3/8}.
$$
Indeed the principal logarithm after removing $\zeta$ has this bound by the phase and chord inequality. The hypotheses give
$$
         \max(r,\sqrt n)\|X\|_{\rm F}\le
         2\cdot10^4(n+r)^{11/2}/(16(n+r))^6<0.01 .
$$
Hence the trace, a multiple of $2\pi i$, is zero.

Let $\kappa=r\|X\|_{\rm F}$ and $v_2=\|D(X)F\|^2$. The spectrum of the skew Hermitian $D(X)$ has modulus at most $\kappa$. By (5) and Taylor's formula on the imaginary axis,
$$
       \left|\varphi(\exp X)-1+\tfrac12 v_2\right|
                                      \le\kappa v_2/6 .
$$
It follows that $v_2\le3e^2$ and
$|\arg\varphi(\exp X)|\le\kappa v_2/3$.
Also
$$
   v_2\ge \frac{0.99}n\left(r^2\sum_i |X_{ii}|^2+
                             r\sum_{i\ne j}|X_{ij}|^2\right).
$$
In fact the images of distinct monomials of (4) under $D(X)$ have disjoint supports by the distance bound. Retaining just the pure powers gives the displayed estimate using the normalized monomial basis.

Thus $\|X\|_{\rm F}\le2\sqrt{n/r}\,e$, and
$$
  d|\arg\varphi(\exp X)|\le 2\sqrt{nr}\,d^{-1/8}<1/10,\qquad
  \|(\exp X)^{\otimes\ell}-I\|_{\rm op}\le\ell\|X\|_{\rm F}<1/10 .
$$
For every unit $v$ the real part of the integrand tested against $v$ is at least $\tfrac12|\varphi(U)|^d$ throughout this region.

The ball $\|U-I\|_{\rm F}\le1/(4rd)$ lies in this region and has $|\varphi(U)|^d\ge(1-1/(4d))^d\ge1/2$ by telescoping. Its Haar probability is at least
$(1+8rd\sqrt n)^{-2n^2}$. Indeed take a maximal separated set at that radius. Its balls cover $K$, while the half-radius balls are disjoint in the ambient Euclidean space of dimension $2n^2$, contained within the ball of radius $\sqrt n$ plus the half-radius.

On $e>d^{-3/8}$ the contribution in operator norm is at most $\exp(-d^{1/4})$. This is less than one quarter of the ball bound, since $1+8rd\sqrt n\le d^2$, $\log d\le3 d^{1/8}$, and $d^{1/8}\ge256n^2$. Consequently
$\Re\langle v,B_0v\rangle>0$. The operator is invertible, proving (1) in the first range.

For the second range split $\ell$ into blocks of length $\gcd(r,n)$, possible by the residue condition. Use on each block a degree in $[B,B+n)$ with the required residue. The unused degree is at least $B$ and permits tensor order zero. Multiply the resulting covariants, taking the tensor product of their values. The scalar factor can take value one and simple tensors span. This proves Theorem 1. $\square$

## 4. From generic evaluation to multiplicities

More generally let $R=\operatorname{Sym}(W)$ and $M$ be any torsion-free equivariant $R$-module with compatible $G$-action. Take an irreducible $\mathbf S_\sigma V$ in a finite dimensional subspace of $M$ stable under $G$. We can retain a space of its embeddings into $M$ under further linear conditions if those conditions are preserved throughout the construction. We spell out the version needed here. In this section the two labels need only satisfy $|\lambda|-|\sigma|=rd$, the containment and the degree and residue requirements. Their sizes individually need not be multiples of $r$.

Set $\theta=\lambda-(j^n)$. Choose a partition $\mu\vdash\ell$ with $c^\theta_{\sigma,\mu}>0$, possible by containment and the skew Schur expansion. Fix a nonzero inclusion
$$
     J:\mathbf S_\lambda V\longrightarrow
              \mathbf S_\sigma V\otimes E,\qquad
                   E=\det^j\otimes\mathbf S_\mu V .
$$
Using Theorem 1 on $V^*$ and projecting to the Schur summand gives $D_1=\dim E$ equivariant maps $C_i:E\to R_d$ whose evaluations on a generic form in $W^*$ are a basis of $E^*$. Equivalently these $D_1$ linear forms on $E$ with polynomial coefficients are a basis after extending to the fraction field of $R$.

For each embedding or equivariant map $A:\mathbf S_\sigma V\to M$, take the $D_1$ maps
$$
                             \operatorname{mult}(A\otimes C_i)J .
$$
If all vanish, the basis property over the fraction field and torsion-freeness give $(A\otimes\mathrm{Id}_E)J=0$. The contractions of $J$ against all of $E^*$ span $\mathbf S_\sigma V$ by irreducibility, so $A=0$. The maps together are injective. Their number is at most $(1+\ell)^{\binom n2}$ by the Weyl dimension formula. Taking $M=R$ proves (3).

For the version with further rows, work in $M=\operatorname{Sym}(\operatorname{Sym}^r\mathbb C^N)$, $N>n$. Take the subspace of fixed later-row weights killed by every raising operator $E_{ij}$ with $i<j$, $j>n$. It is stable under the first $\mathrm{GL}_n$ and under multiplication by $R$, since that ring uses only the first $n$ letters. This subspace is torsion-free over $R$ as a submodule of a polynomial ring. Its highest vectors for the first $n$ letters are exactly the full highest vectors of the specified later weights. Consequently (3) holds with the shared later rows, using the first $n$ parts in the construction. For $n=1$ and difference $rd$ in the first part alone, simply multiply by the $d$-th power of the single generator on the first letter.

## 5. An application to the ordinary comparison

Suppose $b>a$, $c=\lambda_1>b$ is even and $\ell(\lambda)\le a$. Put $r=c-a$, $k=c-b$, and
$$
       \omega=(c-\lambda_a,\ldots,c-\lambda_1),\qquad
                              \beta=(c^{b-a},\omega).
$$
Omit trailing zeros. Matrix Cauchy, duality at rank $a$ or $b$ and twisting by $\det^c$ give
$$
       [s_\lambda]h_a[h_b]=m_k(\omega),\qquad
       [s_\lambda]h_b[h_a]=m_r(\beta).
$$
The twist is trivial on permutations since $c$ is even. If $r\ge17$ we may use (3) with $\lambda$ there replaced by $\beta$. This reduces the lower estimate to multiplicities in fewer sites and allows separate corrections at different ranks. The argument for (3) uses a polynomial algebra and does not directly give the analogous correction in an exterior algebra.
