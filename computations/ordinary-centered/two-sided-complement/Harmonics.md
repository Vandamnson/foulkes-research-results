# An ordinary Cauchy proof and the first differential

This note uses the notation of (1)–(4) in [the two-sided extraction](Extraction.md). Write M for [the mixed complement argument](../mixed-complements/Proof.md). The letter $E$ as a space denotes the $b$-dimensional slot space. The symbol $E(u,v)$ remains a correction factor. Put $L=\kappa_1$ and $N=|\kappa|$, with $L=0$ when $\kappa$ is empty. For (4) the following cut conditions suffice.

* If $k=0$, there is no extra condition.
* If $k>0$, take $\tau_n\ge k$ and assume $\tau_n\ge k+\ell(\kappa)$ or $\nu_k\ge L$.

These hypotheses include (3). For the first differential below we will not need the size of $\kappa$.

## 1. The two Cauchy kernels

For ordinary alphabets $X,r$ and slot variables $u=(u_1,\dots,u_b)$ put
$$
 \mathcal B(X,r;u)=\prod_{i,j}(1-X_i u_j)^{-1}
                    \prod_{h,j}(1-r_h/u_j)^{-1}.
$$
Let $s_\rho(u)$ denote the rational Schur character of highest weight $\rho$. Since $\ell(\theta)+\ell(\kappa)\le b$,
$$
 [s_\theta(X)s_\kappa(r)]\,D(X,r)\mathcal B(X,r;u)=s_\rho(u).       \tag{C1}
$$
Here the coefficient is taken in symmetric functions. To compute it one can specialize to $p$ variables $X$ and $q$ variables $r$ with $p+q=b$, $p\ge\ell(\theta)$ and $q\ge\ell(\kappa)$, since specialization kills only the longer labels.

Use $\Delta(v)=\prod_{i<j}(v_i-v_j)$ and $\delta_p=(p-1,\ldots,0)$. The determinant of the following $b$ by $b$ matrix with two row blocks is
$$
 \det\begin{bmatrix}
      (1-X_i u_j)^{-1}\\[1mm]
      (u_j-r_h)^{-1}
     \end{bmatrix}
 =(-1)^{\binom q2}\Delta(X)\Delta(r)\Delta(u)
     \left(\prod_j u_j\right)^{-q}D(X,r)\mathcal B(X,r;u).           \tag{C2}
$$
This is the Cauchy determinant with row parameters $1/X_i,r_h$ and column parameters $u_j$. It also follows on clearing denominators. The numerator is alternating in each block and in the columns. It vanishes when $X_i r_h=1$ because two rows become proportional. The product of the displayed factors exhausts the degree bound $b-1$ in each variable. To see the sign take the coefficient of $X^{\delta_p}r^{\delta_q}$ in the series on both sides.

Now take the coefficient of $X^{\theta+\delta_p} r^{\kappa+\delta_q}$. In the determinant the row exponents of $u_j$ become $\theta_i+p-i$ and $-\kappa_h-q+h-1$. Reverse the lower block and multiply each column by $u_j^q$. The result is the alternant with row exponents $\rho_i+b-i$. The reversal accounts for exactly the sign in (C2), including in the zero-label check. Dividing by $\Delta(u)$ proves (C1).

The kernel $\mathcal B$ is the character of
$$
 \mathcal M=\operatorname{Sym}(X\otimes E)
                  \otimes\operatorname{Sym}(R\otimes E^*),
$$
using the same symbol for the first alphabet and its space. On the slot side take weight $(s^b)$ and then the trivial or sign subspace for permutations of the $b$ slots, according to $\epsilon=1$ or $-1$. Call this exact operation $\Pi_\epsilon$. It commutes with the two auxiliary groups. Each slot of the given weight contributes one copy of
$\bigoplus_{h\ge0}\operatorname{Sym}^{s+h}X\otimes\operatorname{Sym}^h R$.
Consequently
$$
 \Pi_\epsilon\mathcal M
 =F_\epsilon^b\left(\bigoplus_{h\ge0}
         \operatorname{Sym}^{s+h}X\otimes\operatorname{Sym}^h R\right).
$$
All calculations are finite at each $R$ degree. Twisting the slot module of character $s_\rho$ by $\det^L$ adds $L$ to each weight and multiplies the permutation action by $\operatorname{sgn}^L$. By ordinary matrix Cauchy the dimension of $\Pi_\epsilon$ on that module is exactly (1). Therefore our answer is the $s_\theta(X)s_\kappa(r)$ coefficient of $D(X,r)\Pi_\epsilon\mathcal M$.

## 2. Extracting the positive type

