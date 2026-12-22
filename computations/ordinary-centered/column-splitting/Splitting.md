# A linear allowance for deviations in ordinary Foulkes multiplicities

Research draft of 21 December 2026. This paper continues [Alternating columns](../alternating-columns/Columns.md), cited as AC. Both arguments and their earlier inputs await independent review.

## 1. The comparison

Work in characteristic zero and let $b>a$. For $\lambda\vdash ab$ of length at most $a$, pad with zeros through $b$ and take a positive integer $c$. Write
$$
 \begin{aligned}
 S&=[s_\lambda]h_a[h_b],& T&=[s_\lambda]h_b[h_a],\\
 D&=\sum_{i=3}^b|\lambda_i-c|,&
 H&=\#\{3\le i\le b:\lambda_i\ne c\}.
 \end{aligned}                                                               \tag{1}
$$
In particular $D\ge (b-a)c$ and $H\ge b-a$. The width $c$ is free to grow.

**Theorem 1.** There are absolute $\epsilon>0$ and $a_0$ such that for all $a\ge a_0$ and $b>a$,
$$
     D\le\epsilon a,\qquad
     \log(a/H)\ge\exp\big(200\sqrt{\log\log a}\big)
           \quad\Longrightarrow\quad S\le T .                                  \tag{2}
$$
In particular the same $\epsilon$ works for $H\le a^{1-\delta}$ at each fixed $0<\delta<1$, with onset depending on $\delta$. Even $H\le a\exp(-(\log a)^\delta)$ suffices eventually. The constants in the row condition are deliberately generous. There is no numerical onset in this result.

AC obtained an allowance $\epsilon_\delta a/\log\log a$ for $H\le a^{1-\delta}$. Its proof moved a long column of degree $r$ directly to $r$ groups of degree one. The cost per entry of the column grew with $r$. Here we split the degree in stages. Either a column contributes very little by antisymmetry, or many of its boxes must reappear in columns that will be split later. A weighted count over the stages bounds the total cost.

We prove a more precise result with the second row specified. Let
$$
    g=b-a,\qquad B=\lambda_2,\qquad M=\sqrt B,\qquad
                   R=1+D/M,\qquad X=\log(M/H).
$$

**Theorem 2.** Suppose along a sequence that
$$
 \begin{gathered}
 M\to\infty,\qquad M=o(a),\qquad D=o(a),\qquad R\le(\log M)^2,\\
 X\to\infty,\qquad X\ge\exp\big(100\sqrt{\log(2R)}\big).
 \end{gathered}                                                               \tag{3}
$$
For odd $c$ both multiplicities eventually vanish. For even $c$, eventually $S>0$, $T/S\to\infty$ and for some absolute $\kappa>0$,
$$
                  \log(T/S)\ge\kappa gc\log\left(1+\frac{M}{R(H+c)}\right).      \tag{4}
$$
Parity assertions here and below are understood on the respective subsequences.

