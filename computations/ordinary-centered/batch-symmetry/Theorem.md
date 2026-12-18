# An ordinary comparison above the linear tail threshold

Local research draft for independent review, 16 December 2026. All multiplicities are in characteristic zero. Let $b\ge a$ and write
\[
 \lambda=(ab-m-p,m,\nu)\vdash ab,\quad p=|\nu|,
       \quad s=\ell(\nu),\quad w=\nu_1,
 \qquad S=[s_\lambda]h_a[h_b],\quad T=[s_\lambda]h_b[h_a].
\]
Missing parts are zero.

**Theorem for review.** Fix $0<\epsilon<1/8$. Suppose $a\to\infty$ and
\[
 \boxed{\quad
     a^{1+2\epsilon}\le m\le a^{2-2\epsilon},\quad
       s\le\sqrt m,\qquad w\le a^{1-\epsilon},\qquad
                 p\log\log a=o(a\log a).
          \quad}                                                   \tag{1}
\]
Then $T\ge S$ eventually. For $b>a$ and $w\ge2$ the comparison is strict. There is no upper bound on $b$. In particular the tail may have size $Ca$ for every fixed $C$ or even $a\sqrt{\log a}$. The restriction on the height is on the number of rows of the tail and the width restriction is on the third part of the full diagram.

