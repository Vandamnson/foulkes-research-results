# Fixed excess with repeated second parts

Research draft of 31 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending. The results are asymptotic and use previous project drafts.

## 1. Results

For $a<b$ and $\lambda\vdash ab$ write
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],
 \qquad E=\#\{i\ge2:\lambda_i=\lambda_2\}.
$$

**Theorem (proposed).** Fix an integer $s\ge2$ and a real number $\epsilon>0$. For all sufficiently large $a$, at every gap and height, we have
$$
            \lambda_2=a+s,\qquad E\ge a^{1/2+\epsilon}
                 \quad\Longrightarrow\quad S\le T .                   \tag{1}
$$
Neither parity is restricted. The onset can depend on $s,\epsilon$.

**Corollary (proposed).** At all sufficiently large $a$, uniformly in $b>a$ and the height,
$$
                 \boxed{\qquad \lambda_2\le a+3
                             \quad\Longrightarrow\quad S\le T.\qquad} \tag{2}
$$

Indeed use the [quarter-area comparison](../mixed-quarter/Proof.md) with its parameter $1/8$. The bound on the second part there holds eventually, and its area $B_2$ vanishes for $\lambda_2\le a+2$ and equals $E$ for $\lambda_2=a+3$. This leaves only $E>a/8$ at $\lambda_2=a+3$. Apply (1) with $s=3$ and $\epsilon=1/4$. The unrestricted ordinary conjecture remains open.

Two different comparisons of high degrees enter (1). When the largest available degree is sufficiently large, we can avoid coincidences with old degrees. When it is smaller we allow coincidences, including alternating powers at equal degrees. A Casimir calculation ensures that two high factors can supply a long second row. A weight multiplicity estimate then gives enough multiplicity after averaging, even after accounting for the different ways of assigning the degrees.

## 2. What a failure would require

Suppose (1) fails along a sequence with $a\to\infty$, discarding zero source labels. Pad through row $a$ by Pieri. Write $q=a+s$. Reduce $b$ to $\min(b,q)$ as in [Promotion, §1](Promotion.md), keeping the tail and changing the first row to give the new size. This preserves the failure and the value of $E$. Write the reduced data still as $a,b,\lambda$ and put
$$
 \begin{aligned}
       g&=b-a\in[1,s],\quad N=\lambda_1-q,\quad
       \sigma=(q-\lambda_a,\ldots,q-\lambda_2),\\
       \theta&=(q^g,\sigma),\qquad A=|\theta|=sb+N .
 \end{aligned}
$$
We have
$$
                       N/a\longrightarrow\infty,\qquad
                         A=O_s(a\log a).                            \tag{3}
$$
The second bound is [the all-height estimate](../all-height-excess/Proof.md), §5 (10). For the first, use the [fixed-distance row thresholds](../fixed-rank-polynomials/Proof.md), Theorem A. For every fixed $u\ge1$ the last $u+1$ padded parts are bounded in terms of $s,u$ on the sequence, since $g\le s$. Hence
$$
        (s-g)a+N=|\sigma|\ge(u+1)(q-O_{s,u}(1)).
$$
Taking $u$ arbitrarily large proves the first bound. Only a sufficiently large constant lower bound on $N/a$ is needed below.

Fix
$$
 \gamma=\min(\epsilon/2,1/10),\qquad C=\lceil a^{1/2-\gamma}\rceil,
             \qquad U=a^{1/2+\gamma}.
$$
Then $(E+2)C\ge A+q$ for large $a$. Use [Promotion](Promotion.md) at this $C$. All implicit constants below can depend on $s,\gamma$. Choose an integer
$$
         M\ge\max\{s(s-1)/2,\ 100(s+4),\ (s+4)/\gamma\}.
$$
This is fixed on the sequence.

Write $V_i=\operatorname{Sym}^i V$ in a sufficiently large ordinary alphabet. The site character is trivial for even $q$ and sign for odd $q$. Each high profile $\beta$ is a multiset of degrees in $(C,q]$. Write $W_\beta$ for the product of the corresponding $V_i$, grouped by degree using the indicated character, and $L_x$ for the simultaneous derivative kernel on $x$ low sites of degrees $s,\ldots,C$, as in Promotion. In particular
$$
               T=\sum_\beta T_\beta,\qquad
               T_\beta=[W_\beta L_{b-\ell(\beta)}]_\theta .         \tag{4}
