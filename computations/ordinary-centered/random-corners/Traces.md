# Traces from one row and two restrictions

Research draft. Let $\lambda\vdash nd$ have length at most $n$, $n,d\le b$, $H=\log b$. Denote the dimension of its weight space of content $(d^n)$ by $K$ and the trace on it of a site permutation by $\chi$. The full rank $n$ Schur dimension is $D$.

**Proposition.** For absolute constants $A,B>0$ and $\kappa>0$, suppose
\[
   A H\le m\le d^\kappa,\quad m\le M\le m^2/(A H),\quad
                   n\ge B M,\qquad \lambda_m\ge nd/M .              \tag{1}
\]
Then for sufficiently large $b$, uniformly for permutations of support $k\ge2$,
\[
                           |\chi(\pi)|/K\le b^{-3k}.               \tag{2}
\]
Hence $[s_\lambda]h_n[h_d]=(1+o(1))K/n!>0$. The hypotheses permit $M/m$ to grow, so the row condition need not capture a constant fraction of the boxes at one scale.

## 1. A terminal bound

Let $\mu$ be a label of size $rd$ at large rank $r$, with $r\le d^\tau$ where $\tau$ is as in [Density](Density.md), decreased as necessary. Suppose every interval of length $d^{9/10}$ contains fewer than $r/20$ parts, counted with multiplicity. For $2\le k=o(r)$,
\[
                       |\chi_\mu(\pi)|/K_r(\mu)
                                  \le e^{-c_0 r\log d}.           \tag{3}
\]
It suffices throughout that $k/r\to0$ uniformly. To prove this, let $g=ZP_\pi$ with $Z$ diagonal unitary. Suppose its eigenvalues split into groups of sizes $l,r-l$ at cross distances at least $L$. In every split of the **row indices** with these sizes, at most a fifth of cross pairs have part differences less than $d^{9/10}$. Indeed for each index on the smaller side, the interval of twice this length around its part has fewer than $r/10$ parts by covering it by two intervals, while the other side has size at least $r/2$. The staircase increases the differences, and every shifted difference of distinct indices is at least one. The Weyl alternant split [Terminal, (2)](../logarithmic-traces/Terminal.md) thus gives
\[
        |\phi_\mu(g)|\le
                   (4 r L^{-1}d^{-18/25})^{l(r-l)},
                      \qquad \phi_\mu=s_\mu/D_r(\mu).              \tag{4}
\]
Here $\binom rl\le4^{l(r-l)}$, the factorial ratio is at most $r^{l(r-l)}$, and $(4/5)(9/10)=18/25$.

Every moved cycle gives two eigenvalues at chord distance at least one. Projection on their line and splitting at the largest gap gives $L\ge1/r$. By (4), with $\tau$ small enough and $r$ large,
\[
                       |\phi_\mu(g)|\le d^{-0.68 r}.
\]
If no arc of angular radius $d^{-1/2}$ contains $0.95r$ eigenvalues, we also obtain a split with $l,r-l\ge c r$ and $L\ge c d^{-1/2}/r$. Indeed order the projections on each of the real and imaginary axes separately and drop the smallest and largest $\lfloor r/100\rfloor$ values on each. If both remaining ranges are less than $d^{-1/2}/10$, at least $0.96r$ eigenvalues are in a square of diameter less than $d^{-1/2}/5$, hence within the specified arc around any one of them. Otherwise split at a largest consecutive gap inside the longer remaining range. Equation (4) now gives $|\phi_\mu(g)|\le d^{-c r^2}$.

In the other case the arc contains at least $0.95r-k$ fixed phases. Under independent uniform phases on the diagonal of $Z$, the probability is at most
\[
                        r 2^r(C d^{-1/2})^{0.95r-k-1},
\]
by choosing the subset and a reference phase and requiring the others to lie within twice that angular distance of it. Finally
\[
     \chi_\mu(\pi)/D_r(\mu)
                =\int(\det Z)^{-d}\phi_\mu(ZP_\pi)\,dZ,\qquad
             D_r(\mu)/K_r(\mu)\le(Cd)^r .
\]
The latter bound counts weak compositions and uses maximality at balanced content. The two angular regions give (3) since $0.68+0.95/2>1$.

