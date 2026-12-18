# The ordinary Foulkes comparison for a growing diagram below the first two rows

Consolidated research draft, 16 December 2026. Independent review pending. No claim of priority or formal verification is intended.

## 1. Statement

Write $\lambda=(ab-m-p,m,\nu)\vdash ab$ with $p=|\nu|$, $s=\ell(\nu)$ and $w=\nu_1$. Missing parts are zero. In characteristic zero let
\[
                S=[s_\lambda]h_a[h_b],\qquad
                T=[s_\lambda]h_b[h_a].
\]

**Theorem for review.** Fix $0<\epsilon<1/8$. There exist $c_\epsilon>0$ and $a_\epsilon$ such that
\[
 \boxed{\quad b\ge a\ge a_\epsilon,\quad
       a\le m\le a^{2-2\epsilon},\quad
       s,w\le a^{1-\epsilon},\quad
       p\le c_\epsilon a\log a
                    \ \Longrightarrow\ S\le T.\quad}                \tag{1}
\]
If also $b>a$ and $p\ge a/200$, the inequality is strict.

The proof separates two contributions according to how many symmetric powers of the transverse variables occur. For a small number we place the factors directly into a positive series and compare ordinary partition counts. For a large number, many symmetric powers coincide. Their block permutation groups give an upper bound on the corresponding Specht multiplicity. For a matching lower bound we construct a product in the leading series using many distinct block sizes and levels. The comparison keeps the contribution of the internal permutations of each block on both sides.

All estimates below are for $a\to\infty$, uniformly under (1). Constants may depend on $\epsilon$. We initially use $p\le a\log a$ and choose $c_\epsilon\le1$ at the end. Set $D=\log a$.

## 2. Binary extraction and the leading term

Take binary letters $1,q$ and transverse letters $Y$ in dimension $s$. Write $\mathcal S[U]=\sum_{n\ge0}h_n[U]$ for the symmetric algebra, $h_j=h_j(Y)$ when the alphabet is omitted, and
\[
  (q)_d=\prod_{i=1}^d(1-q^i),\quad Q=\prod_{i\ge2}(1-q^i)^{-1},
      \quad E(Y)=\prod_i(1-Y_i),\quad Z_x=E(xY)E(xY/q).
\]
By the Weyl denominator formula the multiplicity for orientation $(l,c)$, either $(b,a)$ or $(a,b)$, is
\[
       [q^m s_\nu(Y)]\,(1-q)Z_1\, h_l[h_c]\,(1,q,Y).
\]
The total degree fixes the first exponent. We assume $b>a$. If $\nu$ is empty or a column, the difference vanishes. Indeed apply the Schur involution in $Y$ and specialize to a letter $t$. Before the common crossing factors the generating function in the outer degree is
\[
           \frac{\prod_{j=0}^{c-1}(1+ztq^j)}
                {\prod_{j=0}^{c}(1-zq^j)} .
\]
Only transverse degrees zero and one in the inner power survive, the linear term becoming exterior by the involution. The coefficient of $z^lt^k$ is
$q^{\binom k2}(q)_{l+c-k}/((q)_{l-k}(q)_{c-k}(q)_k)$ by the finite Gaussian identities, zero if $k>\min(l,c)$. This is symmetric in $l,c$. Hence take $w\ge2$.

We use the positive series below throughout the proof.
\[
 \begin{aligned}
  \mathcal A&=\prod_{t\ge1}\mathcal S[q^t h_1]
                   \prod_{j\ge2,\,t\ge0}\mathcal S[q^t h_j],
       &\mathcal E&=\prod_{j\ge2}\mathcal S[q^{-1}h_j],\\
  L_i&=[q^{m-i}s_\nu]Q\mathcal A(\mathcal E-1),
       &L&=\sum_{a<i\le b}L_i .
 \end{aligned}                                                       \tag{2}
\]
A type $(j,t)$ denotes a generator $\operatorname{Sym}^j V$ at level $t$, where $V$ has alphabet $Y$. Occupancy $d$ contributes $q^{td}h_d[h_j]$. Negative exponents in (2) are bounded at fixed $Y$-degree. We will prove
\[
                       |T-S-L|\le o(1)L_{a+1}.                      \tag{3}
\]
In particular a missing leading coefficient is allowed.

