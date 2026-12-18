# A large binary index with many exceptional rows

Continue [the boundary proof](Boundary.md) with $\delta_0a\le H=o(a^2)$. All comparisons are per unmarked target copy. Use $t$ for the polynomial variable measuring distance in steps of two from the highest binary weight. Let $X$ be the normalized unmarked target polynomial. Write
\[
       X(t)=\prod_{\square}\frac{1-t^{N_\square}}{1-t^{h_\square}},
       \qquad N_\square\in[\zeta_1a,Ca],\quad 1\le h_\square\le Ca .
\]
The $h$'s are the actual hook lengths, with a full initial interval of order $a$ from the ground column. Choose $s>0$ so that the mean $-\partial_s\log X(e^{-s})$ equals $H$. Write $r=e^{-s}$, $L=as$, and $V_X=\partial_s^2\log X(e^{-s})$.

## 1. Bounds for individual products

The proof of [Estimate](../two-fractions/Estimate.md) gives
\[
 L\to\infty,\quad 1/s\gtrsim a^{1/12},\quad
       c_1s^{-3}\le V_X\le C a/s^2,\quad
 C_X:=[t^H]\,(1-t)X(t)\sim
                \frac{e^{sH}X(r)s}{\sqrt{2\pi V_X}}.               \tag{1}
\]
The proof for $X$ uses only the numerator bounds, the $O(a^{5/6})$ hook repetition bound and a ground column with $R/a\to A\in(0,1)$, all verified in [Boundary](Boundary.md).

For any assigned product $Y$ with its binary prefactor space set aside, the same denominator and numerator estimates give
\[
 c_1 s^{-3}\le V_Y\le C a/s^2,\qquad
    \frac1{2\pi}\int_{-\pi}^\pi
        |(1-r e^{i\theta})Y(r e^{i\theta})|\,d\theta
                      \le C\,Y(r)s/\sqrt{V_Y}.                     \tag{2}
\]
Indeed the ground column supplies the lower variance bound, the total size gives the upper bound, and the numerator variance is $O(a^3e^{-\zeta_1 L})=o(s^{-3})$. Apply the angular estimates in Section 2 of Estimate to this product with its own variance. They need no condition that $H$ be its mean. In particular for $s\le|\theta|\le\pi$ the modulus of the product divided by its real value is $\le e^{-c_2/s}$. We use
\[
                        \sqrt{V_X/V_Y}\le C\sqrt L
\]
throughout. This replaces the bounded-width variance comparison in the preceding proof.

For an index loss $h$ from the target, (1)–(2) therefore bound the absolute multiplicity relative to $C_X$ by
\[
              C\sqrt L\,e^{-sh}\,\frac{Y(r)}{X(r)}                 \tag{3}
\]
times the prefactor dimension. For a binary prefactor with more than one highest weight, use its largest possible weight to bound the index and sum over its weights in the integral. Equivalently decompose into irreducibles first. This uses (4) of Boundary for the loss including the prefactor.

## 2. Summing the assignments

For a diagram $\tau$ of size $N$ put $D_r(\tau)=\prod_{\square\in\tau}(1-r^{h_\square})^{-1}$. If $\tau^-$ is obtained by deleting one corner, then
\[
     \frac{D_r(\tau^-)}{D_r(\tau)}
       \le (1-r)N\,\frac{f^{\tau^-}}{f^\tau}.
\]
The lost hook is one. Along its row and column use $(1-r^h)/(1-r^{h-1})\le h/(h-1)$, which follows by averaging the decreasing geometric terms. The ordinary hook formula gives the displayed bound. Hence for every $l\le N$,
\[
    \sum_{|\xi|=N-l,\ \xi\subseteq\tau}
         f^{\tau/\xi}\frac{D_r(\xi)}{D_r(\tau)}
         \le (1-r)^l N^{\underline l}\le (Ns)^l .                 \tag{4}
\]
Use all removal paths and $\sum f^{\tau/\xi}f^\xi=f^\tau$. Transposition preserves all counts and hook sizes.

On either side compare the assigned products with their unmarked product at the same site degree. The two singleton deletions, summed with the skew counts in (3) of Boundary, cost at most $(C L)^l$ by (4). Removing a box also removes one numerator, at cost at most two. Adding $l$ boxes to the ground column costs at most $2^l$ since each new hook has size of order $a$ and the old numerator multiset is unchanged. The dimension factor $2^{i_P+i_Y}$ and the number of triples giving $l$ are absorbed in $C^l$. Thus the combined real ratio, including dimensions and summing over all assignments of a given $l$, is at most $(C L)^l$. This estimate is independent of the widths of all diagrams.

For a matched unmarked source product $Y$, first compare numerators on all common boxes. Source lengths exceed target lengths by $q$. At $r$ their total log cost is at most
\[
                          C q L e^{-\zeta_1 L},                    \tag{5}
\]
using $1-r^q\le qs$ and $O(a)$ boxes. The $g=q(c-1)$ extra source ground boxes cost at most $2^g$. Removing the $qc$ deficit boxes costs at most $(C L)^{qc}$ including lost numerators, by (4) or its bound on an individual chain. When $c\ge3$ use $qc\le2g$, $q\le g$ and (5) of Boundary. Equations (3)–(5) show that the unmarked source together with all of its marked terms contributes in absolute value at most
\[
 C_X C\sqrt L\,(C L)^{2g} 2^g
          \exp(-c_0g L+C q L e^{-\zeta_1 L})
                      \sum_{l\ge0}(C L e^{-c_0L})^l=o(C_X).
\]
On the target alone the marked terms cost $O(e^{-\delta L}) C_X$ for a fixed $\delta>0$ by starting the sum at $l=1$. This proves the comparison for $c\ge3$, and for any unmatched target copy.

