# Paying for one added site

This completes the ordinary comparison in [Double-log](Double-log.md). The problem is to cover small gaps when the loss in the lower bound for the ordered target can exceed the gain in dimension. We first extend the local enlargement argument to an interval with a fixed small upper bound on the variance divided by the squared degree.

## 1. A fixed-size subset

Let $2b/3\le a\le j<b$, $N=ab$, $d=N/j$ and $s=\lceil\log b\rceil$. Use $v_j$ for the variance parameter of the **full** label of size $N$ in rank $j$ and $K_j^*$ for its maximum weight multiplicity. For any fixed $c_1>0$ there is an absolute small $\delta>0$ such that
\[
            c_1 s^{11/2}\le v_j\le\delta d^2
                       \quad\Longrightarrow\quad
                   K_{j+1}^*\ge b^{10}K_j^*                         \tag{1}
\]
for sufficiently large $b$.

For $v_j\le d^2/s^2$ this follows from [Enlargement](Enlargement.md). Otherwise use a fixed subset size $s_0=4096$ in the disjoint-pair argument of [Ordered, Section 2](../balanced-flags/Ordered.md). Its mean energy $\xi_0$ is between $v_j/2$ and $2v_j$ for large $b$. The high-energy contribution above $12d^2/s_0$ is at most $8\xi_0^2 s_0/(12d^2)$ by (4) there. For this fixed size and $d$ large the inequality used there follows from $4s_0(d+2)^2\le s_0(s_0-1)(12d^2/s_0)/2$. Choose $\delta$ small enough that the high-energy contribution is at most $\xi_0/4$. At least $c v_j/d^2\ge c/s^2$ of the weight space can thus be taken on one fixed subset with local labels satisfying
\[
                       \xi_0/4\le Y\le12d^2/s_0.
\]
As in (6) of Ordered their spread $P$ is at least $c_{s_0}d/s$ and at least $s_0/32$ parts are at least $d/4$. In (7) of Ordered the ratio is at least
\[
               c_{s_0}' d^{-s_0}d^{s_0/32}(d/s)^{s_0-1}.
\]
This exceeds $b^{11}$ for large $b$, since $d\asymp b$ and $s_0/32-1=127$. After the loss $c/s^2$ in selection, the common enlarged weight and global rebalancing give (1).

## 2. Completing the comparison

Use the notation of Double-log at $n=b$. Write $r=b-1$, $l=a-1$, $q=b-a$, $m=|\rho|$, $F=B_r(\rho)$ and $w=x/F^2$. All implicit constants below are independent of the sufficiently large initial $A$. We may assume
\[
                          G\le C_0\sqrt{x H}                       \tag{2}
\]
for the absolute constant $C_0$ of [Window](Window.md), since otherwise Window proves the result. That proof only needs $w\ge C\log b$, guaranteed here.

The target estimate in Double-log and (3) of [Separated](Separated.md) give
\[
                         \log T\ge\log D_r-\log b!-C b/H^3 .
\]
We have $x\le C F m/r\le C F b$ and thus $F\le C b/w$. Weyl dimension gives $\log(D_r/D_l)\ge c q m/(rF)\ge c' q w$ as in Window, with $D_i=D_i(\rho)$. If $q\ge b/3$, this suffices with $S\le D_l$ by increasing $A$. If $q<b/3$ but the change in the tail variance numerator $qm+m^2q/(lr)$ exceeds half of $(r^2-1)x$, the same Weyl estimate gives logarithmic gain at least $c r w$ as in Window. Again it suffices. In the remaining cases $a>2b/3$ and
\[
              x/2\le x_l:=v_l(\rho)\le Cx,\qquad B_l(\rho)\le C F.
\]
The source gap is $G_s=(L-b)/(a-1)$, and $G_s-G=q(L-a-b+1)/(lr)\ge0$ since $G\to\infty$. Hence both orientations satisfy the trace hypotheses of Double-log for large enough initial $A$. In particular
\[
                    \frac TS=(1+o(1))\frac{K_b^*}{K_a^*}
                                              \frac{a!}{b!}.        \tag{3}
\]
Both endpoint multiplicities are positive. The source also satisfies $S\le 2D_l/a!$ by the centered upper bound in Window.

If $x\le H^{11/2}$ then $F=\sqrt{x/w}\le C H^{9/4}$. By (2), $G=o(b)$, so $m=r(a-G)\asymp b^2$. The Weyl gain $c q b/H^{9/4}$ thus dominates $C b/H^3+101q\log b$, proving the result in this case.

If $x>H^{11/2}$, separate the first row as in (4) of Window at both endpoints. The full variance at $a$ is at least $c x$ and at $b$ it is at most $C(x+G^2+G)\le C' x H$ by (2). Since the full variance numerator increases with rank, for each $a\le j<b$
\[
                     c x\le v_j\le C' x H,\qquad
         v_j/d_j^2\le C'' F H/b\le C''' H/w\le C'''/A.
\]
Here $d_j=ab/j$. By choosing $A$ larger we may apply (1). To obtain the factor $b^{100q}$ asserted in Double-log, use $b^{110}$ per step in (1). This is also valid with $s_0=4096$ since the exponent $127$ in the fixed-size case has a margin for the logarithmic factors, and the growing-size case gives every fixed power of $b$. Thus (3) yields $T/S\ge(1-o(1))b^{109q}$. This completes the proof without having to absorb a loss of order $b/H^3$ in a small Weyl gain.

