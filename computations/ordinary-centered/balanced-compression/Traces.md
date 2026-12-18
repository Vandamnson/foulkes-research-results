# Permutation estimates from many large rows

Let $H=\log b$, $n,d\le b$, $\lambda\vdash nd$, $\ell(\lambda)\le n$. Denote by $K$ the dimension of weight $(d^n)$ and by $\chi(\pi)$ the trace of site permutations on that space. Fix $\alpha_0,\gamma_0>0$. Suppose at least $\gamma_0 m$ parts of $\lambda$ are at least $\alpha_0 n d/m$.

**Proposition.** There are constants $\Theta,A>0$ and $\kappa>0$ depending only on $\alpha_0,\gamma_0$ such that for sufficiently large $b$,
\[
       A H^2\le m\le d^\kappa,\qquad n\ge2\Theta m
       \quad\Longrightarrow\quad
                  |\chi(\pi)|/K\le b^{-3k}
                         \quad(k=|\operatorname{supp}\pi|\ge2).    \tag{1}
\]
Consequently $[s_\lambda]h_n[h_d]=(1+o(1))K/n!>0$. The row count allows larger parts of any sizes satisfying the total degree.

## 1. A terminal rank depending on support

Apply [Transport](Transport.md) with $\delta=\gamma_0\psi(\alpha_0)/2$. With probability at least $1-4 e^{-c R}$ the terminal label $\nu$ at rank $R$ has at least $\gamma m$ parts at least $\alpha R d/m$ for positive constants $\alpha,\gamma$ from (5) there. This holds for $n\ge R\ge\Theta m$ provided $\Theta$ is sufficiently large and $d\ge C_\delta m H$. The latter follows for large $b$ from $m\ge H^2$ and $m\le d^\kappa$ once $\kappa\le1/3$. Take $\Theta$ large also so that $2m/\alpha\le R/4$. Then at least $3R/4$ parts at this rank are at most $\alpha R d/(2m)$.

Choose a large fixed $B_0$ below. Take
\[
              R=\min\big(n,\lceil\Theta m\max(1,k/(B_0 H))\rceil\big).
\]
All moved sites fit for large $b$. If $R=n$ the required row count holds deterministically, since $T_n\ge2\delta m$. Otherwise the exceptional probability is at most $b^{-5k}$ by taking $A$ large enough, as $R\ge\Theta m k/(B_0 H)$. Branching off only fixed sites expresses $\chi/K$ as the balanced expectation of the normalized trace on $\nu$. We bound that trace by one on the exceptional event.

## 2. Large supports

Write $D_R(\nu)$ for the dimension, $K_R$ for the balanced multiplicity in $\nu$ and $\phi_\nu$ for its normalized Schur character. For $g=ZP_\pi$ with diagonal unitary $Z$ on these $R$ sites, we have
\[
                           |\phi_\nu(g)|\le e^{-c_0 k m}.           \tag{2}
\]
To see this, clip all parts of $\nu$ at $h=\lceil\alpha R d/m\rceil$, giving a label $\bar\nu$. In the absolute flag integral [Flow, (4)](../balanced-flags/Flow.md), this just removes powers of absolute principal compression determinants bounded by one. The proof of [Relative, (1)](../balanced-flags/Relative.md) bounds this absolute integral itself by
\[
            \exp(-c\,v_R(\bar\nu) E(g)/W^2),\qquad
            E(g)=R-|\operatorname{tr}g|^2/R,\quad
            W=1+(\bar\nu_1-\bar\nu_R)/R .
\]
Indeed the first determinant estimate bounds the integral by the mean of $e^{-F_g}$ in that proof. Here $E(g)\ge k$ and $W\le C d/m$. The two groups in Section 1 imply $v_R(\bar\nu)\ge c d^2/m$, by the pairwise square identity $\sum(y_i-\bar y)^2=R^{-1}\sum_{i<j}(y_i-y_j)^2$. This proves (2).

For $k\ge B_0 H$, the rank is at most $2\Theta m k/(B_0 H)$. Maximality of the balanced weight gives
\[
                       D_R(\nu)/K_R\le (1+Rd)^R\le e^{3 R H}.
\]
Fourier projection to the balanced weight and (2) therefore bound the normalized trace by $e^{-c_0 km/2}$ when $B_0\ge12\Theta/c_0$. Fix such a $B_0$. This is at most $b^{-5k}$ eventually.

## 3. Small supports and the diameter

