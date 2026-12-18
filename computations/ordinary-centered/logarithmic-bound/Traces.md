# Permutation traces at logarithmic variation

Use [Accuracy](Accuracy.md), including its notation and assumptions. By increasing the absolute $A$, for every sufficiently large $H\ge\log(2+n+F)$ and $w=x/F^2\ge A H$ we have
\[
             |\chi_n(\pi)|/K_n\le \exp(-c k w)
                         \quad(k=|\operatorname{supp}\pi|\ge2).    \tag{1}
\]
Consequently
\[
          [s_\lambda]h_n[h_d]=(1+O(e^{-c'w}))K_n/n!>0 .            \tag{2}
\]
All constants are absolute. Here $d=|\lambda|/n$ is integral and $F$ bounds the normalized width.

## 1. The balanced probability of an exit

At a current rank $j$ write $v$ for the variance, $B$ for the working upper width bound and $u=v/B^2$. Use $\log(2+j+3B)\le2H$ and $u\ge A_*H$ with a sufficiently large $A_*$ throughout. At a split set
\[
                \eta=D_1\big(H^{-1}+\sqrt{k u/j}+(u/j)^{1/3}\big).
\]
For $D_1$ sufficiently large and $\eta\le1/5$ we claim that under balanced restriction to $l=\lfloor j/2\rfloor$ coordinates, except with probability at most $e^{-c_2 j\eta^2}$,
\[
                 |v_l/v-1|\le\eta,\qquad B_l\le(1+\eta)B.          \tag{3}
\]
Here $B_l$ is the actual width. Indeed (4) of Accuracy holds since $u\eta\ge A_* D_1$ and $j\eta^3\ge D_1^3 u$. On every stopped prefix of Section 2 there the true balanced probability relative to $Q_{\rm stop}$ is exactly $e^{f_s-f_j}$, by telescoping. Use (1) of Accuracy with size parameter $3H$ at both endpoints, with widths $B$ and $(1+2\eta)B$, increasing $A_*$ for the bounded change of $u$. Thus
\[
              |f_s-f_j|\le C'(j/H^2+u^{2/3}j^{1/3}).
\]
The second term is the reason for the cube root in the split parameter. The coefficient $C'$ is independent of the choice of small $\epsilon_0$ in Accuracy. Taking $D_1$ large, the cost is at most $c_1 j\eta^2/2$ where $c_1$ is the exit exponent in (5) there. This proves (3).

## 2. Choice of constants and iteration

First choose $D_1$ as above. Then choose a large constant $\Theta$ so that $D_1(\Theta^{-1/2}+\Theta^{-1/3})<1/6$. Split only for $j>\Theta k u$. Then $\eta\le1/5$ once $H$ is sufficiently large, and the moved positions fit into the retained half. For $j\le\Theta k u$ use the second estimate in (2) of Accuracy with $\epsilon_0<c_0/(2\Theta)$, reducing $\epsilon_0$ further if needed there. This gives the terminal bound $e^{-c_0 k u/2}$. The order of these choices is permissible by the independence of $c_0,c_1,C'$ from $\epsilon_0$. Now fix $A_*$ sufficiently large for all these estimates.

On a good half take the next width bound $(1+\eta)B$. Then
\[
               5/9\le\frac{1-\eta}{(1+\eta)^2}
                               \le u_{\rm next}/u\le1 .
\]
Hence the successive values of $u/j$ increase by at least a factor $10/9$, while at each split $k u/j<1/\Theta$. The contributions from the last two terms of $\eta$ sum to an absolute constant by geometric summation backwards. The number of splits is at most $2H$, so the contributions from the first term do also. Consequently along any retained path the width bound and the variance stay within fixed factors of their initial values. In particular $u\ge c_*w$ with $c_*>0$ absolute. For large $H$ the log size bound persists, and taking the starting $A\ge A_*/c_*$ justifies the working lower bound on $u$. These estimates on prefixes justify using the hypotheses before each new split.

The normalized trace is the balanced expectation of the normalized trace on the retained sites, because only fixed coordinates were deleted. Equivalently branch one coordinate at a time, with transition probability $\mathbf1_{X=0}K_{j-1}(\mu)/K_j(\lambda)$. On discarded paths bound the normalized trace by one. Each split loses at most $e^{-c_2 j\eta^2}\le e^{-c_3 k w}$. Their sum and the terminal estimate yield (1).

Finally the multiplicity in (2) is the dimension of the permutation invariants on the balanced weight, by the Schur expansion of the tensor product of $n$ symmetric powers and permutation of its factors. There are at most $n^k$ permutations of support $k$. The sum of the errors from (1) is $O(e^{-c'w})$ after increasing the initial $A$ so $\log n\le c w/2$. The balanced weight multiplicity is positive by the two-coordinate strings, which give maximality at balanced content. This proves (2).