This proof uses the character bound of [Féray and Śniady](https://annals.math.princeton.edu/2011/173-2/p06) in two directions. Large numbers of occupied sites of the same size and level impose many symmetries, so their joint contribution is small. In the positive main term we arrange the sites in batches, imposing their internal and external symmetries without losing too much dimension. The proof compares ordinary characters. It does not construct a global injective map.

## 1. Leading series and lower bound

Use [Comparison, Section 1](../binary-absorption/Comparison.md) with $q$ in place of $u$, $Y$ the alphabet below the first two letters and $\mathcal S$ the symmetric algebra series. Explicitly,
\[
 \begin{aligned}
 Q&=\prod_{d\ge2}(1-q^d)^{-1},\\
 \mathcal A&=\prod_{d\ge1}\mathcal S[q^d h_1(Y)]
                  \prod_{j\ge2,d\ge0}\mathcal S[q^d h_j(Y)],\qquad
 \mathcal E=\prod_{j\ge2}\mathcal S[q^{-1}h_j(Y)],\\
 L_i&=[q^{m-i}s_\nu]Q\mathcal A(\mathcal E-1),\qquad
 L=\sum_{a<i\le b} L_i .
 \end{aligned}                                                      \tag{2}
\]
All $L_i$ are nonnegative. We prove
\[
                   |T-S-L|\ \le\ o(1)L_{a+1}                       \tag{3}
\]
for $b>a$, $w\ge2$. The diagonal is equality, as are $w\le1$ by [column cancellation](../binary-asymptotics/Growing-tails.md), Section 3.

First $L_{a+1}>0$. Choose a horizontal two-strip $\nu/\eta$ and use $q^{-1}h_2$ in $\mathcal E-1$. For each row $i$ of $\eta$ use **one** generator $h_{\eta_i}$ at level $i$ in $\mathcal A$, omitting zero rows. By Pieri their product contains $s_\eta$. The cost in grade is at most $s(s+1)/2\le m/2+o(m)$. The remaining index of $Q$ is at least two eventually since $a=o(m)$.

If $p\ge a/200$, a much larger lower bound holds, with $f^\nu$ the Specht dimension,
\[
                  L_{a+1}\ \ge\ f^\nu\exp(-o(a\log a)).             \tag{4}
\]
Apply [Batches, (7)](Batches.md) with its $k=\lceil\log a\rceil$, $B$ batches, counts $d_i$ and remaining shape $\rho\subseteq\nu$. Use the first batch in the level $-1$ type $h_k$ in $\mathcal E-1$, and each subsequent batch in a separate level $0,\ldots,B-2$ of type $h_k$ in $\mathcal A$. The corresponding characters are exactly $h_{d_i}[h_k]$. For each row $j$ of $\rho$ use one generator $h_{\rho_j}$ at level $B+j$, obtaining $s_\rho$ by Pieri. No types and levels collide. The grade is at most
\[
          Bp+Bs+s(s+1)/2\ \le\ m/2+o(m),
\]
since $B=O((\log a)^{13})$ and $p\le a\log a$ eventually. As before $Q$ supplies the rest. The bound on the multiplicity in Batches and (1) prove (4).

## 2. Counting every nonscalar generator

We adapt the [marked expansion](../binary-absorption/Theorem.md), Sections 1–2. The change is that **every** generator of positive $Y$-degree contributes one marker, including those of degree two and higher. Write $E(Y)=\prod(1-Y_i)$, $Z_x=E(xY)E(xY/q)$ and
\[
 \begin{aligned}
   H_x(Y)&=1+x\sum_{j\ge1} h_j(Y),\qquad (q)_n=\prod_{d=1}^n(1-q^d),\\
   U_{j,c}(x)&=[z^j]\left(\prod_{d>c}(1-zq^d)\right)
              \mathcal S\left[zx\sum_{u=1}^c\sum_{d=0}^{c-u}q^d h_u(Y)\right],\\
   P_{i,x}&=Z_x\,\mathcal S[q^{-i}(H_x-1)/(1-q)],\qquad
                C_{h,x}=e_h[H_x(Y/q)/(1-q)] .
 \end{aligned}
\]
The variable $x$ is a grading letter. In particular the exterior factors in $Z_x$ still contribute their exterior degrees. For orientations $(l,c)=(b,a),(a,b)$ the multiplicity is the $q^m s_\nu$ coefficient at $x=1$ of
\[
   Q Z_x\sum_{j\ge0}U_{j,c}(x)F_{l-j},
   \qquad F_y=\begin{cases}(q)_\infty/(q)_y&y\ge0,\\0&y<0.\end{cases}       \tag{5}
\]
Indeed $1/(q)_y$ counts $y$ pure sites of nonnegative levels. The scalar product in $U$ deletes levels above $c$, and $Q(q)_\infty=1-q$ is the remaining binary Weyl factor.

Write $F_y=1+(F_y-1)$. Keep the 1 in all marker degrees and the second part initially only at $N=\deg_x\le a/100$. Expanding the latter by
\[
             F_y-1=\sum_{i\ge1}
                \frac{(-1)^i q^{iy+\binom{i+1}2}}{(q)_i}
\]
gives the terms
\[
       Q \frac{(-1)^{i+h}}{(q)_i}
           q^{il+hc+\alpha_{i,h}} P_{i,x} C_{h,x},\qquad
                \alpha_{i,h}=\binom{i+1}2-ih+h.                    \tag{6}
\]
Use $i=0$ at $x=1$ without marker restriction, and $i\ge1$ with $N\le a/100$. The product for the excluded generators starts at level $c+1-u$ on type $u$. Types $u>c$ are invisible on projecting to $s_\nu$ by Pieri because $w<a$. This proves (6) as in the marked expansion. For local finiteness at $i\ge1$ the total number of nonscalar generators including those in the exterior power is at most $a/100$, before and after canceling the two linear levels in $P_{i,x}$. If $k$ of the $h$ exterior generators are nonscalar, the other $h-k$ cost at least $\binom{h-k}2$ within $C_{h,x}$. Thus the lower bound for the total grade is
\[
                       i(99a/100)+ha-p .
\]
In detail, the shift by $-i$ on the nonscalar sites accounts for at most $ia/100$, the shifts from $Y/q$ cost at most $p$ and
$\binom{i+1}2-i(h-k)+\binom{h-k}2+h\ge0$. The same lower bound holds in the expansion before removing the nonscalar cap, using just the scalar excluded sites. For $i=0$ the lower bound is $ha-p$. This permits the indicated interchanges. Throughout, only orders $i+h=O((m+p)/a)=o(a)$ contribute.

Subtract the two orientations. Order zero cancels. Restore the omitted high marker degrees in $(i,h)=(1,0)$. At $x=1$ this term uses $P_{1,1}=\mathcal A\mathcal E$, and $(0,1)$ uses $P_{0,1} C_{1,1}=\mathcal A/(1-q)$. The combined order one gives exactly (2). To verify (3) we must estimate the orders $i+h\ge2$, the high marker part of (5) with $F$ replaced by $F-1$, and the high marker part just restored.


## 3. Orders at least two with few sites

For $i\ge1$ use the part already restricted to $N\le a/100$. For $i=0$ and $h\ge2$ use the mean bound of [the marked expansion, Section 4](../binary-absorption/Theorem.md),
\[
       P_{0,1} C_{h,1}
              \preceq\mathcal A(1-q)^{-h}
                       \left(\sum_{j\ge0}q^{-j}h_j(Y)\right)^{h-1}.    \tag{7}
\]
Here $\preceq$ is Schur order in each grade. Indeed the polynomial algebra on the mean of the $h$ vector sites cancels the second crossing factor. The remaining alternating space lies in all polynomials on $h-1$ vector sites with $h$ scalar variables. Split the positive right side of (7) according to the number of generators in $\mathcal A$, counted with multiplicity. In this section take at most $a/100$ such generators. The larger counts go to Section 4.

Let $r=i+h\ge2$. For each choice we place the input, including the shift $\alpha_{i,h}$, into $\mathcal A\mathcal E$ with grade increase at most $(r-1)a/2$, excluding the shift $il+hc$.

* For $i\ge1$ use the placement of [the marked expansion, Section 4](../binary-absorption/Theorem.md). To recall the count, separate $k$ nonscalar exterior generators and enlarge them to an ordered tensor power. The scalar exterior factor is $q^{\binom{h-k}2}/(q)_{h-k}$. The combined extra cost from $\alpha_{i,h}$ and this numerator is at most $(i-1)k$. Place the ordered inputs of sizes $j\le w$ at levels $d$ for linear inputs and $d-2$ otherwise, where $d=1,\ldots,k$ is their slot. Shift original higher types and positive linear levels up by $i+k-1$, and send the negative linear levels $-i,\ldots,-2$ in order to $k+1,\ldots,k+i-1$. These disjoint placements are reversible given the ordered sizes. Every occurrence costs at most $r-1$ plus two more for negative linear levels or $j$ more for an ordered input. At most $a/100$ nonscalar generators occur. The total is at most $(r+1)a/100+kw\le (r-1)a/2$, since $k\le r-1$ and $w=o(a)$.
* For $i=0$ use the $h-1$ extra inputs from (7) one at a time. For positive size $j$, shift every generator of that type up by one in $\mathcal A$ and place the input into its first slot. The occupied count is at most $a/100+h$. Even after including its negative shift $-j$ this costs at most $a/100+h+1+w\le a/2$. Zero size is free. This proves the claim without using the saving from $\alpha_{0,h}=h$.

To pass to $\mathcal A(\mathcal E-1)$, keep nonempty $\mathcal E$ unchanged. If it is empty, polarize out any occupied higher type in $\mathcal A$ and place it at level $-1$. If there are only linear types, polarize out two linear inputs and project to $h_2$, using all pairs of levels. The common kernel is exterior and $w\ge2$, as proved in [Minors, Section 3](../binary-absorption/Minors.md). The grade never increases. At grades up to $2a^2$ the number of copies required at each grade is $O(a^4)$, using $p\le a\log a$.

The scalar series outside $Q$ are bounded by $(1-q)^{-r}$. Fix their $r$ exponents, and the weight $n$ from $Q$. Each possible output grade $v$ in $\mathcal A(\mathcal E-1)$ satisfies
\[
        n+(r-1)a/3\ \le\ X=m-a-1-v\ \le\ m+p\ \le 2m .
\]
For the first inequality use $il+hc\ge ra$ and the established bound on the grade increase. The second uses $v\ge-p$. Thus [the scalar partition estimate](../binary-absorption/Comparison.md), Section 4, gives
\[
          [q^n]Q\ \le\ C a^4 e^{-c(r-1)a/\sqrt m}\,[q^X]Q
\]
for an absolute $c>0$, using $m\le a^2$. Sum against $[q^v s_\nu]\mathcal A(\mathcal E-1)$ to compare with $L_{a+1}$. As in the marked expansion there are at most $a^{C(r+1)}$ choices and copies, including the scalar comparison factor. Indeed each scalar exponent, order index, size and intermediate grade has at most $O(a^2)$ possibilities and there are $O(r+1)$ such indices, with polynomially many copies in the polarizations. The lower grade bounds of Section 2 allow scalar exponents through $m+p$ by using the actual scalar level variables. The intermediate grade before the final polarization also satisfies the upper bound from the placement. Since $a/\sqrt m\ge a^\epsilon$, the resulting sum over $r\ge2$ is $o(1)L_{a+1}$.

## 4. Many sites

We are left with the following three positive majorants, suppressing signs.

1. In the $N>a/100$ part of (5) with $F-1$, take the absolute scalar bound $|[q^n]Q(F_y-1)|\le3\mathsf p(n)$, where $\mathsf p$ is the ordinary partition function. This follows from $QF_y=(1-q)/(q)_y$ for $y\ge0$, with zero otherwise. In $U_{j,c}$ take the absolute scalar exclusion product. The two exterior factors have total marker degree at most $2s=o(a)$, so the remaining symmetric algebra has at least $a/200$ generators of positive $Y$-degree.
2. In the restored part $Q q^{l+1} P_{1,x}/(1-q)$ with $N>a/100$, the linear levels $0,-1$ cancel. All remaining marks count generators in $\mathcal A\mathcal E$.
3. In (7) take more than $a/100$ generators in $\mathcal A$. Keep the scalar shift $q^{h(c+1)}$ from (6).

In all three cases $p\ge a/200$ whenever anything contributes. In their symmetric algebra products there are at least $a/200$ occurrences of types $(j,t)$, denoting $Y$-degree $j\ge1$ and level $t\ge-1$. The sum of the sizes is at most $p$. The sum of nonnegative levels with multiplicity is at most $m+p$ because all negative shifts together cost at most $p$. The scalar degrees are likewise bounded by $m+p$.

Discard the occurrences of sizes above $(\log a)^2$, of which there are at most $p/(\log a)^2=o(a)$. Discard those at levels above $a^{1-3\epsilon/2}$, of which there are at most $(m+p)/a^{1-3\epsilon/2}=o(a)$. This leaves at least $a/300$ occurrences in at most
\[
                  (a^{1-3\epsilon/2}+2)(\log a)^2
                                   \le a^{1-\epsilon}
\]
types eventually. Each occupied type with multiplicity $u$ has character $h_u[h_j]$. The additional factors of the three majorants are polynomial representations contained in tensor powers. Thus by [Batches, (3)](Batches.md), the multiplicity for every fixed list of occupations and auxiliary inputs is bounded by $f^\nu\exp(-\gamma a\log a)$ with fixed $\gamma>0$.

We check that summing these bounds costs only $\exp(o(a\log a))$.

* All occupation lists can be counted ignoring the representation at each type. Set $z=1/2$, $y=e^{-1/a}$. Moving level $-1$ to zero for this bound gives at most two types of each size there. The number of lists is at most
\[
    2^p e^{(m+p)/a}
          \prod_{j\ge1,t\ge0}(1-z^j y^t)^{-2}
                           \le \exp\{O(p+a+m/a)\}.
\]
For the logarithm use $-\log(1-u)\le 2u$ for $0\le u\le1/2$. The result is $\exp(o(a\log a))$ by (1).
* The ordinary scalar partition weights through $m+p$ cost $\exp(O(\sqrt{m+p}+\log a))$ by [Hardy–Ramanujan](https://dlmf.nist.gov/27.14.E8). The scalar exclusion in case 1 has distinct parts, bounded by the same count. The index $j$ of (5) is bounded by $p+(m+p)/a$, regardless of $b$.
* In case 3, $h\le(m+p)/a=o(a)$. Each of the $h-1$ ordered extra sizes and the $h$ scalar exponents from $(1-q)^{-h}$ has $O(a^2)$ choices. All remaining scalar or exterior indices have polynomially many choices.

Consequently the total in Section 4 is at most $f^\nu\exp(-\gamma a\log a/2)$ eventually. By (4) this is $o(1)L_{a+1}$. Section 3 now proves (3) and the theorem.