## 3. An expansion with a cutoff on the number of sites

Introduce a grading letter $x$ counting each nonscalar generator once, regardless of its size. The two exterior factors in $Z_x$ count their exterior degrees. Put
\[
 \begin{aligned}
   H_x(Y)&=1+x\sum_{u\ge1}h_u(Y),\\
   U_{j,c}(x)&=[z^j]\left(\prod_{t>c}(1-zq^t)\right)
        \mathcal S\left[zx\sum_{u=1}^c h_u\sum_{t=0}^{c-u}q^t\right],\\
   F_y&=\begin{cases}(q)_\infty/(q)_y&y\ge0,\\0&y<0.\end{cases}
 \end{aligned}
\]
At $x=1$ the desired multiplicity is the $q^m s_\nu$ coefficient of
\[
                       QZ_x\sum_j U_{j,c}(x)F_{l-j}.                \tag{4}
\]
Indeed the pure levels $0,1,\ldots$ contribute $1/(q)_{l-j}$ at count $l-j$, and the scalar product in $U$ removes the levels above $c$. Also $Q(q)_\infty=1-q$.

Split $F_y=1+(F_y-1)$. Take the 1 at all marker degrees. In the second part take initially only degrees $N=\deg_x\le a/100$. There use
\[
            F_y-1=\sum_{i\ge1}(-1)^i q^{iy+\binom{i+1}2}/(q)_i ,
\]
obtained by choosing distinct integers above $y$ in the product for $F_y$. The product vanishes for $y<0$ because it contains $1-q^0$. Removing the caps by an exterior series gives the terms
\[
 \begin{aligned}
     &Q\frac{(-1)^{i+h}}{(q)_i}
          q^{il+hc+\alpha_{i,h}} P_{i,x}C_{h,x},
                \qquad \alpha_{i,h}=\binom{i+1}2-ih+h,\\
     &P_{i,x}=Z_x\mathcal S[q^{-i}(H_x-1)/(1-q)],
           \qquad C_{h,x}=e_h[H_x(Y/q)/(1-q)] .                    \tag{5}
 \end{aligned}
\]
Use $i=0$ at $x=1$ unrestricted, and $i\ge1$ summed only through $N\le a/100$. To see (5), the excluded alphabet on size $u$ starts at level $c+1-u$. Taking exterior order $h$ for all the excluded generators and substituting $z=q^{-i}$ gives precisely the shifts displayed. Sizes $u>c$ can be omitted and then restored because their symmetric and exterior powers are summands of tensor powers of $h_u$. Each such nonconstant term forces width at least $u>w$ by Pieri.

For $i\ge1$ the crossing factors cancel exactly the linear levels $0,-1$. Both before and after this cancellation at most $a/100$ nonscalar generators occur, including those in the exterior part. If $k$ of its $h$ generators are nonscalar, the others supply at least $\binom{h-k}2$ grade inside $C_{h,x}$. The total grade is at least
\[
                i(99a/100)+ha-p ,
\]
since substitution of $Y/q$ costs at most $p$ in total, and $\binom{i+1}2-i(h-k)+\binom{h-k}2+h\ge0$. This also holds before removing the nonscalar cap, taking $k=0$ for the scalar exclusions alone. For $i=0$ the bound is $ha-p$. Thus the specified interchanges are locally finite and only $i+h=O((m+p)/a)=o(a)$ occur.

The term $i=h=0$ cancels in the difference. Restore the higher marker degrees in $(i,h)=(1,0)$. Since
\[
       P_{1,1}=\mathcal A\mathcal E,\qquad
           P_{0,1} C_{1,1}=\mathcal A/(1-q),
\]
the two order-one terms after subtraction of orientations give
\[
          \frac{q^{a+1}-q^{b+1}}{1-q}\ Q\mathcal A(\mathcal E-1).
\]
This gives (2). It remains to bound orders $i+h\ge2$, the high marker part omitted from (4) with $F-1$, and the high marker part restored in order one.


## 4. Orders at least two with few sites

