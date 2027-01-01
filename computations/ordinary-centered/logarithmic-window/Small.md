# A large third-row deficit with small second-row excess

Use [the main notation](Proof.md). Suppose along a sequence of failures
$$
   a\to\infty,\quad q\le a,\quad M+g=O(\log a),\quad
   k=O(\log a),\quad \log a=o(E),\quad E\le(\log a)^4 .
$$
We derive a contradiction. We may assume $K\ge a/4$, $q\sim a$, and the median of the padded $\nu$ is asymptotic to $a$, as in the main proof. Write
$$
  Q=\lfloor19a/20\rfloor,\quad L=\max(1,\#\{i\le a-2:\nu_i\le Q\}),
       \qquad L=O(1+M)=O(\log a).
$$

## 1. The earlier reduction

Here $K/(aE)=o(1)$ and $2(K+1)\le aE$ eventually. Use [the reduction](../carrying-exponents/Proof.md#2-reduction-to-a-scalar-estimate) with the smaller parameter
$$
 D=K+1-\lfloor E/2\rfloor,\qquad
 T=\lfloor E/10^5\rfloor,\quad d=\lceil 3K/(2a)\rceil+20T,\quad
 t=d-2T,\quad c=d+6T .
$$
We have $\log a=o(T)$, $d=(20+o(1))T$. Write $U_j$ for the permutation space, $V_j$ for its sum-zero subspace and $W_j=S_\nu V_j$. Put $P_l(j)=\operatorname{Sym}^l U_j$ and impose a cap on the individual exponents by a superscript $\le c$. Write $\langle X,Y\rangle_j=\dim(X\otimes Y)^{\mathfrak S_j}$.

By the low-density case of [the centering argument](../carrying-exponents/Proof.md#3-proof-of-the-scalar-comparison) it suffices to prove, for every fixed $P>0$, with $N=a-1$,
$$
   \sum_{j=0}^{K-2}\langle P_j^{\le c}(a), W_a\rangle_a
           \ge K^P\langle U_N\otimes P_D(N), W_N\rangle_N .           \tag{1}
$$
Indeed $c+4(K+1)/a+5\le E$ eventually, and the reduction, lifting and centering use no stronger bound on $L$. The earlier estimate with a quadratic dependence on $L$ was used in proving (1) itself.

We adapt [the orbit proof](../carrying-exponents/Orbits.md) to these parameters. On the right a monomial has one marked label. Its orbit contributes the $W_N$-dimension fixed by the product of permutation groups on the classes of equal exponents among the other $a-2$ labels. On the left use two fresh exponents for the mark and the new label and the analogous invariant dimension on ordinary labels in $W_a$. In the complementary notation
$$
  \omega=(q-\nu_{a-2},\ldots,q-\nu_1),\qquad
  W_N\simeq\operatorname{sgn}^q S_\omega V_N,\quad
  W_a\simeq\operatorname{sgn}^q S_{(q,\omega)}V_a .
$$
Exactly as in [Section 1 of the orbit proof](../carrying-exponents/Orbits.md#1-orbits-and-the-complementary-diagram), the two centered spaces are the permutation space on the $a-2$ ordinary labels and the same space plus a fixed line under the groups used here.

## 2. Many exponent classes

If the number $h$ of distinct ordinary exponents is at least $d+2T$, use the peeling and output choices of [Sections 3–5](../carrying-exponents/Orbits.md#3-at-least-d2t-distinct-unmarked-exponents). The changes concern only the assignment and its first-row guarantee. Here are the details.

When fewer than $T/2$ distinct indices below $T$ occur, peel off $\lfloor T/4\rfloor$ labels into distinct unused positions below $T$, leaving every class nonempty. This adds at most $T^2/4$ to the degree. Taking the largest classes first uses $o(T)$ donor classes since $h\le\sqrt{2K}+1=o(a)$. There are now at least $\lfloor T/4\rfloor$ occupied low indices and at most $2\sqrt K$ classes in all. For each index $i\ge d$ of multiplicity $b_i$ use cost $b_i i/t$, total $W\le K/t\le2a/3$. Other classes have cost zero.

Apply [the fixed-interval assignment](Schedules.md#3-a-fixed-initial-interval) and [the projection lemma](Gram.md) on these classes. The low indices below $T$ are the terminal candidates. The lemma applies since at most $L$ rows of $\omega$ exceed $q-Q$. The sum of assigned colors over labels through stage $s\le J$ is at most $1.1 f_s W$ and the final total is at most $W$. In particular the positions in $[T,d)$ have a prescribed batch, and their output colors recover every input class there.

Keep exceptional indices below $d+T$ in place, moving larger exceptions in increasing order to the first unused positions in $[d,d+T)$. Give the mark and the new label positions $d+T,d+T+1$. There are at least $T$ original occupied indices at or above $d+T$, and all but at most $\delta T$ of these drop by at least $T$. The output costs at most $D+T^2/4-(1-\delta)T^2+2(d+T)+1\le K-2$. Its record consists of the old marked exponent, the peeled positions, their donor indices and counts, the exceptional positions and moved indices and the catalogue choice. By the sorted-index count of the orbit proof the logarithm of the number of records at fixed output is at most
$$
              (\delta+o(1))T\log(a/T)+O(T+\log K).
$$

For a given output and record, let $\mu_s$ be the residual types after removing exceptions and successively the batches. On the good projections $q-(\mu_s)_1\ge0.9\gamma_s Q$ through $s=J$. The accumulated output color degrees $D_s$ satisfy $D_s\le 1.21\gamma_{s-1}(2a/3)\le0.9\gamma_{s-1}Q$ through that stage. The last batch fits with margin $0.81Q-2a/3\ge Q/12$. Hence the chains $(q-D_s,\mu_s)$ have detached top strips, exactly as in [the first-row argument](../carrying-exponents/Orbits.md#4-the-first-row-carries-the-colors). In their symmetric powers the color orbits restore the old stabilizers by Frobenius reciprocity. The terminal group has at least $T/100$ positions and therefore gives a factor of at least
$$
                  \exp((T/100)\log(a/T)-O(T)).
$$
This beats the record count times any fixed polynomial in $K$. Joint injectivity and summation over records prove the needed bound for these orbits.

## 3. Few exponent classes

For $h<d+2T$ keep the low-density assignment in [the few-class construction](../carrying-exponents/Orbits.md#2-fewer-than-d2t-distinct-unmarked-exponents), as follows. Write $l$ for the number of distinct ordinary exponents below $c$, $r=h-l$, and put $s=\min(T,\lfloor\sqrt{T(r+1)}\rfloor)$. Keep the low classes in place. If $l<s$, split off $s$ individual low labels into the lowest unused positions, leaving each class nonempty. There are enough such labels since $K/c=o(a)$. Otherwise split off none. This costs at most $2T(r+1)$. Place the $r$ high classes in order in the first unused positions below $d+4T$, and use two further unused positions there for the marks. There is room since $h<d+2T$. The degree is at most
$$
       D-2Tr+2T(r+1)+2(d+4T) \le K-100T
$$
eventually by the definition of $D$.

Let $m$ be the resulting number of ordinary classes. Then $m=O(T)$, $m\ge r+s$, $m\gtrsim\sqrt T$. The record cost per output has logarithm at most
$$
                 r\log(1+K/r^2)+O(m+\log K),                       \tag{2}
$$
omitting the first term at $r=0$. Indeed the roles of the $m+2$ positions and the numbers split from each old class use subsets and weak compositions of size $O(m)$, and the mark and parameters cost a polynomial. The $r$ sorted old high indices of sum at most $K$ have at most $\binom{K+r}r/r!$ possibilities by adding one and counting ordered compositions.

After restricting to the product of permutation groups on these $m$ ordinary classes, the old and new centered spaces split into the common sum $Y$ of their sum-zero spaces and trivial summands of dimensions $m,m+1$. The refinement by splitting can only increase the old invariant dimension. Each old term $S_\theta Y\otimes S_\eta\mathbb C^m$ has a new term $S_\theta Y\otimes S_{(q,\eta)}\mathbb C^{m+1}$ of the same Littlewood–Richardson multiplicity because the skew diagrams agree. The sign twists agree on these groups. The Weyl gain on trivial summands is at least
$$
         \prod_{j=1}^m(1+(q-\eta_j)/j)\ \ge\
                         (1+a/(2m))^{m-L},                            \tag{3}
$$
since $\eta\subseteq\omega$ and $q-\eta_j\ge Q$ for $j>L$.

For $m>1000L$, (3) suffices. Indeed $r<324T$ implies $r\le (324/325)m+O(1)$, using $m\ge r+s$ and distinguishing $r<T$ from $r\ge T$. Since $T$ is polylogarithmic, (2) costs at most $r\log a+O(m\log\log a+\log K)$ and (3) gains at least $0.999m(\log a-O(\log\log a))$ in logarithm. As $m\to\infty$ this proves the required polynomial surplus.

## 4. Creating an extra permutation block

Suppose $m\le1000L$. Put $v=100(m+L+1)=o(T)$.
Among the ordinary output levels choose the largest exponent $j$ supporting more than $v$ labels. It exists since $mv=o(a)$. Move $v$ labels at $j$ into the first level above $j$ that is not a mark. If this exceeds $c$, use an unoccupied lower level instead, which exists since $m=o(T)$. Call the chosen level $j'$, and let $y\le v$ be the number of labels already there. The added degree is at most $3v$, within our slack. Recording $j,j',v$ costs $O(\log a)$ in logarithm and restores the old output uniquely. All labels now at $j'$ form one block of size $b'=v+y$.

Forget symmetry on this entire block on the source side, retaining the permutation groups on all other ordinary levels. On the target keep full symmetry on the block. These comparisons are valid because before the move the level groups refined the source classes. Split off the sum-zero spaces of the other levels as before. The residual ranks are $u=b'+m-\mathbf1_{y>0}$ and $u+1$, where the block permutes $b'$ directions. For each source term of shape $\eta\subseteq\omega$ at rank $u$, use the corresponding term $\beta=(q,\eta)$ at rank $u+1$, with the same multiplicity. We show that imposing the character $\operatorname{sgn}^q$ on the block in $S_\beta\mathbb C^{u+1}$ costs at most $2b'!$ in dimension.

There is a height $1\le j_0\le L+1$ with at least $a/(2L+2)$ columns of $\beta$, since $\beta_1=q$ and $\beta_{L+2}\le q-Q$. Remove $2(b')^2$ columns of that height to obtain $\beta'$. The logarithmic dimension loss is $O(u^2(b')^2 L/a)=o(1)$ by the Weyl formula, since the original gap at every crossing pair is at least $a/(2L+2)$. Realize Schur spaces as highest polynomials with one variable column for every direction. For each $j_0$-element set $I$ let $\Delta_I$ be the minor on the first $j_0$ rows and those columns. Set
$$
          P_i=\sum_{I\ni i}\Delta_I^2,\qquad
                         P=\sum_I \Delta_I^2.
$$
At a generic matrix $P\ne0$ and $P_i/P$ are pairwise distinct. For each difference take a matrix with only one nonzero minor of this size, on a set containing just one of the two labels. The inequality $j_0<u+1$ guarantees such a set.

Fix a generic matrix. On its permutation orbit the $b'$ ratios for the moving labels are permuted. Lagrange interpolation at their $b'$ distinct values isolates any desired permutation by a product of $b'$ factors of degree $b'-1$. Clearing denominators and padding with $P^{(b')^2}$ gives tests in exactly the removed shape. Fix $b'!$ such tests, with evaluation matrix invertible on this orbit and hence on a dense open set of orbits. Multiplication of a highest polynomial of shape $\beta'$ by each test and averaging with character $\operatorname{sgn}^q$ gives jointly injective maps to that character space of shape $\beta$. Indeed vanishing of all such averages on the open set forces every evaluation of the original polynomial on those orbits to vanish. This proves the asserted factor $2b'!$.

Thus the final gain is at least
$$
                  \frac{(1+a/(2u))^{u-L}}{2b'!}.
$$
Here $u-L\ge90(m+L)$, $u=O(\log a)$, and $\log(b'!)=o(u\log a)$. This dominates (2), the added records and any fixed power of $K$. Summing over outputs now proves (1), since each of the three cases separately gives arbitrary polynomial surplus and one may use $P+1$ before adding them. This is the promised contradiction. $\square$
