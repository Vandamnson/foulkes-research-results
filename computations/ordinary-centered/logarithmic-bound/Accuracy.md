# Accuracy of the balanced weight probability

Use [Parity](Parity.md). Let $p_n=K_n/D_n$, with $K_n$ the weight multiplicity at content $(d^n)$, and let $f_n=\log(p_n/P_n)$. Here $p_n$ is the probability of **all** coordinates balanced. Write $\chi_n(\pi)$ for the trace of a permutation of the coordinates on that weight, and $k$ for its support size.

**Proposition.** There are absolute $C,A$ such that whenever $H\ge\log(2+n+F)$ is sufficiently large and $w=x/F^2\ge A H$,
\[
              |f_n|\le C(n/H^2+w^{2/3}n^{1/3}).                    \tag{1}
\]
The coefficient $C$ may be fixed before choosing the small constant in the coarse estimate below, by enlarging $A$ and the required onset. This matters for [Traces](Traces.md).

## 1. A coarse estimate with an adjustable constant

For every sufficiently small fixed $\epsilon>0$ there is a threshold $A_\epsilon$ so that $w\ge A_\epsilon H$ implies
\[
          |f_n|\le\epsilon n,\qquad
          \frac{|\chi_n(\pi)|}{K_n}
                   \le\exp(\epsilon n-c_0 k w)                     \tag{2}
\]
with $c_0>0$ independent of $\epsilon$. The lower bound on $p_n$ follows from [Lower](../logarithmic-traces/Lower.md), since $R=O(1/w)$. For the upper bound adapt [Upper](../logarithmic-traces/Upper.md) as follows.

Choose a small fixed $\delta>0$. In Section 2 there take an arc radius at most $\delta/F$. The Gaussian coefficient changes by at most $C\delta^2$ from the even character estimate and the stopped variance bound. Indeed $S_I\le4n\delta^2/F^2$ and $Cx F^2 S_I^2/n\le C'\delta^2 x S_I$. The exit error $e^{-c n w}$ is absorbed at small $\delta$, with an absolute support coefficient. In Section 3 there take the small radius $\delta/(4F)$. With no arc containing three quarters of the fixed phases as counted there (at least $3n/4$ phases), the pairwise estimate gives $e^{-c\delta^2 n w}$. Its geometric mean with the global support estimate absorbs the full Gaussian cost when $A_\epsilon$ is large enough. The case $k\ge n/16$ uses the global estimate directly.

Otherwise give the pairwise estimate weight $\delta^2$ in the geometric mean with the retained Gaussian. The logarithmic saving on $r$ discarded fixed phases is at least $c\delta^4 r w$. The logarithmic integration and counting cost relative to $(2\pi x)^{-n/2}$ is at most $C\delta^2 n+C(k+r+1)H$. The $k$ term is absorbed by a fixed fraction of the support saving, the $r$ term by a fixed fraction of the discarded phase saving, and the remaining $C H$ can be made arbitrarily small relative to $n$ since $n\ge c w$. Summing in $r$ costs a bounded factor. Choosing $\delta$ small and then $A_\epsilon$ sufficiently large proves (2), using the lower estimate for the denominator and $|R|\le C/w$.

## 2. A stopped measure on half the ranks

Use the following unnormalized positive transition at every current label of integral mean $d$ and rank $j$:
\[
        Q(\lambda,\mu)=\mathbf1_{X=0}
                    \frac{D_{j-1}(\mu)}{D_j(\lambda)}
                    \frac{P_{j-1}(\mu)}{P_j(\lambda)} .
\]
Begin at rank $n$, and stop at $l=\lfloor n/2\rfloor$ or at the first exit from
\[
               |x_j/x-1|\le\eta,\qquad B_j\le(1+\eta)F,             \tag{3}
\]
including the exit step. The following estimates require only $w\ge A_* H$, $\log(2+n+3F)\le2H$, $0<\eta\le1/5$, and
\[
                       w\eta\ge L,\qquad n\eta^3\ge Lw              \tag{4}
\]
for sufficiently large absolute $A_*,L$. Write $Q_{\rm stop}$ for the product measure on these prefixes. Then
\[
 \begin{split}
      |\log Q_{\rm stop}(\text{all})|&\le C_0(n/w^2+1),\\
              Q_{\rm stop}(\text{exit})&\le e^{-c_1 n\eta^2}.        \tag{5}
 \end{split}
\]
Every endpoint of rank $s\ge l$ satisfies
\[
        |x_s/x-1|\le2\eta,\qquad B_s\le(1+2\eta)F .                 \tag{6}
\]
In fact a single variance jump within the initial bands is at most $C F^2$ by interlacing. The normalized width can increase by a factor at most $j/(j-1)$ since the mean stays $d$. This proves (6) using (4) and $w\le Cn$. In particular every central step is allowed, with $|Y|\le j/2$.

We give the details of (5) to separate it from any estimate on the true balanced measure. Row sums are $1+O(w^{-2}+1/n)$ by Parity until stopping, since the local variance parameter is comparable to $x$ and the working width bound at most $2F$. Normalizing each row to probability therefore costs at most the first line of (5) in either direction on every path. Under this normalization the increments $Y=j(x_{j-1}/x_j-1)$ satisfy
\[
         |\mathbb E_Q Y|\le C/w,\qquad
         \mathbb E_Q[Y^2 e^{c\sqrt w|Y|}]\le C/w
\]
conditionally on the current label. Indeed apply [Iteration, Section 2](../conditional-moments/Iteration.md), using (3) of Parity for the log correction and the conditional tail from Transfer for $Y$. The latter gives each fixed moment of order $i$ times $e^{c\sqrt w|Y|}$ bounded by $C_i w^{-i/2}$ for small $c$, by integration. For the first moment the Gaussian factor differs from one by $O(|Y|e^{C|Y|})$ and the correction is controlled by Cauchy–Schwarz. For the second estimate apply Cauchy–Schwarz to the fourth moment with the enlarged exponential and the exponential of the correction.

