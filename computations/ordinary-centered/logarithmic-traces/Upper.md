# A preliminary trace estimate

Local draft. Use the notation of [Lower](Lower.md). The mean $d$ is integral for the trace projection. Write $\chi_n(\pi)$ for the trace of the coordinate permutation on the weight space of content $(d^n)$, $k$ for its support size.

**Proposition.** There are absolute constants $A_0,C,c>0$ such that for sufficiently large $H$,
\[
 H\ge\log(2+n+B),\qquad u\ge A_0 H^2
 \quad\Longrightarrow\quad
   \frac{|\chi_n(\pi)|}{D_n}
       \le (2\pi v)^{-n/2}\exp(C n/\sqrt H-c k u).                     \tag{1}
\]
This includes the identity permutation. Constants in the conclusion are uniform for $A_0$ above a fixed threshold. Throughout, $n\ge c u$ and $\log(2\pi v)\le C_* H$ for an absolute $C_*$.

## 1. Two facts about restriction

We use the dimension measure on the ordinary interlacing chain of [Chain](../balanced-flags/Chain.md). Write $v_l$ for the variance parameter at dimension $l$. Until exiting $[v/2,3v/2]$, let $V_l$ denote this process, frozen at the first exit including the overshoot. Then for $n/3\le l\le n$,
\[
 \mathbb E\exp(t(V_l-v))\le \exp(C t^2 v B^2/n)
     \quad (|t|\le c n/B^2),\qquad
 \mathbb P(\text{exit by }l)\le 2 e^{-c n u}.                     \tag{2}
\]
In fact throughout these ranks interlacing gives spread at most $2nB$, so $W_l\le C B$. Changing one entry of the smaller interlacing label by one changes $v_{l-1}$ by at most $C B/n$ by differencing its formula. The variance process is an unconditioned martingale. Apply (5) of Chain conditionally before the exit and iterate. On an exit the stopped value is at distance at least $v/2$ from $v$. Use both signs of $t=c_0 n/B^2$ for a small enough $c_0$. The same estimate gives
\[
       \mathbb P(|v_l-v|>\epsilon v)\le 4 e^{-c\epsilon^2 n u}
                       \quad (0<\epsilon\le1/2) .                  \tag{3}
\]
This last assertion also holds for the unstopped process by adding the exit probability.

For a unitary $g$, deleting any $n-l$ eigenvalues bounds $|\phi(g)|$ by the dimension average of the absolute smaller normalized characters on the retained eigenvalues. Indeed each deleted scalar contributes only a power of modulus one in branching. The smaller labels need not have integral mean.

## 2. Retaining a selected set of fixed phases

For the Fourier integral of [Balanced, (5)](../balanced-flags/Balanced.md), write $g=ZP_\pi$ with $Z$ diagonal unitary. Globally $|\phi(g)|\le e^{-c k u}$ by [Relative, (1)](../balanced-flags/Relative.md) since $E(g)\ge k$. In particular $k\ge n/16$ costs enough to prove (1) pointwise. In the sequel $k<n/16$.

Let $I$ consist of at least $3n/4$ fixed phases in an arc of radius $w\le 1/(B H^{1/4})$. Use angles $\theta_i$ unwrapped in that arc and let $S_I=\sum_{i\in I}(\theta_i-\bar\theta_I)^2$. Branch away all other fixed phases, retaining all moved positions. Centering on $\bar\theta_I$ gives a traceless Hermitian phase matrix of norm at most $2w$, zero on the moved positions. After scalar rotation the unitary on the moved positions still has trace zero. The retained dimension is $l=|I|+k$. On the nonexiting paths (2), [Even](Even.md) bounds each absolute character by
\[
                \exp(-(1-C B^2w^2)v_l S_I/2-c k u).
\]
Here $S_I\le4nw^2$. Apply the stopped moment bound of (2) with $t=-(1-C B^2 w^2)S_I/2$, within its domain. The logarithmic cost is at most $C v B^2 S_I^2/n\le C v S_I/\sqrt H$. The exit term is absorbed after reducing the support coefficient since $v S_I=O(nu/\sqrt H)$ and $k\le n$. Thus
\[
            |\phi(g)|\le 3\exp(-(1-C/\sqrt H)v S_I/2-c k u).       \tag{4}
\]

## 3. Counting phases outside an arc

Set $t=1/(4B H^{1/4})$. If no arc of radius $t$ contains at least $3n/4$ fixed phases, each fixed phase is at angular distance at least $t$ from at least $n/8$ other fixed phases. By [Pairwise](Pairwise.md) we have $|\phi(g)|\le e^{-c n u/\sqrt H}$. The geometric mean with the global support bound suffices for (1) pointwise since $u/\sqrt H\gg H$.

Otherwise choose such an arc. Let $I$ consist of all fixed phases within $4t$ of its center, and $r=n-k-|I|$. Each of the $r$ other fixed phases has distance at least $3t$ from every fixed phase in the original arc. Pairwise gives $|\phi(g)|\le e^{-c r u/\sqrt H}$. Take its weighted geometric mean with (4), giving the pairwise estimate weight $1/\sqrt H$. This yields
\[
   |\phi(g)|\le3\exp\big(-(1-C/\sqrt H)v S_I/2-c k u-c r u/H\big). \tag{5}
\]

For each choice of discarded set put $p=|I|$. Fix one retained phase as origin by rotation, and unwrap the others relative to it using principal differences, which agree with the arc differences. Extending these to $\mathbb R^{p-1}$ bounds the integral of the Gaussian in (5) by
\[
                   \sqrt p\,(2\pi v(1-C/\sqrt H))^{-(p-1)/2}.
\]
Indeed the matrix of the centered sum of squares in these variables is $I-\mathbf1\mathbf1^\top/p$ with determinant $1/p$. All other coordinates have measure at most one. Relative to $(2\pi v)^{-n/2}$ the logarithmic cost is at most $C n/\sqrt H+C(k+r+1)H$. There are at most $n^r$ choices at size $r$, regardless of how the arc was selected. For $A_0$ sufficiently large the loss in $r$ is covered by $cru/H\ge c A_0 r H$, leaving a convergent geometric sum. The term $CkH$ is absorbed by the support saving, and $H=O(n/\sqrt H)$. Together with the pointwise regions this proves (1).