## 3. Equal tops when $c=1$

Let $Y$ now be the matched unmarked source product. As in Boundary, its deficit singleton is a binary row of length $j$ and the target row has length $j+q$, with $j+q=o(a)$. Set
\[
 B(t)=\prod_{h=j+1}^{j+q}(1-t^h)^{-1},\qquad
                  X(t)=Y(t)B(t)C(t).
\]
Here $C$ is the product of the target numerators divided by the source numerators. It consists of $O(a)$ ratios $(1-t^N)/(1-t^{N+q})$ and $q$ extra target factors $1-t^N$. The ground counts agree. For a fixed $\zeta>0$,
\[
 |\log C(r)|\le C_3 q(1+L)e^{-\zeta L},\qquad
                    \log B(r)\ge q e^{-s(j+q)}=q e^{-o(L)} .       \tag{6}
\]
In particular the first bound is $o(\log B(r))$. Thus $Y(r)/X(r)\le1$ eventually. Using (3)–(4) for the marked terms on both sides, their total cost is $O(e^{-\delta L}) C_X$.

For the unmarked terms we first note that $V_X\asymp V_Y$. Their reciprocal-hook variances differ by at most
\[
            \sum_{h\ge1}h^2e^{-sh}/(1-e^{-sh})^2=O(s^{-3})
\]
from the one row. Each ground gives the lower bound of this order and the numerator cost is negligible. Thus if $\log B(r)\to\infty$, (2) and (6) give $[t^H]\,(1-t)Y=o(C_X)$.

It remains to work along subsequences with $\log B(r)$ bounded, possibly tending to zero. In this case $q\le e^{o(L)}$ by (6). We will prove
\[
 \begin{aligned}
  |[t^H]\,(1-t)(X-YB)| &\le C_X e^{-\delta' L},                    \tag{7}\\
  [t^H]\,(1-t)Y(B-1)&\ge C_X e^{-o(L)}                              \tag{8}
 \end{aligned}
\]
for some constant $\delta'>0$. The second lower bound means at least $C_X e^{-\varepsilon_a L}$ for some $\varepsilon_a\to0$ on this subsequence. Together these bounds suffice even when $j s\to\infty$.

### Numerator error

For $t=r e^{i\theta}$, $|\theta|\le s$, use $|1-t^q|\le2qs$. The same log series estimate as in (6) gives $|C(t)-1|\le e^{-\delta_1 L}$ for some $\delta_1>0$ since $q\le e^{o(L)}$. Also $|B(t)|\le B(r)$ and $Y(r)B(r)\sim X(r)$. By (2) and the variance comparison this proves the desired bound on this arc. When $L\ge(\log a)^2$ the log bound $O((a+q)e^{-\zeta L})$ works on the entire circle. When $L<(\log a)^2$ use the angular decay $e^{-c_2/s}$ off this arc for $X$ and $Y$ separately, bounding $B$ by $B(r)$. This is negligible after any polynomial factor in $a$ and $e^{\delta_1 L}$ since $1/s=a/L$. These estimates prove (7).

### A positive coefficient below the requested index

The product $Y$ is a genuine binary character after the highest monomial is restored. Its Weyl difference has nonnegative coefficients through index $H$, since the corresponding binary weights are at least $2K\ge0$. The first positive degree in $B-1$ is $J=j+1$. Thus the left side of (8) is at least $[t^{H-J}]\,(1-t)Y$. Here $J=o(a)$, so $H-J\ge\delta_0 a/2$ eventually.

Write $\mu_Y(s)=-\partial_s\log Y(e^{-s})$. We have
\[
                |\mu_Y(s)-(H-J)|=o(a).                            \tag{9}
\]
Indeed $\log B(r)$ bounded forces each $1-r^h$ in that product to be bounded below, and $\sum r^h$ bounded. Its mean contribution is $O(j+q)=o(a)$. The derivative of $\log C(e^{-s})$ is bounded by $C_4 a q(1+L)e^{-\zeta_2 L}=o(a)$. For the common ratios apply the mean value theorem in the length to $N/(e^{sN}-1)$, whose length derivative is $O((1+L)e^{-\zeta_2 L})$ in the given range. The remaining $q$ numerator terms satisfy the same total bound. This proves (9).

Let $s'$ solve $\mu_Y(s')=H-J$. The argument of (1) applies to $Y$ at this new index. Moreover $s'/s\to1$. For $v\in[s/2,2s]$ the hook terms individually satisfy $v V_{\rm hook}(v)\ge\mu_{\rm hook}(v)$, and the numerator errors are negligible relative to the ground variance as in (2). Therefore $v V_Y(v)\ge(1-o(1))\mu_Y(v)$ uniformly on this interval. Integrating $-\partial_v\log\mu_Y(v)=V_Y(v)/\mu_Y(v)$ on fixed relative neighborhoods of $s$ and using (9) with $H-J\gtrsim a$ proves the claim.

By convexity the decrease from $s$ to the minimum at $s'$ of $\log Y(e^{-v})+(H-J)v$ is at most $|s-s'|\,o(a)=o(L)$ by (9). Also $sJ=o(L)$. The variance ratio $V_Y(s')/V_X(s)$ is at most $e^{o(L)}$. Indeed $V_X(s)\asymp V_Y(s)$, and the individual hook variances at the two parameters differ by factors at most $\exp(O(|s-s'|a+|\log(s'/s)|))$ by logarithmic differentiation. Numerator variances are negligible at both points. Finally $Y(r)/X(r)$ is bounded below by a positive constant by (6) and the bounded log hypothesis. Apply (1) to $Y$ at $H-J$ and divide by (1) for $X$. This proves (8) and completes the comparison.