$$
Here and below brackets with a label denote its Schur multiplicity. Let $T_0$ be the sum restricted to profiles **without** an entry $q$.

In the source upper bound of [Promotion (3)](Promotion.md) an input consists of a list of counts $(n_d)_{s-g\le d<s}$ and a high profile $\alpha$. Put $j=\sum n_d$ and $k=a-j$. Discard every input whose original source summand in Promotion (3) is zero before applying any upper estimates. The sum of terms with $j=0$ is at most $T-T_0$ by multiplication by the full symbols. For $j>0$, put $m=\min(j,M)$. By [Promotion (4)–(5)](Promotion.md) the individual input contribution is at most
$$
      \left[\left(\bigotimes_{i=1}^m V_{t_i}\right)
          \left(\bigotimes_{d=s-g}^{s-1} V_{D_d}\right)
                    W_\alpha L_{a-m-\ell(\alpha)}\right]_\theta,      \tag{5}
$$
where $s-g\le t_i<s$ and $s+k\le D_d\le q$ are determined by the counts. All the $m+g$ displayed factors are labelled separately. We call them markers and determinant factors respectively. We have $\ell(\alpha)\le k$. Write $v$ for the largest of the $D_d$ and the degrees of $\alpha$. Thus $k\le v$.

We prove that the sum of the contributions with $j>0$ is $o(1)T_0$. This will contradict $S>T$, including when $T_0=0$. In every reassignment we preserve the low kernel in (5) and the total high degree including the labelled factors. The new high profile has $\ell(\alpha)+m+g$ sites, so its low kernel in (4) is exactly the one in (5).

## 3. Choices and counts

In both ranges of $v$ we select some old high sites from $\alpha$ and take them out of their groups. This polarization is injective by multiplication back. The remaining profile is $\alpha_0$. The degrees to be replaced consist of all $m+g$ labelled factors and the selected old high degrees. Write $t$ for the length of this list, $W$ for its sum. We will select so that the list includes $v$ and has $1\le m\le M$, $m+g\le t\le m+g+3$. The following procedure is used only when $v/C\to\infty$.

Choose ordered distinct integers $x_1,\ldots,x_t$ summing to $W$, with
$$
                     |x_i-W/t|\le v/(10t).                          \tag{6}
$$
Since $v\le W\le(t-1)v+s$, these lie in $[v/(2t),(1-1/(2t))v]$ eventually. In particular all exceed $C$. At most $v/(10^4t^2)$ values in their range may be forbidden in advance. There are still at least $c_t v^{t-1}$ choices for an absolute $c_t>0$ at fixed $t$. Choose the first $t-1$ in the interval of radius $v/(40t^2)$ about $W/t$. The last then satisfies (6). At the last free choice also avoid the forbidden values and earlier choices for the determined entry, and the one possible equality of the last two. The number excluded is at most twice the size of the forbidden set plus $2t+1$, proving the bound.

Here is the counting principle. If a nonnegative number $P_I$ associated with an input $I$ satisfies $P_I\le h T_\beta$ for each of at least $B$ assignments to output profiles, with at most $D$ assignments arriving at each $\beta$ and no output using $q$, then
$$
                        \sum_I P_I\le h(D/B)T_0 .
$$
Assignments are counted with all ordering choices, even when they would give the same subspace. Apply this within fixed $g,m,t$ and dyadic ranges $R\le v<2R$, where $R$ runs over powers of two. There are $O(\log a)$ ranges and boundedly many other parameters. We need no independence between different assignments.

## 4. When $v>U$

If a determinant factor has degree $v$, take no old high site. Otherwise take one of degree $v$. This ensures $v$ is among the replaced degrees. We first describe a small adjustment to avoid the degree $q$.

If $q$ is absent from $\alpha_0$, put $u=q$ and $\Delta=0$, with $\alpha_0'=\alpha_0$. Otherwise $v=q$. Choose $u<q$ as large as possible with $u+1$ absent from $\alpha_0$. Lower all entries above $u$ by one, obtaining $\alpha_0'$, and call their number $\Delta$. By (3) there are only $O(\log a)$ entries above $q/2$, so $q-u,\Delta=O(\log a)$. The shifted entries still exceed $u$ and the change is injective on distinct old degrees.

Choose the list (6) and use the new degrees
$$
              X_1=x_1+\Delta,\qquad X_i=x_i\quad(2\le i\le t).
