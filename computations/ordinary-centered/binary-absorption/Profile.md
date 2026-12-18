# A variable distance from the two-box threshold

This refinement of [Theorem](Theorem.md) uses the [vertical-strip estimate](Vertical.md) and a prefix of the transverse diagram. The allowed distance from $2a$ can now be sublinear. The statement is asymptotic and awaits independent review.

Let $\lambda=(ab-m-p,m,\nu)$, $s=\ell(\nu)$, $w=\nu_1$ and $W_J=\sum_{i=1}^J\nu_i$, padding with zeros. Assume $a\to\infty$, $b>a$, $m>a$ and $w\ge2$. Suppose there are numbers $0<G\le a$ and integers $J\ge1$ such that
\[
 \begin{gathered}
  p\le2a-G,\qquad G\ge2000\sqrt m\log a,\qquad
                  am=o(G^3),\\
  W_J\le G/2000,\qquad
                     a+s^2=o(GJ).                                 \tag{1}
 \end{gathered}
\]
Then $T\ge S$ eventually, with $|T-S-L|\le o(1)L_{a+1}$ in the notation of [Theorem](Theorem.md).

At fixed $G=\delta a$, the condition $am=o(G^3)$ follows from the logarithmic bound. Taking $J=\lfloor G/(2000w)\rfloor$ recovers [Vertical](Vertical.md) under its assumptions, since $w=o(a)$ there. Allowing a separate choice of $J$ avoids charging the full width on every row. In applications one may take the largest $J$ with $W_J\le G/2000$ when $p>G/2000$.

## Proof

The changes to the proof in [Theorem](Theorem.md) are as follows. Use the cutoff $N\le G/100$. We have $w\le G/2000$. If $J\le s$, the last condition in (1) gives $s=o(G)$ since $s^2\ge sJ$. If $J>s$ then $s\le p\le G/2000$. In either case $s\le G/1000$ eventually. In Section 1 use
\[
                   J_0=(p+G/100)/2\le a-99G/200.
\]
Thus the lower bound on the degree for $i\ge1$ is at least $iG/3+ha-p$, sufficient for all interchanges. Sections 2 and 3 hold unchanged.

In Section 4 the total charge for $i\ge1$ is at most
\[
       (r-1)J_0+2G/100+kw\ \le\ (r-1)(a-G/3).
\]
The $i=0$ costs $p/2+w$ and $s+1$ are individually at most $a-G/3$. Thus one can take $D_r=(r-1)(a-G/3)$, and use the saving $(r-1)G/4$ in the partition bound. We have $r\le 3(m+p)/G\le a^2$ eventually for $i\ge1$, since $G\to\infty$ and $m\le a^2$. The loss bound there sums to $o(1)$ by $G/\sqrt m\ge2000\log a$.

It remains to give a compression bound in Section 5. In both high marker terms, after moving the linear levels to start at one, the multiplicities $c_t$ satisfy
\[
   \sum c_t\ge G/200,\qquad
      \sum t c_t\le m+s+p=o(G^3/a),\qquad
                 \sum_{t\le J} c_t\le W_J\le G/2000 .              \tag{2}
\]
The first bound allows the two exterior factors. For the last bound the product of the first $J$ linear contributions $h_{c_t}$ has at most $J$ rows by Pieri, and every constituent used must fit inside $\nu$ by Littlewood–Richardson. When $J>s$ and $p\le G/2000$ there are no high marker terms.

Use the dyadic bands $T\le t<2T$, thresholds $R_T=\lceil\sqrt{a/T}\rceil$ and counts $N_T$ of [Compression](Compression.md). Retain
\[
       J/2\le T\le 10^{-14}G^2/a,\quad
       N_T\ge8a/R_T,\quad
                       T N_T\ge10^{-5} GJ .
\]
At least one band remains. The lower cutoff loses at most $G/2000$ by (2), the upper cutoff loses $o(G)$ by the level weight in (2), and the threshold and first bound on $N_T$ lose at most $36\cdot10^{-7}G$ together by geometric summation. The final test loses at most $4\cdot10^{-5}G$ by summing $1/T$ from $J/2$ upward. These losses total less than $G/200$. Thus the injection in Compression applies with saving at least
\[
                   D=10^{-6} GJ.
\]
By (1) we have $a+s^2=o(D)$ and $D/(\sqrt m\log a)\to\infty$. Finish by Section 3 of [Vertical](Vertical.md), where all the required estimates now hold. This proves (1).

## A strict family with positive source and gap one

For positive integers $t$ sufficiently large take
\[
 \begin{aligned}
  a&=4t^4,\qquad b=a+1,\qquad w=4t^2,\qquad
                  s=2t^2-2\lceil t^{7/4}\rceil,\\
  \nu&=(w^s),\qquad
  m=4t^7+4t^2,\qquad p=sw,\qquad
  \lambda=(ab-m-p,m,\nu).
 \end{aligned}
\]
The top row is legal since $m+p=o(a^2)$. We have
\[
  G=2a-p=8t^2\lceil t^{7/4}\rceil
       \sim8t^{15/4},\qquad m\asymp a^{7/4}.
\]
Use $J=t$. Then $G/\sqrt m\asymp t^{1/4}$, $am/G^3=O(t^{-1/4})$, $W_J=4t^3=o(G)$ and $a+s^2=O(t^4)=o(GJ)$. All of (1) holds. The tail area approaches $2a$ from below and the second row is well above $a^2/w$. For the [earlier profile test](../binary-asymptotics/Tail-profile.md), the index $I$ there grows faster than $s$, so $W_{4I}=p$.

We claim that for this family
\[
                    [s_\lambda]h_b[h_a]>[s_\lambda]h_a[h_b]>0 .
\]
First, remove a horizontal two-strip $\nu/\eta$. Then $\sum_i i\eta_i=O(t^6)$, so $m-a-\sum_i i\eta_i\ge2$ eventually. The linear-generator construction in [Comparison, Section 5](Comparison.md) gives $L_{a+1}>0$. The relative estimate just proved gives $T>S$.

For $S>0$ use the determinant construction of [Examples](../binary-asymptotics/Examples.md). Realize the source as polynomials of degree $b$ in each of $a$ vector columns, invariant under column permutations. Take a determinant in the first $s+2$ rows of $s+2$ chosen columns, to power $w$. Pair all $a$ columns, multiplying by a two-row determinant on each pair to power $2t^3$. Each column now has degree at most $w+2t^3\le b$ eventually. Complete to degree $b$ using its first coordinate. The row action gives a highest vector with second weight $w+(a/2)2t^3=m$, next $s$ weights $w$, and first weight determined by total degree. Sum over all column permutations. All determinant powers are even. On real moment-curve columns with distinct parameters every summand is positive, so this vector is nonzero.

