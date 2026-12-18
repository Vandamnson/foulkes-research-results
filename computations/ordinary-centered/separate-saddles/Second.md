# The transfer estimate for a lower partition with bounded square sum

Local research draft, 15 December 2026. We use [Transfer](Transfer.md) and replace $\beta_1=O(n)$ by
\[
                   \sum_i\beta_i^2\le C_0 n^3,\qquad N\asymp n.    \tag{1}
\]
We also require that the reduced operator $W^{ij}$ of Transfer (1) commute with $D_{ij}$ and its adjoint, where $D$ is defined below. This holds for the minimized operators of [Minima, Section 3](Minima.md). The claim is that Transfer (2) holds for $0\le t\le c_0/\sqrt n$ with a sufficiently small fixed $c_0>0$. In particular for $|\bar k-\mu|=O(1)$, $v_i=|K_i-\mu|/n$ we have
\[
               \mathbb E_W e^{c_0\sqrt n\sum_{i\in I}v_i}
                            \le C_1^{|I|}.                         \tag{2}
\]

## 1. A second use of the same replacement

Let $Q=\sum E_{ij}\otimes e_{ji}$, and $D_{ij}=(Q^2)_{ij}$ in the defining representation block notation. As in [Square, Section 1](../tilted-weights/Square.md),
\[
 \begin{gathered}
       \|Q\|\le\max(\beta_1,N)=O(n^{3/2}),\qquad
        D_{ii}=\sum_j E_{ji}E_{ij}\ \ge\ 0,\qquad
        \sum_i D_{ii}=\kappa_\beta I_V,\qquad \kappa_\beta=O(n^3),\\
                   [E_{ij},D_{ij}]=D_{ii}-D_{jj}\quad(i\ne j).
 \end{gathered}                                                     \tag{3}
\]
In particular $D_{ij}$ has weight $e_j-e_i$ and commutes with all permutations off $i,j$. It intertwines the reduced full class sums at every upper parameter since the other contents are unchanged. Thus it intertwines their joint spectral minima, proving the additional hypothesis for Minima. The same applies to $D_{ji}$.

Use the notation $W_t,W_t^{ij},\langle\cdot\rangle_t,U$ of Transfer. We claim
\[
                    \langle D_{ii}\rangle_t\le C n^2
                               \quad (0\le t\le c_0/\sqrt n)        \tag{4}
\]
uniformly in $i,I$. First replace $W_t$ by $W_t^{ij}$ **in the trace of $D_{ii}-D_{jj}$**. By positivity of each diagonal block and the operator comparison, the cost after dividing by the unchanged $\operatorname{Tr} W_t$ is at most
\[
           (e^\epsilon-1)\big(\langle D_{ii}\rangle_t+
                                             \langle D_{jj}\rangle_t\big).
\]
Here $\epsilon=o(1)$ as in Transfer. There is no factor $\|Q\|$ on this error.

In the reduced trace now replace the difference by the commutator in (3). Since the two factors preserve all other contents and commute with $W^{ij}$, cyclicity gives
\[
    \operatorname{Tr} W_t^{ij}[E_{ij},D_{ij}]
         =\operatorname{Tr} W_t^{ij}
               \big(1-e^{t(U(K+e_j-e_i)-U(K))}\big) E_{ij}D_{ij}.
\]
Indeed move $E_{ij}$ in the second product through the trace and then through $e^{tU}$, evaluating the scalar on the weight immediately before the raising operation. The absolute value of the scalar in parentheses is at most $C t$. Weighted Cauchy–Schwarz and the operator comparison thus bound the normalized absolute trace by
\[
                 C t\sqrt{\langle E_{ij}E_{ji}\rangle_t
                                         \langle D_{ji}D_{ij}\rangle_t}.
\]
Both operators inside these expectations are positive. Reversing the order of the two $E$ operators costs a factor $\le e^{2\epsilon+2t}$ by the same reduced cyclic trace on that pair and comparison on each side. Hence the sum over $j\ne i$ of the first expectations is at most $C\langle D_{ii}\rangle_t$. The sum of the second expectations is at most $\langle(Q^4)_{ii}\rangle_t\le\|Q\|^2\langle D_{ii}\rangle_t$.

Sum the estimates by Cauchy–Schwarz and use the scalar identity in (3). This gives
\[
    N\langle D_{ii}\rangle_t \le \kappa_\beta
       +(e^\epsilon-1)(N\langle D_{ii}\rangle_t+\kappa_\beta)
                          +C t\|Q\|\langle D_{ii}\rangle_t .
\]
Choose $c_0$ so that $C t\|Q\|\le N/4$ throughout the interval and take $n$ large enough that $e^\epsilon-1\le1/4$. Absorption proves (4). This argument permits arbitrarily slow convergence of $\epsilon$ to zero even at the largest lower scale allowed in (1).

The proof of [Transfer, (2)](Transfer.md) only needs (4) when summing the right side of its equation (4). Apply that proof with this replacement to obtain the claimed interval and (2).

## 2. Bounds used in integration

We record details because the moment in (2) now has a small fixed coefficient. Let $\phi(v)=\min(v^2,v)$ for nonnegative $v$, $S_0=\sum_i\phi(v_i)$ and $b_i^*=e^{C_2 P v_i}-1$ for $P=o(\sqrt n)$. For every fixed $A>0$, all large $n$, we have
\[
                  \mathbb E_W e^{A S_0}\le C_A .                  \tag{5}
\]
Indeed $e^{A\phi(v)}-1\le A v^2 e^{A v}\le(C_A'/n)e^{c_0\sqrt n v}$ for $v\ge0$. Expand the product and apply (2). Similarly $b_i^*\le(C P/\sqrt n)e^{c_0\sqrt n v_i/3}$ eventually. For fixed $C_3>0$, $y\ge0$ and any event $\mathcal E$, expansion over subsets followed by Hölder with exponents $3,3,3$ gives
\[
   \mathbb E_W\!\left[\mathbf1_{\mathcal E}e^{A S_0}
                             \prod_i(1+C_3 y b_i^*)\right]
     \le C'_A \Pr_W(\mathcal E)^{1/3}
                               \exp(C_4 n y P/\sqrt n).            \tag{6}
\]
Use (5) at $3A$ and (2) on the third powers of the factors selected from the product.

For any fixed $\epsilon_0,\eta>0$ and sufficiently large fixed $L_0$, the simultaneous conditions
\[
 \max v_i\le\epsilon_0,\quad \sum_i v_i^2\le L_0,\quad
 \max b_i^*\le n^{1/32},\quad \sum_i b_i^*\le\eta n                 \tag{7}
\]
hold except with probability $O_L(n^{-L})$ for every fixed $L$. The two maxima follow by a union bound and (2), as $\sqrt n/P\to\infty$. For the square sum use the order-statistic argument of [Square, Section 3](../tilted-weights/Square.md), which uses only (2) and gives $e^{-c\sqrt n}$. For the last bound on the event of the second maximum apply (6) with $C_3=1$, $y=n^{-1/32}$, using $\log(1+yb_i^*)\ge y b_i^*/2$.