Specialize $X$ to the even letters $U,Z$ and odd letters $V$. On power sums this means $p_j(X)=p_j(x)+p_j(z)+(-1)^{j-1}p_j(y)$. By the graded permutation rule, or by splitting the symmetric algebra slot by slot before projection, $\Pi_\epsilon\mathcal M$ has character $\mathcal K$ through degrees $B,N$. Also
$$
 D(X,r)=D(x,r)E(y,r)D(z,r).
$$

We first justify the positive-type extraction of M (5) for any virtual Schur combination, needing only $\tau_n\ge k$. The proof of M §2 is linear. For a single shape $\gamma$ the skew sum there has terms
$$
 (-1)^{|\xi|-|\xi_0|}s_{(\xi/\xi_0)'}(z)s_{\gamma/\xi}(z),
 \qquad \xi_0=(\tau,\nu'),\quad \xi_0\subseteq\xi\subseteq\gamma_H.
$$
If any term contributes to $s_\zeta(z)$ then some $\delta\subseteq\zeta$ contributes to $s_{\gamma/\xi}$. In particular $\gamma_i-\xi_i\le\delta_1$ and $\gamma'_j-\xi'_j\le\ell(\delta)$ for all $i,j$. Indeed $s_\delta$ occurs in the product of the $\delta_1$ elementary functions indexed by its column heights, so Pieri adds at most $\delta_1$ boxes per row. Transposition gives the other inequality.

Hence $\gamma/\gamma_H$ has width at most $\zeta_1\le\tau_n-k$ and, if $k>0$, height at most $\ell(\zeta)\le\nu_k$. These bounds follow by using row $n+1$ and column $k+1$ respectively. They give the required separation in both rows and columns from $\gamma_H/\xi$ for **all** $\xi$ in the sum. The southeast factor therefore comes out, and the remaining skew sum is zero unless $\gamma_H=\xi_0$, by branching against opposite power sums. If no term contributes to $s_\zeta$ the answer is zero already. This proves the positive-type extraction. The argument includes $k=0$ and empty remainders.

We may thus take the typical part of the product, divide by $P(x,y)$ and apply the two corrections $D(x^{-1},z)E(y^{-1},z)$ before selecting the four labels. It remains to explain why the typical projection may be taken on $\mathcal K$ alone. By exterior Cauchy,
$$
 D(x,r)E(y,r)=\sum_\gamma (-1)^{|\gamma|} HS_\gamma(x,y)s_{\gamma'}(r).
$$
Only $\gamma'\subseteq\kappa$ can contribute. Products of hook Schur functions obey the ordinary Littlewood–Richardson expansion with the vanishing types dropped, by the power sum substitution. A typical type stays typical by diagram containment.

When $k>0$, a type $\xi$ with $\xi_n<k$ also has $\xi'_k<n$. A typical type $\omega$ arising from this $\xi$ times $HS_\gamma$ satisfies
$$
 \omega_n\le k-1+\gamma_1\le k-1+\ell(\kappa),\qquad
 \omega'_k-n\le \gamma'_1-1\le L-1
$$
by the same Pieri bounds. After division by $P$, these are bounds on the last row and column labels. Tensoring with the two dual corrections cannot increase them, by adjunction and diagram containment. Either stated cut condition excludes such a contribution. Thus the smaller typical projection suffices and (4) follows.

## 3. The unsigned upper bound

Without the factor $D(X,r)$ the coefficient of $s_\theta(X)s_\kappa(r)$ in $\mathcal B$ is the character of $S_\theta E\otimes S_\kappa E^*$. Its summand of highest weight $\rho$ occurs once, generated by the product of the two highest vectors. Since $\Pi_\epsilon$ is exact, the multiplicity of $\theta,\kappa$ in $\Pi_\epsilon\mathcal M$ is at least (1). Under the mixed specialization the $\theta$ type contains the ordinary type $(\tau,\nu,\zeta)$ by taking its maximal hook and the leading term of the hook character, whenever $\tau_n\ge k$. All terms are positive. This proves the upper bound with $\mathcal K$ alone. Applied to the smaller slot space of dimension $a$ in (2) it gives (7). An ordinary diagonal weight space at $(\tau^-,\nu)$ may also be used while retaining the two auxiliary Schur labels, since it contains the corresponding highest vectors.

## 4. Two or four first corrections

For $k=0$ impose no cut condition. For $k>0$ assume $\tau_n\ge k+1$ or both $\tau_n=k$ and $\nu_k\ge1$. Put
$$
    \mathcal Q=\mathcal K^+/P(x,y),\qquad
    [M]=[s_\tau(x)s_\nu(y)s_\zeta(z)s_\kappa(r)]M.
$$
With ordinary tensor products after the quotient, we claim
$$
 [\mathcal Q]\ \ge\ D_\epsilon(b,s;\rho)
 \ge\ [\mathcal Q]-
 [\mathcal Q\otimes((U^*\otimes Z)\oplus(V^*\otimes Z)
                    \oplus(V\otimes R)\oplus(U\otimes R))].         \tag{C3}
$$
Terms involving $V$ vanish for $k=0$. In that case $\mathcal Q=\mathcal K$. In particular there is no cost for $Z\otimes R$ in (C3).

### Highest vectors for mixed letters

Use the order $U,V,Z$ for the homogeneous basis of $X$. Its tensor powers carry graded permutations. We recall why a nonzero Schur space $S_\gamma X$ has exactly one highest line for this order, annihilated by the strictly upper triangular matrix units.

On $X^{\otimes d}$ the diagonal actions of the homogeneous matrix units generate the commutant of the permutation action. Indeed identify the full endomorphism space with $\operatorname{End}(X)^{\otimes d}$ by the graded tensor convention. Conjugating by a graded permutation gives graded permutation of the factors on the latter space, as is checked on adjacent interchanges. Its invariant subspace is spanned by averages of simple tensors.

To obtain the average of $h$ homogeneous maps and $d-h$ identities, multiply the $h$ diagonal actions. Each action sums the given map over all positions. The terms with distinct positions are the desired average times $d(d-1)\cdots(d-h+1)$. Terms with coincident positions, grouped by the equality pattern, give scalar multiples of averages with fewer assigned positions by composing the maps at each repeated position. The signs on grouping depend only on the original parities and the equality pattern, since maps on distinct positions supercommute. Induction starting with the identity proves the commutant assertion.

The ordinary finite group decomposition therefore makes each nonzero Specht multiplicity space irreducible under the algebra generated by the diagonal actions. This space is $S_\gamma X$ and has the hook Schur character by the signed permutation calculation in M §2. A vector of lexicographically maximal weight is killed by the raising operators. Any homogeneous weight vector killed by them generates only a span of its own line and strictly lower weights. Indeed words in matrix units can be reordered with lower triangular units on the left, diagonal units in the middle and upper triangular units on the right. Each adjacent interchange costs a sign and a supercommutator of shorter word length. The latter is a linear combination of matrix units by direct multiplication. By irreducibility the highest line is unique, since the common kernel is a sum of weight spaces. This argument applies to any choice of order on the basis.

The leading label on $U,V,Z$ is obtained by taking the top $n$ rows of $\gamma$, the first $k$ column heights of what remains, and the remaining southeast partition. Indeed maximizing successively in the $U$ letters takes the top $n$ rows by ordinary skew branching. Each subsequent odd letter takes a vertical strip of maximal possible size, removing one column, and the last even letters again take rows. Each choice is forced at maximum size. If the remaining diagram does not fit the available letters, the Schur space vanishes. These three labels determine $\gamma$ uniquely, including when one block is absent.

Likewise, inside $S_\xi(U|V)$ the joint kernel of the maps from $V$ to $U$ is the ordinary module on the leading pair of labels. It is invariant under the two block groups, and every ordinary block-highest line there is a full highest line for this order, so there is exactly one such line. Complete reducibility of the ordinary block groups gives the assertion. Restricting the mixed polynomial algebra to $U|V$ decomposes it as a sum of these Schur spaces with auxiliary factors by the same finite permutation decomposition. The slot projection commutes with all the operators. Thus its joint kernel in $\Pi_\epsilon\mathcal M$ has character $\mathcal Q$ together with the leading pairs from atypical labels. Here and below use the full algebra through the indicated $Z,R$ degrees. Slots are even, and the positive symmetric algebra uses graded symmetry.

### Contractions on the full highest space

Write $x_{ij}$ for the generator indexed by a basis vector $i$ of $X$ and slot $j$ of $E$, and $r_{cj}$ for the generator indexed by a basis vector $c$ of $R$ and the dual slot $j$. Define
$$
 C_{ic}=\sum_{j=1}^b\partial_{x_{ij}}\partial_{r_{cj}},\qquad
 Q_{ic}=\sum_{j=1}^b x_{ij}r_{cj}.
$$
Odd derivatives are left exterior derivatives. Each $C_{ic}$ commutes with the slot group by duality. The operators $Q_{ic}$ act by multiplication and are adjoint to $C_{ic}$ in the inner product making ordered monomials orthogonal with squared norms the products of the ordinary exponent factorials.

Before applying $\Pi_\epsilon$, taking the full mixed highest label $(\tau,\nu,\zeta)$ and ordinary $R$ highest label $\kappa$ gives the slot representation $S_\theta E\otimes S_\kappa E^*$. Indeed the Cauchy decomposition on the positive side follows by taking simultaneous permutation invariants on $X^{\otimes d}\otimes E^{\otimes d}$ at each degree. The negative side uses ordinary Cauchy, and we have just shown that the mixed highest line specifies the shape uniquely.

Let $A_{jl}=\sum_i x_{ij}\partial_{x_{il}}$ and $B_{jl}=-\sum_c r_{cl}\partial_{r_{cj}}$ denote the two commuting slot actions of the matrix units. For $\Omega(H)=\sum_{j,l}H_{jl}H_{lj}$, direct expansion gives
$$
  \sum_{i,c} C_{ic}^* C_{ic}
    =-\sum_{j,l} A_{jl}B_{lj}
    =\tfrac12\big(\Omega(A)+\Omega(B)-\Omega(A+B)\big).
$$
The contracted element $\Omega$ is invariant by the trace pairing. On a highest weight $\alpha$ the scalar is
$$
 c(\alpha)=\sum_i\alpha_i(\alpha_i+b+1-2i)
$$
by commuting upper triangular units past their transposes. Write $\kappa^\vee$ for the negative reversed list padded on the left to length $b$. The supports of $\theta$ and $\kappa^\vee$ are disjoint, so $c(\theta)+c(\kappa^\vee)=c(\rho)$. The highest weight $\rho$ occurs once in the slot tensor product. Every other constituent has highest weight $\alpha$ strictly dominated by $\rho$, since tensor product weights differ from their highest sum by sums of positive roots.

Then $c(\rho)>c(\alpha)$ by pairing $\rho-\alpha$ with the strictly decreasing list $(\rho_i+\alpha_i+b+1-2i)_i$ and summing by parts. Positivity of the sum of squares proves that the full highest vectors killed by all contractions are exactly the slot summand of highest weight $\rho$. Passing to $\Pi_\epsilon$ gives dimension (1).

### Imposing the remaining equations

Inside $\Pi_\epsilon\mathcal M$ first take the joint kernel of the raising operators $V\to U$. For the ordinary block-highest vectors of label $(\tau,\nu,\zeta,\kappa)$ this gives dimension $[\mathcal Q]$. Next apply the following collections successively, at each step restricting to the joint kernel of all earlier collections.

| Equations | Additional factor in the target |
| --- | --- |
| Raising $Z\to U$ | $U^*\otimes Z$ |
| Raising $Z\to V$ | $V^*\otimes Z$ |
| $C_{ic}$ for $i\in V$ | $V\otimes R$ |
| $C_{ic}$ for $i\in U$ | $U\otimes R$ |

Here $i\in V$ means a basis index from that block, and likewise for $U$. All operations are equivariant for the ordinary block groups upon collecting the components with the indicated duals of the operator spaces. The images of the components still belong to the first joint kernel for $V\to U$. In fact the supercommutators of $V\to U$ with the four collections in order are zero, maps $Z\to U$, zero, and contractions with indices in $V$, up to signs. These identities follow by using $\sum_j x_{ij}\partial_{x_{hj}}$ for a raising operator from $h$ to $i$.

No leading pair of an atypical label can contribute to a target under the stated cut conditions. Its last row label is below $k$ and its last column label is zero. Only the last target can increase the last row label, by at most one, and that target leaves the column label unchanged. For $k=0$ there are no atypical labels. Thus the four ranks on the specified ordinary highest vectors are bounded by the four terms subtracted in (C3).

Finally the contractions with $i\in Z$ follow from those with $i\in U$ and the raising equations $Z\to U$, since their commutators give these contractions and $n\ge1$. The remaining kernel is therefore precisely the full highest vectors killed by all contractions. Its dimension was computed above. This proves (C3), with the two nonzero correction spaces $U^*\otimes Z$ and $U\otimes R$ when $k=0$.

### A boundary check

The hypotheses on a mixed cut matter. For $b=3$, $s=1$, $\rho=(3,1,-1)$, $n=2$, $k=1$, $\epsilon=1$, the labels are $\tau=(3,1)$, $\nu=(0)$, $\zeta=\varnothing$, $\kappa=(1)$. Neither mixed cut condition for (C3) holds. The actual answer is zero since $\bigwedge^3(\operatorname{Sym}^2\mathbb C^2)$ has label $(3,3)$ and $\rho^*=(4,2)$. But the projected expression in (4) gives one and even the lower bound in (C3) would be one. At $R$ degree zero the only label is $(3)$, which is atypical and removed. At degree one the product of the one-row types $(2)$ and $(2)$ contains the typical label $(3,1)$ once by Pieri. Thus taking the typical projection too early without the cut condition would lose a necessary correction.
