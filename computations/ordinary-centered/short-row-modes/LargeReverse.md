# Large positive excess above an even common length

Research draft for review, 1 January 2027. Work over $\mathbb C$. We use the [auxiliary sites and trace calculation](../sparse-changes/Proof.md#2-removing-the-incidence-equations), [evaluation at a symmetric tensor](../symmetric-tensor-evaluation/Proof.md#4-from-generic-evaluation-to-multiplicities), and [relative estimates for highest weights](../symmetric-tensor-evaluation/Weights.md). The notation below uses $t$ for the $k$ and $L$ for the $M$ of the [main proof](Proof.md).

## 1. Statement and notation

Write $b=a+g>a$, $c=b+t>b$ even, $d=c-a=t+g$, and
$$
 \lambda=(c+\alpha_1,\ldots,c+\alpha_p,c^{a-p-r},
                        c-\omega_r,\ldots,c-\omega_1)\vdash ab,
 \qquad \beta=(c^g,\omega).
$$
Use $S=[s_\lambda]h_a[h_b],\ T=[s_\lambda]h_b[h_a]$. Set
$$
             H=p+r+g+d,\qquad L=|\alpha|,\qquad n=r+g.
$$
The area identities are $|\omega|=at+L$ and $|\beta|=bd+L$.

**Proposition.** Uniformly as $a\to\infty$, suppose
$$
    \omega_{500}\ge a/20,\qquad
                     H\le L^{1/100000},\qquad\log a\le L^{.003}.
$$
Then eventually
$$
                          T\ \ge\ \exp(L^{.95}) S.                  \tag{1}
$$
All decimal exponents are exact. We repeatedly use $L\le rc\le H(a+H)$, so $a\ge L^{.999}$ eventually and $c\sim a$.

After determinant twisting and duality the positive letters are $V=(Y,X)$ on the target with $g,r$ coordinates respectively, or $X$ on the source. The negative letters are $U$ with $p$ coordinates. Even $c$ gives the trivial permutation character. Thus $S$ is at most the number of multisets of $a$ source atoms
$$
       (X,U),\qquad |X|=t+|U|,\qquad
                      \sum X=\omega,\quad\sum U=\alpha.
$$
This follows from the Cartan summand inclusion as in sparse-changes §2 after dualizing the determinant twist. Target atoms $(V,U)$ obey $|V|=d+|U|$.

For a lower bound put
$$
        f=p+1,\qquad D=\lfloor L^{.68}\rfloor,\qquad
                     m=\lfloor L^{.38}\rfloor .
$$
Remove a horizontal strip of length $fD$ from $\alpha$, and one of length $f(D+d)$ from $\beta$, in each case by deleting the bottom boxes in the rightmost indicated columns. Write the remaining partitions as $\gamma,\lambda^*$ respectively. The strips fit since $\alpha_1\ge L/H$ and $\beta_1=c$. Then $T$ is at least the multiplicity of the pair $(\lambda^*,\gamma)$ in degree $b-f$ of the polynomial algebra
$$
     \mathcal R=\operatorname{Sym}\left(
         \bigoplus_{0\le v<D} \operatorname{Sym}^{d+v}V
                                       \otimes\operatorname{Sym}^vU\right).
                                                                    \tag{2}
$$
Here letters also denote their row spaces. This is exactly the auxiliary-site argument of sparse-changes §2, using $p+1$ sites with $U$ of full row rank, $U$ degrees $D$ and $V$ degrees $D+d$. In the notation there, use $s=-d$ and take the degree threshold on $V$ equal to $D+d$.

In particular the target incidence equations do not constrain (2). We use matrix units on (2) with the inner product inherited on symmetric tensors of the orthogonal direct sum, each mode using factorial monomial norms.

## 2. The row reserves

Call the $U$ positions with $\alpha_i\ge L^{.80}$ active. On $V$ choose an active prefix of length $h$ by taking a longest complementary interval between entries of $\lambda^*$ on $[L^{.80},2L^{.80}]$, including the endpoints in the interval partition. Thus
$$
   \lambda_h^*\ge L^{.80},\quad \lambda_{h+1}^*\le2L^{.80},\qquad
      \lambda_h^*-\lambda_{h+1}^*\ge L^{.80}/(n+1).
$$
Use a zero part beyond the rank. Every $Y$ and at least the first $500$ old $X$ positions are active.

Partition the active prefix into consecutive blocks, ending a block after each $i<h$ with
$\lambda_{i+1}^*\le (1-1/(2n))\lambda_i^*$. Number these blocks $j=1,\ldots,z$. For each take $q_j$ to be $L^{-.05}$ times the first entry of $\lambda^*$ in that block rounded **down** to a multiple of $d$. Write $q(i)=q_j$ on block $j$ and zero on the inactive positions. Let $q_{z+1}=0$. Since each block lies within a factor two of its first entry,
$$
 \tfrac12 L^{-.05}\lambda_i^*\le q(i)\le2 L^{-.05}\lambda_i^*
                  \quad(i\le h),\qquad
               q_j-q_{j+1}\ge q_j/(10n).
$$

Rounding is negligible since $d\le H$. At each block endpoint $i$, including $h$, the actual gap in $\lambda^*$ is at least $4q(i)$. At $h$ this follows by distinguishing $\lambda_h^*\le4L^{.80}$ from its complement. In particular
$$
                        \Lambda_i=\lambda_i^*-q(i)
$$
is a partition and $q_z\ge (100(n+d))^{24}$. For $d\ge17$ these numbers will be restored by the successive prefix correction in Weights §3. We first give the argument in this range. The modification at $2\le d<17$ is given at the end of Section 3.

Put $\eta=L^{-.02}$. Suppose we have partial target lists of $N$ atoms with the following properties, using $u_i,v_i$ to denote their row sums.
* Every $|U|\le L^{.08}$. No atom with $|U|>0$ occurs more than $2L^{.08}$ times.
* Every atom supported at a $V$ position $i$, unless it is a pure $V$ power with $U=0$, occurs at most $2\lambda_i^* L^{-.48}$ times.
* The inactive rows of each alphabet have sum zero. On active rows $v_i\le(1-\eta/8)\lambda_i^*$ and $u_i\le(1-\eta/8)\gamma_i$.
* $N\le(1-\eta/8)a$.

### Pure powers

Put $W_U=|\gamma|-\sum_i u_i$. The hypotheses give $L\ge W_U\ge\eta L/10$ eventually. Add pure ground powers $V_i^d$ on active positions, so their respective numbers $F_i$ satisfy
$$
 \begin{aligned}
       \sum_{i\le h} F_i &= F=b-f-N-m-\sum_{i=1}^{n}q(i)/d,\\
        L^{-.04}\lambda_i^* &\le d F_i
                       \le \Lambda_i-v_i\qquad(i\le h).
 \end{aligned}                                                       \tag{3}
$$

Indeed the individual upper ends exceed twice their respective lower ends, with rounding immaterial. The sum of the rounded-up lower ends for $F_i$ is $O(Ha L^{-.04})=o(\eta a)$, while $F\ge\eta a/10$ eventually since $\sum_iq(i)/d=O(HaL^{-.05})$. By site balance,
$$
                    \sum_{i=1}^{n}(\Lambda_i-v_i)
                                      =dF+W_U+dm.
$$
The inactive sum is at most $2HL^{.80}=o(W_U)$ and rounding down the remaining upper ends costs at most $nd$ units in degree. This proves (3).

Extend $F_i$ by zero. Put $w_i=v_i+dF_i$ and
$$
                  \Delta_i=\Lambda_i-w_i\ge0,\qquad
                 W_V=\sum_i\Delta_i=W_U+dm .                       \tag{4}
$$
The new sum $w_i\ge L^{-.04}\lambda_i^*$ on every active row. There is no restriction on the multiplicities of the added pure powers.

## 3. From lists to exact multiplicities

**Claim.** If $B_0$ distinct partial target lists meet §2, then
$$
                  T\ \ge\ B_0 \exp(-O(H^3\log a)).                 \tag{5}
$$

Pigeonhole the two partial row sums at a loss of $\exp(O(H\log a))$ since all sizes are polynomial in $a$. This also fixes $N$ by site balance. Use a common filler choice (3), preserving distinctness. Take the span of the corresponding monomial orbit sums in (2). A move by a matrix unit $E_{ij}$ from atom $x$ to atom $y$ has squared norm contribution at most
$$
                            m_x(m_y+1)(x_i+1)x_j
$$
on a unit orbit sum as in sparse-changes §3. Here $m_x$ is the multiplicity of $x$ and both alphabets are used in identifying an atom.

On $U$, only modes with $|U|>0$ enter, so summing over moves and ordered row pairs gives normalized trace
$$
    \mathbb E\sum_{i\ne j} E_{ij}^* E_{ij}
      \le p^2(2L^{.08}+1)(L^{.08}+1)L\le L^{1.17}
$$
eventually. The Casimir estimate of sparse-changes §3 shows that the normalized compressed trace of projection to $U$-types $\tau$ outside distance $L^{.65}$ from the sorted $u$ tends to zero. Every occurring type has length at most the number of active rows by dominance of the sorted weight. Those within the stated distance satisfy $\tau\subseteq\gamma$ since the active row sums lie below $\gamma_i$ by at least $\eta(L^{.80}-fD)/8$, and the coordinate upper bounds survive sorting.

On $V$, every nonpure atom (including any atom with $|U|>0$) occurring at a positive $V$ coordinate $i$ has multiplicity at most $2w_i L^{-.44}$. For a move, at most one of the two atoms is a pure ground power. Thus Weights §2 applies with degree bound $2L^{.08}$, separation parameter $L^{.42}$ and additive parameter $L^{.5}$. Its normalized trace quantity satisfies
$$
                 \mathcal A_{L^{.5}}\le
             n^2(2L^{.08}+1)^2(2L^{-.42}+L^{-.5})=o(L^{-.16}).
$$
Apply Weights §1 at $\delta=L^{-.08}$. For a permutation $\pi$ with $w_i=w^\downarrow_{\pi(i)}$, all but a proportion tending to zero of the compressed trace has $V$-type $\sigma$ satisfying
$$
        |\sigma_{\pi(i)}-w_i|\le 4L^{-.08}w_i\quad(i\le h),\qquad
                          \sigma_{\pi(i)}=0\quad(i>h).
$$

We used $w_i\ge L^{.76}$ on active positions and dominance for the rest. The two type projections commute, so some simultaneous pair meeting both estimates occurs with multiplicity at least $B_0\exp(-O(H^2\log a))$. Indeed the combined good projection has rank at least half the dimension of the span, and the numbers of types and their dimensions have these bounds by counting parts and the Weyl formula.

Define $\chi$ to be the decreasing rearrangement of the list
$$
                         \sigma_{\pi(i)}+\Delta_i .
$$
Then $\sigma\subseteq\chi$ by (4) and sorting. Before sorting, the entries agree exactly with $\lambda_i^*$ on inactive positions and differ from $\Lambda_i$ by at most $4L^{-.08}\lambda_i^*$ on active positions. The endpoint gap ensures no active entry falls among inactive ones. Since $\Lambda$ is decreasing and comparable to $\lambda^*$ on the prefix, the multiplicative bounds by $(1\pm 5L^{-.08})\Lambda_i$ survive sorting. Consequently
$$
 \begin{split}
        |\lambda_i^*-\chi_i-q(i)|&\le q(i)/(100(n+d))^{22}
                                                    &&(i\le h),\\
                         \chi_i&=\lambda_i^* &&(i>h).
 \end{split}                                                       \tag{6}
$$
Here $q(i)\ge L^{-.05}\lambda_i^*/2$ on the prefix and $(100(n+d))^{22}\le L^{.001}$ eventually.

### The ordered correction sites

Take $m$ distinct positive integers $z_j$ of sum $W_U$ differing by at most $m+1$ from $W_U/m$, by taking consecutive integers and adding one on a final segment. They lie strictly between $L^{.08}$ and $D$ since $W_U\in[\eta L/10,L]$. On $m$ more sites use the factors $\operatorname{Sym}^{d+z_j}V\otimes\operatorname{Sym}^{z_j}U$.

These supply type $(\chi,\gamma)$ from $(\sigma,\tau)$ by Littlewood–Richardson and Kostka as in sparse-changes §3. Indeed the skew shapes have sizes $W_V,W_U$ respectively. Any constituent has length at most $H$ and thus dominates the list of the corresponding site degrees by $W_*/H>W_*/m+m+1$ eventually. Multiplication preserves the tensor product here because each new $U$ degree is distinct and absent from the preceding sites. This gives the indicated multiplicity in $\mathcal R$ in ordinary degree $b-f-\sum_iq(i)/d$.

### Restoring the prefix

Apply the prefix construction of Weights §3 from the last block to the first, ending at $\lambda^*$. The hypotheses there hold on the active prefix by §2 and (6), with later rows shared. Two minor adaptations are needed. First the sizes of the positive shapes need only share their residue modulo $d$. The intermediate first-row adjustments of size less than $d$ are chosen to keep that residue, and every step still increases the size by a multiple of $d$. Second the ambient algebra is (2). It is torsion-free over the polynomial algebra on the pure ground modes on any prefix. One can impose the $U$-highest condition of type $\gamma$ and the later $V$ weights and upper raising conditions exactly as in Section 4 of the evaluation theorem. They are preserved by pure ground multiplication. Thus the same estimates apply and the loss factor is at most $(1+|\lambda^*|)^{n\binom n2}$. The total increase of ordinary degree is $\sum_i q(i)/d$, as required. The auxiliary-site bound (2) gives (5).

### Small inner degree

For $2\le d<17$ we still have separation of the pure powers. Here $t\le15$, and $L=|\omega|-at\ge(25-t)a\ge10a$. In particular $\sum q(i)=O(HaL^{-.05})=o(W_U)$. Use the very same partial-list conditions, increasing the required sum of the $F_i$ in (3) by $\sum_i q(i)/d$ to $F'=b-f-N-m$. Keep the upper bounds $\Lambda_i-v_i$ unchanged. This is feasible because the sum of these bounds is $dF'+W_U+dm-\sum_i q(i)$, leaving more than enough for inactive positions and rounding. Now $w_i\le\Lambda_i$ on the active prefix. The same two trace estimates yield $\tau\subseteq\gamma$ and $\sigma\subseteq\lambda^*$, since $(1+4L^{-.08})(\lambda_i^*-q(i))\le\lambda_i^*$ on active positions and sorting preserves the bounds. The unused sizes in $\gamma,\lambda^*$ are $W_U,W_U+dm$ by site balance. The ordered correction sites therefore go directly to $(\lambda^*,\gamma)$ in degree $b-f$. This proves (5) in these degrees without using any evaluation theorem.

## 4. Lists with few different atoms

Recording an atom and its multiplicity costs $O(H\log a)$ in logarithm. Hence source lists with fewer than $L^{.98}$ different atoms number at most $\exp(O(L^{.984}))$.

For target lists choose $\lfloor L^{.986}\rfloor$ distinct atoms, using $Y=0$, exponents in $[\lceil L^{.005}\rceil,2\lceil L^{.005}\rceil]$ in the first $500$ old $X$ coordinates, zero on the others, and a pure $U$ power in the first coordinate to meet the balance. The $U$ degree is positive since $d\le H$. These positions are active, aggregate expenditures are $O(L^{.991})$, and site counts and degrees are within §2 since $\gamma_1\ge L/H-fD$ and each of the first $500$ old $\lambda^*$ entries is at least $a/20-f(D+d)$. There are at least $L^{2.5}$ available atoms. The binomial count and (5) imply
$$
                            T\ge \exp(L^{.986})
$$
eventually.

## 5. Lists with many different atoms

Fix the number $J\ge L^{.98}$ of distinct atoms in a source list. Adjoin $Y=(1,\ldots,1)$ to every atom to meet the target balance. The initial row sums are $\alpha$ on $U$ and $(a^g,\omega)\le\beta$ on $V$. Delete *all copies* of each of the following types.
1. Atoms meeting any inactive coordinate.
2. Atoms with $|U|>L^{.08}$, or with $|U|>0$ and multiplicity greater than $L^{.08}$.
3. Atoms supported on some active $V$ position $i$ with multiplicity greater than $\lambda_i^* L^{-.48}$.

The number of distinct deletions is $O(L^{.92})$. Indeed the total original mass on inactive coordinates is $O(HL^{.80})$, since each strip has size $O(HL^{.68})$. The second case uses total mass $L$. The third costs at most $2nL^{.48}$ types, since $\beta_i\le2\lambda_i^*$ on active positions.

Independently delete each remaining *type*, with all its copies, with probability $\eta=L^{-.02}$. A choice exists deleting at most $2\eta J$ further types and enforcing the bounds on $N$ and both row sums in §2. Indeed, for each row take the contributions of individual types including their multiplicities. Their maximum, as a fraction of the original capacity, is bounded as follows.
* On $U$, the maximum is at most $L^{.16}/L^{.80}$.
* On $V$, it is at most $2L^{.08}L^{-.48}$.
* For the site count, it is at most $2L^{-.48}$ since $\lambda_i^*\le c\sim a$ and every atom uses $V$.

Whenever the remaining row or site total is at least half its original capacity, its sampled removal has expectation at least $\eta/2$ times that capacity and variance bounded by the largest contribution times its expectation. Otherwise the required margin is already present. Chebyshev and the union bound over at most $H+1$ tests show that with probability tending to one the removals yield at least an $\eta/4$ fractional margin from every original capacity $\alpha_i,\beta_i,a$. The strip changes are $O(HL^{.68})=o(\eta L^{.80})$. Markov's inequality for the number of types proves simultaneous success. Fix a deterministic successful rule.

At least $J/2$ distinct types remain and every one has $|X|=t+|U|\ge1$. Choose an old $X_i$ positive on at least $J/(2H)$ types. Put $j=\lfloor J/(10H)\rfloor$. By a fixed rule choose $2j$ such types, one copy each. On any $j$ of them move a unit from $X_i$ to $Y_1$, and on the others move one the other way. The row sums and length are unchanged. Each of the two changes is injective on its chosen types. Their outputs and the unchanged atoms have respectively $Y_1=2,0,1$.

Every changed output occurs once, so the multiplicity requirements of §2 continue to hold, including on newly occupied coordinates. The input and changes are recovered from the output upon recording $i$ and the deleted types with multiplicities. Indeed $Y_1$ determines the inverse on each atom, and there is no need to record the identity of one occurrence among equal copies. The number of records costs
$$
                O((L^{.92}+\eta J)H\log a)=o(J/H)
$$
in logarithm, uniformly for $J\ge L^{.98}$. If $B_J$ is the number of source lists under consideration, (5) and the central binomial coefficient give
$$
                     T\ge B_J\exp(J/(20H))
$$
eventually, since the logarithmic loss in (5) is also $o(J/H)$. There are at most $a$ possible values of $J$. Combining the estimates for small and large lists by taking the maximum of the target lower bounds proves (1). $\square$