## 2. The first restriction and larger supports

Choose $B$ sufficiently large, initially for [Threshold](Threshold.md) and then for the gap below. Fix a small $c_1>0$ below. For a support size $k$ take
\[
                     R=\min(n,\lceil\max(BM,c_1 k m)\rceil).
\]
All moved sites fit since $m\to\infty$. At each restriction we delete fixed sites only. Thus $\chi/K$ is the expectation of the normalized trace on the child for the fully balanced measure, by branching with the last weight fixed and the permutation on the retained sites.

For $\kappa$ sufficiently small, $d/M\ge C M H/m$ by $M\le m^2$, $H\le m$, $m\le d^\kappa$. At rank $R$ the label $\nu$ therefore has at least $c_2 m$ parts at least $h_0=c_2 R d/M$, except with probability $\exp(-c mR/M)$ by Threshold. We fix $0<c_2<1$ absolute. If $R=n$ the conclusion is deterministic. Otherwise $mR/M\ge c_1 k m^2/M\ge c_1 A k H$, so the failure probability is at most $b^{-6k}$ by taking $A$ large enough. Assume success.

The number $v$ of parts strictly above $h_0/2$ is at most $2M/c_2$ by total size. Choose $B$ so that $v\le R/1024$, $h_0\ge 8d$. With $u=\lfloor c_2 m\rfloor$ we have $\nu_u-\nu_{v+1}\ge h_0/2$. Thus [Large-gap](Large-gap.md) gives uniformly for all diagonal unitaries
\[
                     |\phi_\nu(ZP_\pi)|\le e^{-c_3 k m\log d},      \tag{5}
\]
since $\log(h_0/(2R))=\log(c_2 d/(2M))\ge\tfrac12\log d$ for small fixed $\kappa$. The constant $c_3$ does not depend on $A,c_1$.

When $c_1km\ge BM$ we have $R\le 2c_1km$. Projection costs at most $(Cd)^R$. Fix $c_1<c_3/10$. Then (5) gives a normalized trace at most $\exp(-c_3 k m\log d/2)\le b^{-6k}$ eventually, since $m\ge A H$ and $\log d\to\infty$.

## 3. The second restriction for small supports

Otherwise $R=\lceil BM\rceil$ and
\[
                     kH\le B M H/(c_1 m)\le B m/(c_1 A).           \tag{6}
\]
Take $r=\lfloor c_2 m/8\rfloor$. Then $r\asymp m$ and $k/r=O(1/H)$, so all moved sites still fit. At least $4r$ parts at rank $R$ are at least $h_0$ and at least $4r$ are at most $h_0/2$, with gap at least $d$. Take $\kappa$ small enough in terms of $\tau$ so $R\le d^\tau$, since $R\le Bm^2+1$.

Apply [Density, (1)](Density.md) for the fully balanced restriction to $r$. The failure probability is at most
\[
            (Cd)^R e^{-c r^2\log d}\le e^{-c_4 m^2\log d},
\]
since $R/r^2=O(1/(A H))$. This is at most $b^{-6k}$ eventually by (6). On success the terminal bound (3) is also at most $b^{-6k}$ by (6) and $\log d\to\infty$. Use the bound one on each exceptional normalized trace. The at most three contributions prove (2).

In the constant choices one may fix the absolute rank cutoff $\tau$ first, then the threshold constants including $c_2$, then $B$, then shrink $\kappa$ for all scale constraints. Choose $c_1$ after $c_3$ and $A$ sufficiently large last. The number of permutations of support $k$ is at most $b^k$. Averaging (2) on the balanced space proves the assertion about invariants, whose dimension is $[s_\lambda]h_n[h_d]$ by Schur–Weyl duality.