$$
Require both that these are distinct and that they avoid $\alpha_0'$. They are at least $v/(2t)$ and strictly below $q$, and if a shift is used all are below $u$. Among entries of $\alpha_0'$ at most $O(a\log a/v)=o(v)$ are in this range, since (5) can contribute only at total degree $A$. Exclude these entries and their translates by $-\Delta$ in §3. One can require $|x_i-x_h|>\Delta$ for all distinct indices by excluding $O_t(1+\Delta)$ further choices at each step, including when checking the determined entry. Thus at least a constant times $v^{t-1}$ assignments remain. The output is
$$
                         \beta=\alpha_0'\sqcup\{X_1,\ldots,X_t\}.
$$

The tensor product on the replaced list injects into the tensor product on $x_1,\ldots,x_t$. Indeed, the original list dominates the new one by the elementary prefix estimate in [the weight lemma, §6](Lemma.md), using just the changed entries. Two-coordinate $\mathfrak{sl}_2$ transfers, or weight monotonicity and Cauchy, give the injection. This step is on labelled factors before grouping.

Next transfer one unit from each old degree above $u$ into the factor of degree $x_1$, if needed. These two-coordinate operators commute and are injective at each step since all donors remain above $u$ and the receiver finishes below it. The product commutes with permutations of the old equal-degree groups. No two such groups merge, and the new degrees are distinct and separate. Hence (5) is at most $T_\beta$ for each assignment.

For reversal, give the ordered list of the $t$ new degrees, the count list $(n_d)$ and $q-u$. There are $O(a\log a/R)$ possible entries of the required size in the output and $O(\log a)$ choices of $q-u$. Removing the list leaves $\alpha_0'$, which determines $\Delta$ and $\alpha_0$ given $u$. Recover the $x_i$. The count list determines the original $m+g$ labelled factors. If one old degree was selected, its value is $W$ minus their sum. Thus the record recovers the input and assignment.

For $j\le M$ the count list costs $O(1)$ and $v\ge a-M+s$. The incoming to outgoing ratio is $O((\log a)^{t+1}/a^{t-1})$ with $t\ge2$. For $j>M$ the list costs at most $(a+1)^g$, while $t\ge M$. The ratio is at most
$$
 O\left(a^g R\log a\left(\frac{a\log a}{R^2}\right)^t\right)
     =O\left(a^{g+1-2\gamma t}(\log a)^{t+1}\right).
$$
Here $R>U/2$. These bounds sum to $o(1)$ by the choice of $M$. This proves the needed estimate for $v>U$.

## 5. A pair with a long second row when $v\le U$

Now $k\le v\le U$, so $j>M$ and $m=M$ eventually. All high degrees are below $q$. At any nonzero input the old high profile has total
$$
        W_0=|\alpha|\ge|\sigma|-sj-Ck\ge N-O_s(a).
$$
Indeed this time use the **original source term** before insertion, which has only $k-\ell(\alpha)$ low nonmarker sites. Since $CU=O(a)$, (3) gives $W_0/a\to\infty$. We also have $W_0\le kv\le v^2$, so $v/\sqrt a\to\infty$ and $v/C\to\infty$.

Polarize all the old high groups temporarily. Label the sites by $i$ and their degrees by $d_i>C$. For each unordered pair $i,j$ project the product on these two sites to the sum of its two-row constituents
$$
               (d_i+d_j-h,h),\qquad h\ge v^{1/5}.                   \tag{7}
$$
We claim that these projections are jointly injective on (5) at type $\theta$. The other slots are spectators.

In fact any contributing type $\xi$ of the full old high tensor has $\xi_1\le\theta_1=q$. Let $D=\dim V$ and use the operator
$$
           \Omega_{ij}=\sum_{x,y=1}^D E_{xy}^{(i)}E_{yx}^{(j)}
$$
with the usual matrix units on the indicated factors. It is self-adjoint for the unitary metric. The Casimir $\sum E_{xy}E_{yx}$ at type $\zeta$ has scalar $\sum_u\zeta_u(\zeta_u+D+1-2u)$, by commuting the raising operators to the right on a highest vector. Subtracting the two individual Casimirs and dividing by two gives the eigenvalue
$$
                         d_i d_j-h(d_i+d_j+1-h)
$$
on a two-row summand. If a vector is killed by every projection (7), the quadratic form of each $\Omega_{ij}$ on it is at least $(1-o(1))d_i d_j$ times its squared norm. Indeed $v^{1/5}\le U^{1/5}=o(C)$.