If $2\le k<B_0 H$, then $R=\lceil\Theta m\rceil$ for large $b$. At least a fixed positive fraction of the $R$ parts lie above $\alpha R d/m$, and at least a fixed positive fraction lie below $\alpha R d/(2m)$. The thresholds have difference at least $c d$. For every split of the indices into two groups of sizes $l,R-l$, a fixed fraction of the cross pairs have absolute difference at least $c' d$. Indeed clip and linearly rescale between the thresholds to get numbers in $[0,1]$ of variance bounded below. Their mean squared cross difference is the sum of the two within-group variances plus the squared difference of group means and hence bounds the full variance from above. Since each square is at most one this forces the asserted fraction. The original differences can only increase on shifting to $a_i=\nu_i+R-i$.

Every $g=ZP_\pi$ with a moved cycle has two eigenvalues at chord distance at least one. Project onto the line joining them and split at a gap at least $1/R$ in the sorted list. As in [the alternant estimate](../logarithmic-traces/Terminal.md), expanding along the group of size $l$ and bounding each internal character by its dimension gives
\[
 |\phi_\nu(g)|\le
   \sum_{|I|=l}
    \frac{\Delta(R)}{\Delta(l)\Delta(R-l)}
    \frac{R^{l(R-l)}}{\prod_{i\in I,j\notin I}|a_i-a_j|},
        \qquad\Delta(s)=\prod_{i<j\le s}(j-i).
\]
The factorial ratio costs at most $R^{l(R-l)}$ and the number of sets at most $4^{l(R-l)}$. Each remaining difference is at least one. Hence for constants depending only on the row count and $\Theta$,
\[
 \log|\phi_\nu(g)|\le l(R-l)(C\log(2R)-c\log d)
                        \le -c_1 R\log d .                         \tag{3}
\]
Take $\kappa$ sufficiently small that $\log(2R)\le2\kappa\log d$ at large $b$ gives this estimate with fixed $0<c_1<1/2$. We may decrease $\kappa$ further without changing $c_1$.

## 4. The angular volume

The saving in (3) by itself need not cover $D_R/K_R$. We bound the volume of the configurations on which the angles are very concentrated. Fix $0<\epsilon<c_1/10$ and consider arcs of angular radius $R/d$. This tends to zero by the choice of $\kappa$.

First suppose no such arc contains $(1-\epsilon)R$ eigenvalues. Delete the first $t=\lfloor\zeta R\rfloor$ **parts of the label** for a small fixed $\zeta>0$. Both separated groups of parts persist with proportions bounded below if $\zeta$ is small enough. Take $F=C_\zeta d/R$ as width bound on the remaining list of length $s=R-t$. In fact the largest remaining part is at most $R d/(t+1)\le d/\zeta$ and $s\ge R/2$. Its variance parameter is at least $c d^2/R$, so its $w$ is at least $c_\zeta R$. Take $C_\zeta\ge1$. In the notation of [Compression](../tail-compression/Compression.md), $J_R(g)\ge c'\epsilon R$ with $c'$ absolute since every phase has at least $\epsilon R$ other phases at angular distance at least $R/d$. Thus
\[
                   \log|\phi_\nu(g)|\le C t w-c w J_R(g)
                                            \le -c_2 R^2           \tag{4}
\]
by choosing $\zeta$ sufficiently small in terms of $\epsilon$ and the absolute constants in Compression. The choice is valid because the **same** $w$ multiplies both terms. The constant $c_2>0$ can be small. Since $R\gg H$ with $R/H\to\infty$, this pays for the entire weight normalization.

Otherwise an arc of that radius contains at least $(1-\epsilon)R-k$ fixed phases. There are at most $R 2^R$ ways to select a nonempty set of fixed sites and a reference member. After that reference phase is chosen, each other selected phase must be within $2R/d$ of it. Thus for independent uniform phases the measure of this region is at most
\[
                            R2^R(C R/d)^{(1-\epsilon)R-k-1}.
\]
For all $\nu$ we have $D_R/K_R\le\binom{Rd+R-1}{R-1}\le(Cd)^R$ by counting weak compositions and maximality. Combining with (3), the log cost including this normalization is bounded above by
\[
       -c_1R\log d+(\epsilon R+k+1)\log d+C R\log(2R).
\]
Since $k/R=O(H/m)=o(1)$, a further fixed reduction of $\kappa$ makes this at most $-c_1R\log d/2$. This choice uses only constants fixed before $\kappa$. Integration over the two regions bounds the normalized small-support trace by $b^{-5k}$ for large $b$ because $R\ge\Theta A H^2$, $k<B_0 H$ and $\log d\to\infty$.

Combining the two support ranges and the exceptional probability gives (1). Finally there are at most $b^k$ permutations of each support size, so the sum of the nonidentity normalized traces is $o(1)$. Averaging over the site permutations on the balanced space yields the stated invariant multiplicity.