For $i\ge1$ use the part already restricted to $N\le a/100$. For $i=0$ and $h\ge2$ we have
\[
       P_{0,1} C_{h,1}
              \preceq\mathcal A(1-q)^{-h}
                       \left(\sum_{j\ge0}q^{-j}h_j(Y)\right)^{h-1}.    \tag{6}
\]
Here $\preceq$ is Schur order in each grade. Indeed $P_{0,1}=\mathcal A E(Y/q)$ and $C_{h,1}$ is the alternating part of polynomials on $h$ vector sites with $h$ scalar coordinates. The vector mean is fixed by all site permutations, so its polynomial algebra factors out and cancels $E(Y/q)$. The remaining alternating space lies in all polynomials on $h-1$ vector sites with $h$ scalar variables. Split the positive right side of (6) according to the number of generators in $\mathcal A$, counted with multiplicity. In this section take at most $a/100$ such generators. The larger counts go to Section 5.

Let $r=i+h\ge2$. For each choice we place the input, including the shift $\alpha_{i,h}$, into $\mathcal A\mathcal E$ with grade increase at most $(r-1)a/2$, excluding the shift $il+hc$.

* For $i\ge1$ separate $k$ nonscalar exterior generators and enlarge them to an ordered tensor power. The scalar exterior factor is $q^{\binom{h-k}2}/(q)_{h-k}$. The combined extra cost from $\alpha_{i,h}$ and this numerator is at most $(i-1)k$, since $\alpha_{i,h}+\binom{h-k}2=i+\binom{h-k-i+1}2-(i-1)k$. Place the ordered inputs of sizes $j\le w$ at levels $d$ for linear inputs and $d-2$ otherwise, where $d=1,\ldots,k$ is their slot. Shift original higher types and positive linear levels up by $i+k-1$, and send the negative linear levels $-i,\ldots,-2$ in order to $k+1,\ldots,k+i-1$. These disjoint placements are reversible given the ordered sizes. Every occurrence costs at most $r-1$ plus two more for negative linear levels or $j$ more for an ordered input. At most $a/100$ nonscalar generators occur. The total is at most $(r+1)a/100+kw\le (r-1)a/2$, since $k\le r-1$ and $w=o(a)$.
* For $i=0$ use the $h-1$ extra inputs from (6) one at a time. For positive size $j$, shift every generator of that type up by one in $\mathcal A$ and place the input into its first slot. The occupied count is at most $a/100+h$. Even after including its negative shift $-j$ this costs at most $a/100+h+1+w\le a/2$. Zero size is free. This proves the claim without using the saving from $\alpha_{0,h}=h$.

To pass to $\mathcal A(\mathcal E-1)$, keep nonempty $\mathcal E$ unchanged. If it is empty, polarize out any occupied higher type in $\mathcal A$ and place it at level $-1$. If there are only linear types, polarize out two linear inputs and project to $h_2$, using all pairs of levels. On repeated generator types the polarization is injective since multiplication back acts by the positive occupancy. For the linear-only summand the common kernel of the pair maps is exterior. Indeed symmetrize the paired tensor positions in $(V\otimes\mathbb C^d)^{\otimes p}$, with $d$ indexing the available levels. Projection to the symmetric square on the first two $V$ slots, evaluated at all ordered pairs of level indices, gives exactly those partial polarizations up to scalar. Their vanishing forces antisymmetry of those two $V$ slots. Simultaneous permutation of the paired slots forces antisymmetry of every pair. This kernel has no $\nu$-component since $w\ge2$. Place the exposed $h_2$ at level $-1$. The grade never increases. At grades up to $2a^2$ the number of copies required at each grade is $O(a^4)$, using $p\le a\log a$. Indeed record the first occupied higher type in a fixed order before polarizing, or record the pair of levels on the linear-only summand. On each selected higher type multiplication back is invertible on the sum of all positive occupancies.