On the other hand $2\sum_{i<j}\Omega_{ij}$ has eigenvalue at most $qW_0$ on all the permitted types, by the same subtraction since $\xi_1\le q$. The proposed lower bound there is
$$
    (1-o(1))\left(W_0^2-\sum_i d_i^2\right)=(1-o(1))W_0^2,
$$
using $d_i\le v\le U=o(W_0)$. This is impossible on a nonzero vector as $q=o(W_0)$. This proves joint injectivity without requiring the pair projections to commute.

For equal choices of the two **degrees**, all choices of indices are equivalent by the original permutation character. Thus take just one representative per unordered pair of degrees, allowing equal degrees at multiplicity at least two. For a given pair, after the projection all unused factors still have their indicated stabilizer character. Taking the sum of the resulting multiplicities over degree pairs bounds (5), since joint injectivity holds on the original grouped subspace. This also follows by taking the direct sum of the projection maps, one per degree pair, and using only the stabilizer of the untouched factors for each component.

## 6. Allowing coincidences in the smaller range

Fix an input and one degree pair in §5. Select these two sites. If none of the selected degrees and determinant degrees is $v$, select one further old site of degree $v$ by polarization. Thus $t=M+g+2$ or $M+g+3$ in §3. Write $P_I$ for the type-$\theta$ multiplicity using (7), the further polarization if any, all the labelled factors of (5), the unselected $W_{\alpha_0}$ and the low kernel. The indices $I$ include the pair. The sum of these $P_I$ bounds the contributions in this range.

Use (6), forbidding only degrees which occur in $\alpha_0$ more than $10^4 t^2$ times. This removes at most $v/(10^4t^2)$ values, since $\ell(\alpha_0)\le k\le v$. Take $\beta=\alpha_0\sqcup\{x_1,\ldots,x_t\}$. We claim that for **each** of the resulting assignments
$$
                            P_I\le O(v^{-M/5})\,T_\beta .            \tag{8}
$$

Consider a block consisting of the $t$ changed sites together with **every** occurrence of $x_1,\ldots,x_t$ among the unselected old high sites. The unchanged sites of this block are precisely the possible collisions. Its size $n$ is between $t$ and $t(1+10^4t^2)$, a bounded set of ranks. Outside this block the other modules will be identical on both sides.

A Schur label $\omega$ occurring on the input block contains a two-row label as in (7), by Littlewood–Richardson. In particular $\omega_2\ge v^{1/5}$. Its multiplicity on this block is at most the ordinary weight multiplicity at the input list of all $n$ degrees, by dropping both the projection and the symmetries of the unchanged sites. The block has maximum degree $v$ and $M$ entries at most $s$. Its new list consists of the unchanged degrees and the choices (6). All unchanged degrees are among those very choices, hence are in $[s+v/(3t),(1-1/(3t))v]$ eventually. Therefore [the weight lemma, §6](Lemma.md) gives the required dominance margin. Apply [that lemma, (2)](Lemma.md) with $m=M$, $r=n-M\ge2$ and the full stabilizer character at the output. The multiplicity there is at least a constant times $v^{M/5}$ times the ordered input multiplicity.

All possible ranks are fixed independently of $a$, so one constant suffices. The selected output groups are full groups in $W_\beta$, by the definition of the block. Tensor the resulting coefficient inequalities with the untouched factors and take type $\theta$. This proves (8).

To count the reverse choices, specify the ordered $t$ new degrees among the output degrees. Their removal leaves $\alpha_0$ even in the presence of coincidences. The output has at most $k+g+M=O(R)$ sites of high degree. Give the at most three selected old degrees in order, starting with the projected pair, and the original list of marker counts. This determines the whole input, the chosen degree pair and the assignment. The count costs at most
$$
                          O(R^{t+3}a^g).
$$
There are at least a constant times $R^{t-1}$ outgoing assignments. By (8) and the counting principle of §3 the contribution at this scale is at most
$$
                  O(a^g R^{4-M/5})\,T_0 .
$$
Since $R\ge\sqrt a/2$ eventually, the bounds sum to $o(1)T_0$. With §4 and the reserved part for $j=0$, this yields
$$
                         S\le T-T_0+o(1)T_0\le T .
$$
This contradicts the supposed sequence of failures. It proves (1), and the corollary follows as in §1. $\square$

The estimate on the number of repeated parts is used in lifting the separated high profiles in (4). The other main restrictions are the fixed number of determinant factors and the bounded ranks in the weight estimate. The constants obtained here are too large for a useful numerical onset.