The stopped increment relative to $x$ is $(x_j/x)Y/j$. The accumulated drift is $O(1/w)\le\eta/2$. For $|u|\le c n\sqrt w$ the sum of conditional log moment bounds for centered increments is at most $C u^2/(nw)$ by Taylor's formula. The stopped value on a variance exit, including a simultaneous width exit, differs from its initial value by more than $\eta$. Testing at both signs of a small constant times $n\min(w\eta,\sqrt w)$ bounds the probability by
$2\exp(-c n\min(w\eta^2,\sqrt w\eta))$.

For a width exit use both signs of the fixed test $e^t-1=(1-\eta/4)/F$. [Tilt](Tilt.md) applies before each step with reference $F$ since $j\eta^3\ge x_j/F^2$. The initial moment is at most $\exp(Cw/\eta)$ by [Chain, (2)](../balanced-flags/Chain.md). Thus the integral under $Q_{\rm stop}$ of either terminal moment is at most
\[
                 \exp(C w/\eta+C(n/w^2+1+n\eta/w)).
\]
At a width exit the matching moment is at least $\exp(c n\eta^2-C)$ by Chain, Section 2, since the terminal rank is at least $l$. The conditional flag calculation there is for a single endpoint, and works also at ranks above $2n/3$. These estimates include the crossing step. By (4), $w/\eta\le n\eta^2/L$, $n\eta/w\le n\eta^2/L$ and $n/w^2\le n\eta^2/L^2$. Also $n\eta^2\ge Lw$. Taking $L$ large absorbs all losses for both exit estimates, proving (5).

## 3. Induction on the accuracy

The exact telescoping relation is
\[
                         e^{f_n}=\int e^{f_s}\,dQ_{\rm stop},        \tag{7}
\]
where $f_s$ is evaluated at the terminal label. It follows by iterating the restriction identity for $p_j$ up to the stopping rank. In particular (7) has no inverse factor depending on the unknown probability at the parent.

Let $r=11/20$, $\epsilon_i=r^i\epsilon_0$, and let $I$ be the first index with $\epsilon_I\le H^{-2}$. Take $H$ large enough that $I\ge1$. For $1\le i\le I$ put
$\eta_i=D\sqrt{\epsilon_{i-1}}$. First take $D$ large in terms of (4)–(5), with $c_1D^2\ge4$. Then take $\epsilon_0$ small enough that $\sum_{i\ge1}\eta_i<1/20$. It may be chosen arbitrarily smaller. Define
\[
 A_i=A_{i-1}/(1-6\eta_i),\qquad h_i=\sum_{m=1}^i 2\eta_m,\qquad h_0=0 .
\]
The product of the factors in $A_i/A_0$ is bounded by an absolute constant. Take $A_0$ large enough for (2) at $\epsilon_0$ with size parameter $2H$, for (5), and for the margins below.

We claim $|f_n|\le\epsilon_i n$ whenever
\[
 w\ge A_i H,\qquad \log(2+n+F)\le H+1-h_i,\qquad
                           n\ge w\epsilon_i^{-3/2}.                \tag{8}
\]
The base case (2) needs no rank cutoff. Suppose $i\ge1$. With $\eta=\eta_i$, (4) follows from $w\ge A_0 H$, $\epsilon_{i-1}>H^{-2}$ and the rank cutoff, increasing $D$ if necessary before fixing $\epsilon_0$. Use $F_s=(1+2\eta)F$ as an upper bound at **every** endpoint, whether it exited or reached the half rank. By (6),
\[
                     (1-6\eta)w\le w_s=x_s/F_s^2\le w .
\]
The log size can increase by at most $2\eta$. Also $s\ge\lfloor n/2\rfloor\ge r^{3/2}n$ at large $n$, so $s\ge w_s\epsilon_{i-1}^{-3/2}$. Hence (8) at index $i-1$ applies to every endpoint, including an exit very near the parent rank.

Write $U=C_0(n/w^2+1)$, $N=n\epsilon_{i-1}$. From (5) and (7),
\[
 \begin{split}
    e^{f_n}&\le e^{U+N/2}+e^{N-c_1 D^2 N},\\
    e^{f_n}&\ge e^{-N/2}(e^{-U}-e^{-c_1 D^2 N}).
 \end{split}
\]
By (8), $N\ge w$ and $U/N\le C_0(A_0^{-2}+1/w)$. Choose $A_0$ and the onset so this is below $1/50$. The displayed bounds give $|f_n|\le rN$, proving the induction. Notice the distinction between the half-rank bound for good paths and the larger allowed error for first exits.

Finally take $A$ above all $A_i$ and assume the original log size bound. If all cutoffs hold, index $I$ gives $|f_n|\le n/H^2$. Otherwise let $i\ge1$ be the first positive index with $n<w\epsilon_i^{-3/2}$. Then $|f_n|\le n\epsilon_{i-1}<r^{-1} w^{2/3}n^{1/3}$, using the unrestricted base at $i=1$. This proves (1) with a constant independent of the choice of sufficiently small $\epsilon_0$.