The scalar series outside $Q$ are bounded by $(1-q)^{-r}$. For $i\ge1$ these are $1/(q)_i$, $1/(q)_{h-k}$ and $k$ level series $1/(1-q)$. A part size contributes at most one such level series by coefficientwise order. Fix their $r$ exponents, and the weight $n$ from $Q$. Each possible output grade $v$ in $\mathcal A(\mathcal E-1)$ satisfies
\[
        n+(r-1)a/3\ \le\ X=m-a-1-v\ \le\ m+p\ \le 2a^{2-2\epsilon} .
\]
For the first inequality use $il+hc\ge ra$ and the established bound on the grade increase. The second uses $v\ge-p$. Write $\mathsf p(n)$ for the number of ordinary partitions. For $X\ge2$ one has $[q^X]Q\ge\mathsf p(X)/(X+1)$ by removing all ones and using the maximum count without ones through $X$. That maximum occurs at $X$, by increasing the largest part starting at size two. Thus the [Hardy–Ramanujan estimate](https://dlmf.nist.gov/27.14.E8), $\mathsf p(n)\asymp e^{\pi\sqrt{2n/3}}/(n+1)$, gives
\[
          [q^n]Q\ \le\ C a^4 e^{-c(r-1)a/\sqrt{m+p}}\,[q^X]Q
\]
for an absolute $c>0$, using $\sqrt X-\sqrt n\ge(X-n)/(2\sqrt{m+p})$. Sum against $[q^v s_\nu]\mathcal A(\mathcal E-1)$ to compare with $L_{a+1}$. There are at most $a^{C(r+1)}$ choices and copies, including the scalar comparison factor. Indeed each scalar exponent, order index, size and intermediate grade has at most $O(a^2)$ possibilities and there are $O(r+1)$ such indices, with polynomially many copies in the polarizations. The lower grade bounds of Section 3 allow scalar exponents through $m+p$ by using the actual scalar level variables. The intermediate grade before the final polarization also satisfies the upper bound from the placement. Since $a/\sqrt{m+p}\ge a^\epsilon/\sqrt2$, the resulting sum over $r\ge2$ is $o(1)L_{a+1}$.

## 5. Products with many sites

We are left with the following three positive majorants, suppressing signs.

1. In the $N>a/100$ part of (4) with $F-1$, take the absolute scalar bound $|[q^n]Q(F_y-1)|\le3\mathsf p(n)$, with $n$ the scalar weight. This follows from $QF_y=(1-q)/(q)_y$ for $y\ge0$, with zero otherwise. In $U_{j,c}$ take the absolute scalar exclusion product. The two exterior factors have total marker degree at most $2s=o(a)$, so the remaining symmetric algebra has at least $a/200$ generators of positive $Y$-degree.
2. In the restored part $Q q^{l+1} P_{1,x}/(1-q)$ with $N>a/100$, the linear levels $0,-1$ cancel. All remaining marks count generators in $\mathcal A\mathcal E$.
3. In (6) take more than $a/100$ generators in $\mathcal A$. Keep the scalar shift $q^{h(c+1)}$ from (5).

Write $N_0\ge a/200$ for the number of generators in the indicated symmetric algebra part of any one contribution. Necessarily $p\ge a/200$. Each occurrence has a type $(j,t)$ with $Y$-degree $j\ge1$ and level $t\ge-1$. The sum of the sizes is at most $p$. The sum of nonnegative levels with multiplicity is at most $m+p$ because all negative shifts together cost at most $p$. The scalar degrees are likewise bounded by $m+p$.

Discard the occurrences of sizes above $(\log a)^2$, of which there are at most $p/(\log a)^2=o(a)$. Discard those at levels above $a^{1-3\epsilon/2}$, of which there are at most $(m+p)/a^{1-3\epsilon/2}=o(a)$. This leaves at least $a/300$ occurrences in at most
\[
                  (a^{1-3\epsilon/2}+2)(\log a)^2
                                   \le a^{1-\epsilon}
\]
types eventually. Each occupied type with multiplicity $u$ has character $h_u[h_j]$. The additional factors of the three majorants are polynomial representations contained in tensor powers.

For summing a uniform bound over all lists the logarithmic cost is $O(p)$. Indeed at $z=1/2$, $y=\exp(-1/a)$ the number of occupation lists is at most
\[
        2^p e^{(m+p)/a}\prod_{j\ge1,t\ge0}(1-z^j y^t)^{-2}
                   \le\exp(O(p+a+m/a)).
\]
For this estimate we moved level $-1$ to zero and allowed two types at every size and nonnegative level. The log of the product is $O(a)$ by $-\log(1-v)\le2v$ for $0\le v\le1/2$. The scalar partition weights and scalar excluded sets of distinct parts through $m+p$ have logarithmic cost $O(\sqrt{m+p}+\log a)=o(a)$. In case 3 the ordered sizes and scalar exponents have logarithmic cost $O((1+(m+p)/a)\log a)=o(a)$. All other indices have polynomially many possibilities, since even $j$ in (4) is at most $p+(m+p)/a$ on the relevant terms.

## 6. An upper bound from permutations of the sites

Write $f^\nu$ for the dimension of the Specht module $[\nu]$ and $|\pi|$ for transposition length. We use the [Féray–Śniady character bound](https://annals.math.princeton.edu/2011/173-2/p06) for $\sigma\vdash n$,
\[
       \frac{|\chi^\sigma(\pi)|}{f^\sigma}
            \le \left(C\frac{\max(\sigma_1,\ell(\sigma),|\pi|)}n
                  \right)^{|\pi|}.                                \tag{7}
\]
After projecting $[\nu]$ onto invariants on any previously used tensor positions, the unused $n$ positions still carry an $S_n$ representation. By branching all its shapes are contained in $\nu$. Thus (7) applies to the normalized trace on the current space with $a^{1-\epsilon}$ replacing the first two entries. We use this only while that space is nonzero.

Set $d=\lfloor a^{\epsilon/10}\rfloor$. While $n\ge a^{1-\epsilon/2}$, projecting on invariants under any subgroup $G$ supported on at most $d D^2$ free positions retains a fraction between $1/(2|G|)$ and $2/|G|$ of the current dimension. Indeed lengths on that support are at most $a^{1-\epsilon}$ eventually, and there are at most $(dD^2)^{2j}$ permutations of length $j$. Hence the sum of absolute normalized nonidentity traces is at most
\[
                \sum_{j\ge1}((dD^2)^2 C a^{-\epsilon/2})^j=o(1).
\]

Fix a list in Section 5. By Schur–Weyl duality the multiplicity is bounded above by the invariant dimension in $[\nu]$ under any retained portion of the required symmetries. The $h_u[h_j]$ factor imposes $S_j\wr S_u$ on $u$ blocks of $j$ positions. In each retained type form complete groups of $d$ blocks. This misses at most $d a^{1-\epsilon}=o(a)$ further blocks. For each complete group use $G=S_j\wr S_d$ of order $(j!)^d d!$.

For every other complete symmetric input, including discarded types, incomplete groups and the ordered factors in (6), impose its internal symmetric group if its size is at most $D^2$. For larger sizes split into as few nearly equal blocks of size at most $\lfloor D^2\rfloor$ as possible, imposing internal symmetry on each. The sizes after such a split are at least $D^2/3$ eventually. Drop the exterior constraints on at most $2s$ positions. Perform all group projections on disjoint positions, stopping if fewer than $a^{1-\epsilon/2}$ free positions remain. The omitted positions then number at most $2s+a^{1-\epsilon/2}$. At least $N_0/2$ blocks still participate in complete wreath products. Their external factorials supply
\[
                  \sum_{\text{groups}}\log(d!)\ge\gamma N_0D,
                              \qquad\gamma=\epsilon/100.
\]
The factors of two in the projection estimate have logarithmic cost $O(p)$.

For the individual internal block sizes $r$ use, with any $\zeta>0$,
\[
            \log(r!)\ge r\log D-C_\zeta r
                            -\zeta D\,\mathbf1_{\{r<D\}}.
\]
This follows from $\log(r!)\ge r\log r-r$ and continuity of $x\log(1/x)$ at zero. There are at most $N_0+o(a)$ blocks smaller than $D$, since the split blocks are larger than $D$. Also $\sum r\ge p-2s-a^{1-\epsilon/2}$. Taking $\zeta=\gamma/4$ gives an internal factorial sum at least $p\log D-C_\epsilon p-\gamma N_0D/2$. Including the external factorials and list count, all of Section 5 has absolute bound
\[
             f^\nu\exp\{-p\log D+C_\epsilon p-\gamma aD/400\}.      \tag{8}
\]

## 7. Batches for the lower bound

For the rest assume $p\ge a/200$. We will prove
\[
                   L_{a+1}\ge f^\nu\exp(-p\log D-C_\epsilon p).     \tag{9}
\]
First reserve boxes in $\nu$, putting
\[
        \eta_i=\min(\nu_i,2+\lfloor\nu_i/D^4\rfloor),\qquad
                     \nu^-=\nu-\eta,\qquad p^-=|\nu^-|.
\]
Both are partitions since the rule increases by zero or one at each step in row length. We have $|\eta|\le2s+p/D^4=o(a/D)$, $p^-\ge a/400$ eventually, and $f^{\nu^-}\ge f^\nu p^{-|\eta|}$ by restricting a standard tableau to its leftmost $\nu^-_i$ boxes in each row and recording the other entries.

Start with $[\nu^-]$ and $n=p^-$ free positions. While $n\ge2a^{1-\epsilon/2}$, a batch imposes $S_k\wr S_{b_*}$ on $b_*$ blocks of size $k$. Choose
\[
       K=\lceil D\rceil,\quad K\le k\le HK,\qquad
          b_*=\lfloor\alpha n/k^2\rfloor ,
\]
with fixed $H>2$ determined below and sufficiently small absolute $\alpha>0$. We claim that the batch retains at least
\[
                       (2\,k!)^{-b_*}/(2\,b_*!)                    \tag{10}
\]
of the dimension. Project first to internal invariants, one block at a time. Section 6 gives at least $(2\,k!)^{-b_*}$, since $n-kb_*\ge n/2$.

For the average over block permutations take $\pi$ moving $v\ge2$ blocks and let $\widehat\pi$ be its action on the positions. Impose temporarily just the internal symmetries of its fixed blocks, giving $W_0$, and let $P_v$ be the internal projection on the moving blocks. The trace on the full internal invariant space equals $\operatorname{Tr}_{W_0}(\widehat\pi P_v)$ since $\widehat\pi$ normalizes the internal group. The dimension of this space is at least $(2\,k!)^{-v}\dim W_0$. On $W_0$ the bound (7) has base at most $\beta=1/(128k)$ for permutations supported on the moving positions. Indeed $kb_*\le\alpha n/k$, $n-kb_*\ge n/2$ and $a^{1-\epsilon}/n\le a^{-\epsilon/2}/2$. Choose $\alpha$ small enough for the absolute constant in (7).

On one block cycle of length $t\ge2$, the composition with internal permutations has length $k(t-1)+|\theta|$, where $\theta$ is the product of the internal permutations around the cycle. Indeed its cycles on tensor positions are in bijection with the cycles of $\theta$. Under the average, $\theta$ is uniform on $S_k$, independently across cycles. Including the dimension cost for this cycle, its contribution to the normalized absolute trace bound is at most
\[
 \begin{aligned}
 (2\,k!)^t\beta^{k(t-1)}
             \frac{\sum_{\theta\in S_k}\beta^{|\theta|}}{k!}
    &=2^t(k!)^{t-1}\beta^{k(t-1)}
                    \prod_{j=0}^{k-1}(1+j\beta)\\
    &\le 2^t\,128^{-k(t-1)} e^{k/256}\ \le e^{-2kt}
 \end{aligned}
\]
eventually. The product follows by inserting each next point into a cycle or starting a new cycle. Thus the sum over nonidentity block permutations is at most $\sum_{v\ge2}(b_* e^{-2k})^v=o(1)$. Averaging proves (10).


Each batch consumes between $\alpha/(2k)$ and $\alpha/k$ of the free positions. Stop as soon as $n<2a^{1-\epsilon/2}$. Use all sizes $K,\ldots,\lfloor HK\rfloor$ in order at level $-1$, unless stopped. The first $K$ sizes consume at least a fraction $c_0=1-e^{-\alpha/4}$ of $p^-$, including if stopped early since the stopping threshold is $o(p^-)$. Hence these blocks alone contribute grade at most $-c_0p^-/(2K)$. Choose $H$ large enough that if the process continues, at most $c_0^3p^-/16$ positions remain after this level. This follows by summing $\alpha/(2k)$ and using the exponential bound on the product of the remaining fractions.

At each level $t=0,1,\ldots$ take the $K$ sizes $K,\ldots,2K-1$. This consumes at least a fraction $c_0$ per complete level. All nonnegative levels together contribute at most
\[
      \frac{c_0^3p^-}{16K}\sum_{t\ge0}t(1-c_0)^t\le \frac{c_0p^-}{16K}.
\]
The resulting product $W=\prod_i h_{b_i}[h_{k_i}]$ of batch characters uses distinct size and level pairs. Its total grade is at most $-c'a/D$ for a fixed $c'>0$, with at least one site of level $-1$.

The logarithmic loss from (10) is at most $p\log D+C p$. Indeed $\sum_i k_i b_i\le p$, $k_i\le HK$ and $\sum_i b_i\le p/K$. Thus $\sum_i b_i\log(2\,k_i!)\le p\log D+O(p)$ and $\sum_i\log(2\,b_i!)=O(p)$. With $n_*$ free positions left, the invariant dimension is
\[
           \sum_{\rho\vdash n_*} f^\rho[s_{\nu^-}]\,s_\rho W .
\]
This follows by Schur–Weyl duality, using the free tensor power on the remaining positions. Since $\sum_\rho f^\rho\le n_*!\le\exp(o(a))$, some $\rho\subseteq\nu^-$ of size $n_*<2a^{1-\epsilon/2}$ satisfies
\[
     [s_\nu]s_{\rho+\eta}W\ \ge\ [s_{\nu^-}]s_\rho W
                     \ \ge\ f^\nu \exp\{-p\log D-C_\epsilon p\}.    \tag{11}
\]
For the first inequality use the Littlewood–Richardson rule, translating row $i$ of each tableau of $\nu^-/\rho$ to the right by $\eta_i$. The word is unchanged and column strictness is preserved. Indeed if $a_{ij}$ counts the letters $j$ in row $i$, the column inequalities are
$\rho_i+\sum_{l\le j}a_{il}\le\rho_{i-1}+\sum_{l<j}a_{i-1,l}$, which persist since $\eta_i\le\eta_{i-1}$. Translation is injective.

## 8. Fitting the remaining shape at low grade

We need $s_{\rho+\eta}$ in $\mathcal A$ at cost $o(a/D)$ using slots disjoint from $W$.

**Rows of length at least two.** For any partition $\tau$ without unit rows there exist $d_1,d_2,d_3\ge0$ and $v\in\{0,1\}$ such that
\[
         [s_\tau]\, h_{d_1}[h_2]h_{d_2}[h_2]h_{d_3}[h_2]h_1^v>0.
                                                                    \tag{12}
\]
Every even-row shape $\beta$ occurs in $h_{|\beta|/2}[h_2]$ by multiplying leading principal minors of a generic symmetric matrix with exponents $(\beta_i-\beta_{i+1})/2$. These minors are highest vectors for the congruence action. Use the even rows of $\tau$ singly. Pair the odd rows, observing that for $x\ge y\ge3$ odd, $(x,y)$ occurs in $h_{x-1}h_{y-1}h_2$ by Pieri through $(x,y-2)$. An unpaired odd row $x$ uses $h_{x-1}h_1$. Combine these occurrences by taking the sorted union of rows in each input and in the output. This rule follows by transposing the componentwise addition rule for positive Littlewood–Richardson coefficients. For addition, add corresponding row counts of the tableaux. The column inequalities just used and the lattice-word inequalities $\sum_{i<r}a_{ij}\ge\sum_{i\le r}a_{i,j+1}$ are additive. Iteration through intermediate shapes gives the rule for several factors. This proves (12).

Let $u$ be the number of unit rows of $\nu$, $h=s-u$, and write $x_i=\rho_i+\eta_i$ on the first $h$ rows. Each $x_i\ge2$. If $u=0$ apply (12) directly. Otherwise we need one auxiliary rectangle.

**An alternating constituent.** Choose $r\le h$ maximizing $r\nu_r$. Since $p-u\ge a/400$, harmonic summation gives
\[
     r\nu_r\ge a/(1000D),\qquad
     R=\lfloor\nu_r/(2D^4)\rfloor,\quad B=R-3,\quad n=r+u\le s .
\]
Then $r,B\ge a^{\epsilon/2}$ and $rB\ge a/D^7$ eventually by the bounds on $s,w$. Also $rR\le p/(2D^4)=o(a/D)$ and $x_i\ge R+2$ for $i\le r$.

Fix an even integer $k>12/\epsilon$. We claim that $e_n[h_k]$ contains some $s_\theta$ with $\ell(\theta)\le r$, $\theta_1\le B$. If $r\le B$ work directly, and otherwise apply the Schur involution and transpose the eventual answer. The involution sends $p_j[h_k]$ to $(-1)^{(j-1)k}p_j[e_k]$ by the power sums, so the transposed calculation uses $e_n[e_k]$.

Put $d=\lfloor\min(r,B)/D^2\rfloor$ and $M=\max(r,B)$. On $d$ letters use $F=\bigwedge^n U$ for $U=\operatorname{Sym}^k\mathbb C^d$ or $\bigwedge^k\mathbb C^d$ respectively. Since $d\ge a^{\epsilon/3}$ eventually, $J=\dim U$ satisfies $J/a^4\to\infty$. At the alphabet $(2,1,\ldots,1)$ the average value of the $J$ weights of $U$ is at most $1+C_k/d$, since the mean exponent of the first letter is $k/d$ and the exponent is bounded by $k$. Sampling distinct weights instead of sampling with replacement gives
\[
        \frac{F(2,1,\ldots,1)}{F(1^d)}
            \le \frac{J^n(1+C_k/d)^n}{J(J-1)\cdots(J-n+1)}
            \le \exp(o(1)+C_k n/d).
\]
On each Schur constituent $\mu$ this ratio is at least $2^{\mu_1}/(kn+d)^d$. Indeed branching in the first letter gives $2^{\mu_1}s_{(\mu_2,\ldots,\mu_d)}(1^{d-1})$ as a term and the Weyl dimension quotient is at most $(kn+d)^d$. If all $\mu_1>M$, the bounds contradict each other, since $d\log(kn+d)=o(M)$ and $n/d=o(M)$ by $dM\ge a/(2D^9)$. This proves the claim in either orientation.

**The determinant and complement.** Realize a highest vector of this weight $\theta$ as an alternating polynomial on $n$ columns of degree $k$ in each column, in dimension at least $n$. Multiply by the determinant on the first $n$ rows of these columns. The product is nonzero and symmetric, giving $s_{\theta+(1^n)}$ in $h_n[h_{k+1}]$. Use this type at level zero. Pad $\theta$ to $r$ rows and put
\[
             \beta=(R-1-\theta_r,\ldots,R-1-\theta_1).
\]
The shape $\psi=(R^r,1^u)$ occurs in $s_{\theta+(1^n)}s_\beta$. Indeed the skew diagram after removing $\theta+(1^n)$ from $\psi$ is a translate of $(R-1)^r/\theta$. The rectangle and complementary partition have Littlewood–Richardson coefficient one by determinant duality in $GL_r$.

Now add $\alpha=(x_1-R,\ldots,x_r-R)$ by the highest weight sum, and take sorted union with $\zeta=(x_{r+1},\ldots,x_h)$ by the transposed highest weight sum. This gives $\rho+\eta$. Each of $\beta,\alpha,\zeta$ has no unit rows. Use (12) at disjoint triples of levels from $0,\ldots,8$ of type $h_2$ with linear levels $1,2,3$. Their total size is at most $rR+|\rho|+|\eta|=o(a/D)$. The same estimate holds for the direct use of (12) if $u=0$. Thus grade cost is $o(a/D)$, since the determinant type is at level zero. No slot collides with $W$, since $2<k+1<K$ eventually.

## 9. Comparison

The negative grade in Section 7 more than covers Section 8, leaving total grade at most $-c'a/(2D)$. The pure series $Q$ can supply the remaining grade in $L_{a+1}$ because $m\ge a$ and that remaining index tends to infinity. The negative-level part is nonempty. Equation (11) proves (9).

For $p\ge a/200$ the ratio of the bound (8) to (9) is at most $\exp(2C_\epsilon p-\gamma aD/400)$ on increasing $C_\epsilon$ to cover both bounds. Choose $c_\epsilon\le1$ with $2C_\epsilon c_\epsilon<\gamma/800$. This ratio tends to zero. For $p<a/200$ Section 5 is empty and no division by a leading coefficient is needed. Combined with Section 4 these estimates prove (3). Since $L\ge L_{a+1}\ge0$ and (9) gives strict positivity when required, this proves (1).

The result is asymptotic and concerns the ordinary multiplicities only. It leaves the unrestricted conjecture open in this investigation.