**Deduction of Theorem 1.** If no absolute constants work, choose failures with $a\to\infty$ and $D/a\to0$ by taking $\epsilon=1/j$ and $a_0=j$ for successive $j$. Then $\lambda_3\le c+D=o(a)$. By the [short third row estimate](../moving-center/Center.md#1-statement) one must have $M=o(a)$, while the [distributed shear estimate](../distributed-shear/Comparison.md#1-the-result) forces $M\ge a/(10^4\log a)$ eventually. Consequently
$$
           R=o(\log a),\qquad X\ge\log(a/H)-O(\log\log a).
$$
The row condition in (2) now gives (3), a contradiction. This argument is why a theorem for $D=o(a)$ at controlled second row can yield an absolute linear allowance without restricting that row. The two earlier estimates are used only here.

## 2. What is needed from the scalar calculation

We specify the inputs to avoid using the conclusion of AC outside its range. Equations with prefix AC refer to that paper. In orientation $(n,f)=(a,b)$ or $(b,a)$, let $\alpha$ consist of the positive differences from $c$ below row two, and $\beta_n$ the positive deficits in reverse order through row $n$. Then $\beta_b=(c^g,\beta_a)$. For $i+j>0$ use the spaces and scalar alphabets
$$
 \begin{gathered}
 V_{ij}=\operatorname{Sym}^i U\otimes\operatorname{Sym}^j Y,\qquad
 A_l=1+q+\cdots+q^{l-1},\qquad F_{ij}=f-c+1-i+j,\\
                        G(k)=h_k[A_{f-c+1}].
 \end{gathered}
$$
A list $\rho$ consists of diagrams $\rho_{ij}$ with
$$
    m_\rho=[s_\alpha(U)s_{\beta_n}(Y)]\prod s_{\rho_{ij}}[V_{ij}]>0,\qquad
                     k=n-\sum|\rho_{ij}|.
$$
Every sum and product over groups is over $i+j>0$. Write $r=i+j$ for the degree. Then $\sum r|\rho_{ij}|=|\alpha|+|\beta_n|\le D$ and $k\ge n-D$.

By [AC Section 3](../alternating-columns/Columns.md#3-the-character-as-a-sum-over-diagrams) odd $c$ gives vanishing, since $D=o(a)$ and $B=o(a^2)$. For even $c$ the multiplicity is exactly $\sum m_\rho [q^{B-c}](1-q)Z_\rho$ with
$$
     Z_\rho=\left.\prod s_{\rho_{ij}}[A_{F_{ij}}-w C_{ij}]
                \right|_{w^j\,\mapsto\,G(k+j)} .                                \tag{5}
$$
Here the last operation is linear, and the only subtracted alphabets are $C_{10}=(1,q^{-1})$, $C_{01}=(1,q)$ and $C_{11}=(1)$. A single subtraction $x$ gives a sum over removals of vertical strips of size $u$ weighted by $(-x)^u$. Set $d_{ij}=|C_{ij}|$ counting letters, and
$$
 P_\rho=G(k)\prod s_{\rho_{ij}}[A_{F_{ij}}],\qquad
 P_\rho^\circ=G(k)\prod s_{\rho_{ij}}[q^{d_{ij}}A_{F_{ij}-d_{ij}}],
 \qquad C_\rho=[q^{B-c}](1-q)P_\rho^\circ.                                      \tag{6}
$$

Take $\zeta>0$ as in AC, sufficiently small. For lists with every height at most $\zeta r M/R$ in its group, [AC Sections 4 and 5](../alternating-columns/Columns.md#4-the-positive-approximation) give the following estimates. We refer to these lists as admissible.

* With $q_0=e^{-1/L}$ the mean $q\partial_q\log P_\rho^\circ$ equals $B-c$ at some $L=L_\rho$ in $[L_-,L_+]=[c_0M/R,C_0M]$ with absolute constants. Throughout this interval the variance $(q\partial_q)^2\log P_\rho^\circ$ satisfies $c_1 L^3\le V\le C_1(L^3+DL^2)$.
* At this radius $C_\rho$ is asymptotic to $q_0^{-(B-c)}(1-q_0)P_\rho^\circ(q_0)/\sqrt{2\pi V}$. In particular it is positive eventually. Throughout the interval $1\le P_\rho/P_\rho^\circ\le\exp(O(D/L))$ on the real axis.
* The absolute coefficient integral with any empty count between $n-D$ and $n$ and nonnegative scalar factors is bounded by their real product, including the empty factor, times $O(q_0^{-(B-c)}(1-q_0)L^{-3/2})$. This last bound needs no height or mean assumption. Laurent monomials are allowed by taking their real moduli.

Indeed the initial exponent is at most $\zeta M D/(2R)+2D$, and the empty rectangle supplies the mean lower bound, variance lower bound and angular decay AC (17). The cubic error on the central arc is $O((1+D/L)L^{-1/5})$. The empty count replacement AC (22) costs $O(R)\exp(-a/(2L)+O(D/L))$. These tend to zero by (3), since $D/L=O(R^2)$ and $R=o(a/M)$. These inputs do not require a bound on $R\log(2R)/X$.

## 3. Degree ranges and height cutoffs

Choose the following integers and real thresholds. The constant $A$ below is a number, distinct from the scalar alphabet $A_l$.
$$
 \begin{gathered}
 N=\lceil 2 R/\sqrt\zeta\rceil,\quad P=\lceil\exp(\sqrt{\log(2N)})\rceil,\quad
 K=\lceil\log N/\log P\rceil,\quad A=10^4,\\
 n_i=\lceil N/P^{i-1}\rceil,\quad
 x_i=X A^{i-1-K},\quad J_i=M e^{-x_i}\qquad(1\le i\le K+1).
 \end{gathered}                                                               \tag{7}
$$
Thus $n_{K+1}=1$ and $J_{K+1}=H$. At stage $i=1,\ldots,K$ handle all groups with degree $n_{i+1}<r\le n_i$. A degree there is a sum of at most $P$ positive integers at most $n_{i+1}$. In (3),
$$
   x_1\to\infty,\qquad P\log(2R)=o(x_1),\qquad
   M^{1-1/A}\le J_K\le J_i\le J_1=o(M/R)\quad(i\le K).                         \tag{8}
$$
For bounded $R$ this follows from $X\to\infty$. For unbounded $R$ tending to infinity, $K\le1+\sqrt{\log(2N)}$, so $\log(A^K P\log(2R))\le(1+\log A+o(1))\sqrt{\log(2R)}$. Use (3) and $X\le\log M$. The same argument by subsequences proves (8) in general.

Call a list short if every group at stage $i$ has height at most $J_i$. Comparisons with the real cutoffs are literal. Groups of degree above $N$ are left alone, since $D/r\le\zeta r M/R$ there. Both singleton shapes lie inside the respective outputs of height at most $H$. Consequently all short lists are admissible.

**Claim.** In each orientation the multiplicity equals
$$
                 (1+o(1))\mathcal C,\qquad
                 \mathcal C=\sum_{\rho\ {\rm short}}m_\rho C_\rho.              \tag{9}
$$
We first check the short lists themselves. The exclusion of all remaining lists is the main new estimate, in Sections 5 through 8.

## 4. Choosing the row cutoff at the actual radius

For a short list set $\tau=\rho_{10}$. Call the list wide if $\tau_1>X L_\rho/8$. For any other short list, [AC Lemma 5](../alternating-columns/Columns.md#6-one-letter-outside-the-alphabet) gives AC (25) unchanged. In fact (24) there only requires $\tau_1/L_\rho\le X/8$ and $R e^{-7X/8}=o(1)$. Thus (5) gives $(1+o(1))C_\rho$ termwise there. This uses the individual radius in the cutoff. A common cutoff at $X L_-/8$ could be too small to control the long rows in the present range.

For the wide lists use the horizontal strip of [AC Section 7](../alternating-columns/Columns.md#7-moving-a-horizontal-strip). Take $P_0=\lceil A_0 R^2\rceil$ with $A_0$ a sufficiently large absolute constant that $P_0>N$ and $P_0\ge100$. Choose the first $P_0\le r\le2P_0$ with $r|\rho_{r0}|\le L_-/10$, which exists since $D/L_-\le R^2/c_0$. Move the bottom boxes of the last $w=rt$ columns of $\tau$ to a horizontal strip of length $t=\lfloor L_-/r\rfloor$ at degree $(r,0)$. As in AC, the receiving multiplicities summed over strips dominate the old one by Pieri and $\operatorname{Sym}^{rt}U\subseteq\operatorname{Sym}^t(\operatorname{Sym}^r U)$. All receiving lists are short since $r>N$.

**Comparison of the radii.** Write $L_1,L_2$ for the two radii of these lists. At any $L\in[L_-,L_+]$ their means differ by $O(wL)$. To check this, one box added or removed changes the initial exponent by $O(L)$ since both affected groups have heights $O(L_-)$ and the shift in (6) is bounded. Each hook of length $j$ in the log derivative contributes $j/(e^{j/L}-1)$. This decreases from at most $L$ to zero. The shortened hooks in the affected row have distinct lengths, and so do those in the affected column. Their changes therefore telescope in absolute upper bound to at most $2L$. The new hook and the content numerator each cost at most $L$. A change of one in the empty count costs $O(L)$ by the product for $G$. This proves the mean bound. At the smaller radius the difference is $O(L_{\min}^2)$. The derivative of the mean with respect to $L$ is $V/L^2\ge c_1L$, so $L_{\max}=O(L_{\min})$.

Each affected singleton row retains length at least $X L_1/9$. Thus at the receiving radius $L_2$, the cost in AC (28) per affected row is now
$$
        O\big(H\log(eL_2/H)+L_2 e^{-\Omega(X)}\big).
$$
There are $O(R^2)$ such rows. The sum is $o(t)$ since $t\gg M/R^3$ and $\log(2R)=o(X)$. The gain at $(r,0)$ is at least $2^t$ by AC (19) in reverse. The empty factor increases. The absolute integral estimates of Section 2 and the small-height strip estimate AC (20) give the other costs $O(R)e^{O(R^2)}$ as in AC (26). The inverse choices cost at most $2P_0 e^{O(\sqrt D)}$ by the partition bound, negligible against $2^t$. The wide lists contribute $o(\mathcal C)$ in both the exact sum and the positive approximation. This proves (9) restricted to short lists.

## 5. Splitting one column

At stage $i$ consider a column of length $v>J_i$ in a group $V_{de}$ of degree $r=d+e$. Break the string of $d$ positive and $e$ deficit letters into consecutive blocks of length $n_{i+1}$, allowing a shorter last block. This fixes $p\le P$ spaces $W_1,\ldots,W_p$, each a group of degree at most $n_{i+1}$. Block symmetrization gives $V_{de}\subseteq\bigotimes_t W_t$. In the calculation below one can first regard equal spaces as separate factors and then restrict to the diagonal.

The exterior power of order $v$ of this tensor product has a Schur–Weyl expansion with terms $\bigotimes_t\mathbf S_{\gamma_t}W_t$, where $\gamma_t\vdash v$. The coefficient is
$$
      m(\gamma)=\dim\operatorname{Hom}_{\mathfrak S_v}
                     \left(\operatorname{sgn},\bigotimes_{t=1}^p[\gamma_t]\right).
$$
Here $[\gamma]$ denotes a Specht module and $f^\gamma$ its dimension. Put $b_J(\gamma)=\sum_{j>J}\gamma_j$, the number of boxes below row $\lfloor J\rfloor$.

**Lemma 3.** If $\sum_t b_{J_{i+1}}(\gamma_t)<v/2$, then uniformly under (3)
$$
                m(\gamma)\le e^{-v x_{i+1}/16}\prod_t f^{\gamma_t}.             \tag{10}
$$
In the complementary case use the trivial upper bound $\prod_t f^{\gamma_t}$ and retain the information that at least $v/2$ boxes lie below the new cutoff in total.

**Proof.** For each $\gamma$ separate its first $\lfloor J_{i+1}\rfloor$ rows $\gamma^+$ from the remaining partition $\gamma^-$. If $b=|\gamma^-|$, then $[\gamma]$ embeds into the induced module from $[\gamma^+]\otimes[\gamma^-]$ on groups of orders $(v-b)!$ and $b!$. The skew shape remaining after deleting $\gamma^+$ is a translate of $\gamma^-$. The Littlewood–Richardson rule gives both the embedding and $f^\gamma\ge f^{\gamma^+}f^{\gamma^-}$ by restriction. The dimension cost in each factor is therefore at most $\binom vb\le 2^v$.

Take the orthogonal decomposition of the induced tensor product by choices of the $b$ letters in each bottom part. In each summand more than $v/2$ letters belong to every top part. Write $m$ for their number. Compress the sign projection to this summand. Its trace is bounded by the trace of the sign projection for the subgroup on the $m$ common letters, which preserves this summand. This follows from the order of the two projections on the full space. We may choose the subgroup separately on every diagonal block.

All constituent diagrams for this subgroup have height at most $J_{i+1}$ in every factor by branching. Apply [AC Lemma 3](../alternating-columns/Columns.md#2-alternating-tensors-of-several-representations) to them with
$$
             J=\max(\lfloor J_{i+1}\rfloor,\lceil\sqrt m\rceil).
$$
The fraction occupied by sign is at most
$$
               4^{pm}\max\left\{\frac1{\lceil m/2\rceil!},
                               (4epJ/m)^m\right\}.                            \tag{11}
$$
Indeed $\log m\ge\log M-x_i-\log 2$, $x_{i+1}=A x_i\le\log M$, so $\log(m/J)\ge (x_{i+1}-x_i)/2-O(1)$. In particular $m\ge4epJ$ eventually. Since $p\le P=o(x_1)$, each term in (11) including the prefactor is at most $\exp(-m x_{i+1}/3)$ for large parameters. Summing the diagonal traces and allowing $2^{pv}$ for the inductions gives (10).

## 6. Counting boxes across stages

Starting with a list outside (9), run stages $1,\ldots,K$ in order. At each stage delete all columns of length $v>J_i$ from each group of that degree range. By vertical Pieri the old Schur module embeds in the remaining module tensored with the exterior powers for these columns. Split the columns as in Section 5. Insert each block character into its destination group by the Littlewood–Richardson rule, in a fixed order, keeping only lists of positive final transverse multiplicity. The weight $\sum r|\rho_{de}|$ is conserved at each stage. All added shapes enter groups of strictly later stages or the singleton groups, so the process ends in a short list.

Record the group and length of each deleted column and which case of Lemma 3 was used. Let $V_i$ be the sum of lengths recorded at stage $i$ and $B_i$ the corresponding sum for the complementary case. Define
$$
                      W=\sum_i x_i V_i,\qquad V_0=\sum_i V_i .
$$
A nonempty record has $V_0>J_K$. The crucial inequality is
$$
                   \sum_i x_i B_i\ \le\ \frac{2}{A}W.                           \tag{12}
$$

To prove this, if the Littlewood–Richardson coefficient $c_{\mu,\gamma}^{\theta}$ is positive, then for every $J$
$$
                    b_J(\theta)\ge b_J(\mu)+b_J(\gamma).                       \tag{13}
$$
Indeed $\theta$ is dominated by $\mu+\gamma$ and the total sizes agree. Thus whenever a block arrives in a group to be handled at stage $j>i$, all its boxes counted below $J_{i+1}$ can be charged to the cumulative count below $J_j\le J_{i+1}$ in that group. No previous charge is lost by (13). A block entering a singleton cannot have any such boxes, since the final singleton has height at most $H$. At stage $j$ all boxes below $J_j$ are contained in deleted columns. The available count is therefore at most $V_j$. Each complementary column sends at least $v/2$ boxes forward, where they have weight at least $x_{i+1}=A x_i$. Summing over destinations proves (12). This counts only the first destination of each block. If its column later splits again, its new contributions go to still later destinations.

**Upper bound with paths.** For a fixed record the product of the small sign fractions is at most
$$
     \exp\left(-\frac1{16}\sum_i x_{i+1}(V_i-B_i)\right)
          \le \exp\left(-\frac{A-2}{16}W\right).                                \tag{14}
$$
The remaining factor $\prod f^{\gamma_t}$ allows us to replace each block of size $v$ by $v$ ordered copies of its space, for an upper bound. More precisely, at fixed old and new destination diagrams $\mu,\theta$, summing $c_{\mu,\gamma}^{\theta} f^\gamma$ over $\gamma\vdash v$ gives the number of paths adding $v$ single boxes from $\mu$ to $\theta$ by Pieri. This bound is applied after retaining only records attainable with the recorded alternatives in Lemma 3. We may enlarge the path sets for each such record because (14) depends only on the record. We do not require (12) for arbitrary paths introduced by this enlargement.

Consequently, for each original transverse multiplicity we have an upper bound by summing the final short multiplicities over records and paths with the factor (14). To obtain it, expand the embeddings stage by stage, discard zero terms, group by record and intermediate shapes, then enlarge the path sums. The space underlying a destination may itself be a symmetric power. The path calculation takes place on that space before evaluating the resulting polynomial characters in $U,Y$.

## 7. Scalar estimates for intermediate diagrams

The intermediate diagrams need not be admissible. Estimating inverse paths with their actual lowest powers could cost $\exp(\ell(\rho_{de})/L)$ per box. We modify the real comparison weights of the intermediate diagrams only. All coefficient integrals are still for the original terms in (5).

Work at the radius of a final short list, with $q_0=e^{-1/L}$. For a diagram $\tau$ in any group of alphabet length $F=F_{de}$, put
$$
 \begin{aligned}
  N(\tau)&=\sum_j(j-1)\tau_j,\qquad
  N_\ast(\tau)=\sum_{j\le J_1}(j-1)\tau_j,\\
  S_F(\tau)&=q_0^{-N(\tau)}s_\tau[A_F](q_0),\qquad
              U_F(\tau)=q_0^{N_\ast(\tau)}S_F(\tau).
 \end{aligned}                                                               \tag{15}
$$
Use $U_F$ only in degrees at most $N$ of (7). It majorizes the actual real scalar and agrees with it at the final short diagrams. Higher degrees are unchanged throughout and keep their actual scalars. All alphabet lengths and all exponents in the content numerators are at least $a-o(a)$ since $D=o(a)$.

**Single boxes.** If $\sigma$ is obtained by deleting a box from $\tau$, then
$$
       \frac{U_F(\sigma)}{U_F(\tau)}
               \le \frac3L\,\frac{d(\sigma)}{d(\tau)},\qquad
                    d(\tau)=f^\tau/|\tau|! .                                  \tag{16}
$$
In fact the initial exponent now costs at most $e^{J_1/L}=1+o(1)$ at every height. The missing numerator costs at most two. The removed hook gives $1-q_0\le1/L$ and each hook shortened from $j$ to $j-1$ costs at most $j/(j-1)$ by the hook-content formula as in AC (19). This proves (16). The sum over inverse paths of $u$ steps from a fixed diagram of size at most $D$ is therefore bounded by $(3D/L)^u$ by branching.

**Whole columns.** If $\bar\tau$ is obtained by deleting the first column, of length $v$, then
$$
 \frac{U_F(\tau)}{U_F(\bar\tau)}
      \le\frac{S_F(\tau)}{S_F(\bar\tau)}
      \le q_0^{-\binom v2}e_v[A_F](q_0)
      \le\prod_{t=1}^v(1-q_0^t)^{-1}
      \le \big(e(1+L/v)\big)^v.                                                \tag{17}
$$
The first inequality uses $N_\ast(\tau)\ge N_\ast(\bar\tau)$. For the second use vertical Pieri on the real alphabet and $N(\tau)-N(\bar\tau)=\binom v2$. The last two follow by principal specialization and $(1-e^{-t/L})^{-1}\le1+L/t$, then $v!\ge(v/e)^v$. Since $v>J_i$ at stage $i$, the combined cost of all column deletions is at most $\exp(W+O(V_0))$.

**The signed groups.** Bound the absolute integral for (5) by the real weights (15) and the empty factor. As in AC (20), all vertical strips in the singleton groups together cost $\exp(O(D/L))$ since their original heights are at most $H=o(L)$. This includes the change of empty count, at most $2^u$ for $u$ letters, and the absolute Laurent weights. The same estimate holds if the original $11$ group has height at most its cutoff. If its height $v$ exceeds that cutoff, the group can only grow until processed, so $v\le V_0$. The actual scalar for every shortened shape is bounded by its weight in (15). A strip of size $u$ is bounded by summing all paths of length $u$ in (16). Thus this group's additional cost is at most
$$
                \sum_{u=0}^v (6D/L)^u\le \exp(O(v\log(2R))).
$$
Here the integral estimate always uses the actual empty count of each term and (5) gives $k+u$ when $u$ is the total strip size. We use no coefficient estimate at the intermediate weights.

## 8. Summing in reverse

Fix a record from Section 6 and a final short list $\rho^\ast$, and use its radius. Compare the total absolute contribution from all initial lists assigned along these paths with $m_{\rho^\ast}C_{\rho^\ast}$. This assignment needs only the nonnegative upper bound on multiplicities following (14). Each original scalar coefficient can be bounded separately for every destination, at the radius of that destination.

Undo the stages in reverse order. At each stage first undo the insertions of all blocks in reverse order. Then reinsert the recorded columns at the left of their diagrams, which determines the previous shapes uniquely whenever possible. The record determines all block labels and sizes, even when labels repeat. There are at most $P V_0$ single-box insertions to undo. By (16) the summed inverse cost is at most $(1+3D/L)^{P V_0}$. The bound is uniform in the shape reached at each step. Keep paths of the prescribed sizes, so the total degree at stage boundaries is unchanged and all diagram sizes remain at most $D$. The column costs from (17) are uniform in these choices. Ordinary real products at the endpoints can therefore be compared by multiplying the bounds for the intermediate weights. This step does not assume that the first and last diagrams were nested.

For the empty factor, the number of nonempty sites increases by $(p-1)v$ for each split into $p$ blocks. The change between endpoints costs at most $2^{P V_0}$ by the rectangle product. Section 7 has already allowed the empty count changes due to the signed factors. Converting the final real product to (6) costs $\exp(O(D/L))$, and the absolute integral comparison costs $O(R)$ by Section 2. With (14) the resulting bound relative to the final coefficient, for this record, is
$$
 O(R)\exp\left(-\frac{A-2}{16}W+W+
              O\big(R^2+P V_0\log(2R)\big)\right)\le e^{-W}.                    \tag{18}
$$
Indeed $W\ge x_1 V_0$, $V_0>J_K\ge M^{1-1/A}$ and (8) holds.

There are at most $K D/J_K$ recorded columns since at any stage the total size is at most $D$. Each column needs only its stage, group, length and one binary choice. The number of records is bounded by
$$
               \exp\big(O((1+K D/J_K)\log(2M))\big)
                         =\exp(o(J_K)).
$$
Here $R\le(\log M)^2$ and $A=10^4$ suffice. Thus (18) summed over all nonempty records is $o(1)$ uniformly in the final short list. Together with Section 4 this proves (9).

## 9. The final comparison

The two singleton diagrams alone, with the remaining sites empty, give a short list of positive multiplicity in each orientation. In particular (9) and Section 2 give $S>0$ eventually for even $c$.

Apply the injection of [AC Section 9](../alternating-columns/Columns.md#9-adding-the-missing-rectangle) to the short source lists. Prefix $g$ rows of width $c$ to the deficit singleton $\tau=\rho_{01}$. The output deficit is itself enlarged by exactly these rows, so the skew character, and hence the transverse multiplicity, is unchanged. All staged groups are untouched and the new singleton height is at most $H$. This is an injection into the short target lists.

For clarity, at the receiving radius the new denominator hooks give a logarithmic gain of at least
$$
                g\sum_{j=1}^c -\log(1-e^{-(H+c-j)/L}).                          \tag{19}
$$
The log losses from initial powers, empty sides and content numerators are at most
$$
       (g|\tau|+2gc)/L+
                O\big((gc+gD/L)e^{-a/(2L)}\big).
$$
This uses that each old numerator length drops by at most $2g$ and all such lengths are $a+o(a)$. Since $H/L=o(1)$, $D/L=O(R^2)=o(L)$ and $D=o(a)$, the losses are $o(gc)$ for $c\le L$ using $|\tau|\le cH$, and $o(gL)$ otherwise. The coefficient comparison costs a further factor $O(\sqrt{1+gc/L})$ by the unchanged old hooks and the variance estimates as in AC Section 9. The same central arc estimate is valid here because $R\le(\log M)^2$.

For $c\le L$ the gain in (19) is at least a positive constant times $gc$ and tends to infinity even when $gc$ stays bounded, by $H/L=o(1)$. It is at least a constant times the right side of (4) without $\kappa$, by $L\ge c_0 M/R$ and the comparison of $-\log(1-e^{-x})$ with $\log(1+1/(c_0 x))$ on $0<x\le2$. For $c>L$ the last $\lfloor L\rfloor$ terms give a constant times $gL$, while $gc\log(1+M/(R(H+c)))\le gM/R$. In both ranges the additional integral factor is absorbed. Summing over the injection and using (9) proves Theorem 2.

**Scope.** The count $H$ includes all padded zeros and is still subject to a substantial restriction. The proof uses that $X$ can supply separated height cutoffs through all the degree ranges. There is no argument here for arbitrary row counts or for an unrestricted resolution of the ordinary conjecture.
