# A centered lower-weight estimate

Local research draft for review, 15 December 2026. Let $N\asymp n$, $\ell(\beta)\le N$, $\mu=|\beta|/N$, and choose a scale $D$ with $c\sqrt n\le D\le C n$. Set
\[
    \kappa_N(\beta)=\sum_{i=1}^N(\beta_i-\mu)^2+
                             \sum_{i<j\le N}(\beta_i-\beta_j).
\]
Throughout this note pad partitions with zeros. We require
\[
                         \kappa_N(\beta)\le C n D^2.               \tag{1}
\]
Adding the same constant to every part at fixed rank leaves $\kappa$ unchanged. The mean of the whole label can be much larger than $D$.

Use $V=\mathbf S_\beta(\mathbb C^N)$, contents $K$, $v_i=|K_i-\mu|/D$, $S_0=\sum_i\min(v_i^2,v_i)$. Let $W$ be positive definite, preserving weight spaces and invariant under coordinate permutations. Suppose for every pair $i\ne j$ there is a weight-preserving $W^{ij}$ satisfying
\[
      e^{-\epsilon}W\le W^{ij}\le e^\epsilon W,\qquad\epsilon=o(1),
\]
commuting with $E_{ij},E_{ji}$ and with the two off-diagonal blocks $D_{ij},D_{ji}$ below. This includes $W=I$ and the separate minima used in [Extraction](Extraction.md).

**Proposition.** For a sufficiently small fixed $c_1>0$,
\[
       \mathbb E_W e^{c_1\sqrt n\sum_{i\in I}v_i}
                                \le C_1^{|I|}                      \tag{2}
\]
for every subset $I$, where the weight probabilities are $\operatorname{Tr}_{V_K}W/\operatorname{Tr}_V W$. Thus for fixed $A>0$, $P\ge1$ with $P=o(\sqrt n)$, $b_i^*=e^{C_2 P v_i}-1$, $y\ge0$ and any event $\mathcal E$,
\[
 \begin{split}
   &\mathbb E_W e^{A S_0}\le C_A,\\
   &\mathbb E_W\!\left[\mathbf1_{\mathcal E}e^{A S_0}
                       \prod_i(1+C_3 y b_i^*)\right]
                \le C_A' \Pr_W(\mathcal E)^{1/3}
                                     e^{C_4 n y P/\sqrt n}.        \tag{3}
 \end{split}
\]
For fixed small $\epsilon_0,\eta>0$ and sufficiently large fixed $L_0$, the following bounds hold outside a set of probability $O_L(n^{-L})$ for every fixed $L$:
\[
    \max v_i\le\epsilon_0,\quad
    \sum v_i^2\le L_0,\quad
    \max b_i^*\le n^{1/32},\quad
    \sum b_i^*\le\eta n.                                          \tag{4}
\]

## 1. Centering the block matrix

On $V$ put $F_{ij}=E_{ij}-\mu\delta_{ij}I$. These satisfy the same matrix-unit brackets and adjoint relations. Define
\[
      Q=\sum_{i,j}F_{ij}\otimes e_{ji},\qquad D_{ij}=(Q^2)_{ij}
\]
with $e_{ji}$ acting on the defining representation. Subtracting the scalar $\mu$ from the coupling of [Transfers](../tilted-weights/Transfers.md) subtracts it from each eigenvalue $\beta_l+1-l$. Thus
\[
   \|Q\|\le \sqrt{\kappa_N(\beta)}+N\le C'\sqrt n D,\qquad
   \sum_i D_{ii}=\kappa_N(\beta)I,\qquad D_{ii}=\sum_j F_{ji} F_{ij}\ge0 .
\]
For the scalar identity use the uncentered Casimir eigenvalue minus $N\mu^2$. As in [Second](../separate-saddles/Second.md), $[E_{ij},D_{ij}]=D_{ii}-D_{jj}$ for $i\ne j$. The off-diagonal blocks have weight $e_j-e_i$ and commute with permutations away from the pair.

## 2. Transfer with the new scale

Write $s=D/\sqrt n$, $x_i=K_i-\mu$, $h(x)=\sqrt{s^2+x^2}$, $g(x)=x/h(x)$, $U=\sum_{i\in I}h(x_i)$. Tilt by $W_t=e^{tU}W$ for $0\le t\le c_1/s$, with $c_1$ small enough to give $t\le1$. Write $\langle\cdot\rangle_t$ for its normalized trace.

Use precisely the comparison on $D_{ii}-D_{jj}$ in [Second, Section 1](../separate-saddles/Second.md). Replacing the weight by $e^{tU}W^{ij}$ before evaluating the commutator costs at most $(e^\epsilon-1)\langle D_{ii}+D_{jj}\rangle_t$. The reduced cyclic trace incurs $C t\sqrt{\langle E_{ij}E_{ji}\rangle_t\langle D_{ji}D_{ij}\rangle_t}$ since $U$ changes by at most two along a transfer. Reversal of $E_{ij}E_{ji}$ in the trace costs at most $e^{2\epsilon+2t}$. Off the diagonal $E_{ij}=F_{ij}$, so the reversed positive products summed over $j\ne i$ are bounded by $D_{ii}$. Also $\sum_jD_{ji}D_{ij}\le\|Q\|^2 D_{ii}$. Thus
\[
     N\langle D_{ii}\rangle_t\le \kappa_N(\beta)
       +(e^\epsilon-1)(N\langle D_{ii}\rangle_t+\kappa_N(\beta))
                 + C t\|Q\|\langle D_{ii}\rangle_t .
\]
Since $t\|Q\|=O(c_1 n)$, absorption gives $\langle D_{ii}\rangle_t=O(D^2)$.

Next use [the first transfer](../separate-saddles/Transfer.md) on $g(x_i)(K_i-K_j)$ for $i\in I$. Here $|g'|\le1/s$ and $|x_i|\le x_i g(x_i)+s$. The tilted expectations of $|x_j|$ are at most the one at $i$ by the same symmetry and interchange argument. Summing the reduced bounds yields
\[
        \langle |x_i|\rangle_t\le s+
             2(e^\epsilon-1)\langle |x_i|\rangle_t
                       +C(t+1/s)D^2/N \le O(s)+
                                   2(e^\epsilon-1)\langle |x_i|\rangle_t .
\]
Integrating the log derivative $\langle U\rangle_t\le C |I|s$ up to $c_1/s$ proves (2). The proofs of (3)–(4) now follow from [Second, Section 2](../separate-saddles/Second.md), which uses only the subset estimate for the normalized displacements.

## 3. Shapes in the unsigned expansion

Suppose $N=n-r$ for fixed $r$, $|\beta|=O(n^2)$ and let $\nu\subseteq\beta$ with $|\beta|-|\nu|\le rn$. Then (2) applies to the ordinary rank-$n$ content law of $\nu$, using the same reference $\mu$ and scale $D$ after increasing $C_1$.

First pad $\beta$ by $r$ zero parts. This increases $\kappa$ by
$r|\beta|+|\beta|^2(1/N-1/n)=O(n^2)$, allowed in (1). On removing $rn$ or fewer boxes the pair-difference sum changes by $O(n^2)$, and the sum of centered squares of $\nu$ is at most twice the corresponding sum at $\beta$ plus $2r^2 n^2$ by testing the old mean. Thus (1) persists. The change from $\mu$ to $|\nu|/n$ is $O(1)$, absorbed in (2) since $s$ is bounded below.
