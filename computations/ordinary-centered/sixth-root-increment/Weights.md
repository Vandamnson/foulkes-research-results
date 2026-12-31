# Interlacing patterns with a bound on the total degree in each step

Research draft of 31 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. The two inputs are the [interpolation lemma](../symmetry-recovery/Graph.md) (Graph) and the [interlacing argument](../symmetry-recovery/Chains.md) (Chains). Independent review and formal verification are pending.

## 1. Statement and proof strategy

Use $K_{\lambda,\alpha}$ for the dimension of weight $\alpha$ in $\mathbf S_\lambda\mathbb C^n$, and $K^{\chi_0}_{\lambda,\alpha}$ for the dimension transforming by a prescribed linear character $\chi_0$ of a permutation group $G_0$ preserving $\alpha$. Use analogous notation for $\beta,G,\chi$. No inclusion between these two groups is assumed.

**Lemma (proposed).** Let $Z\ge40000$, $X=2^Z$, $n=m+r$, and suppose
$$
 \begin{gathered}
 m\ge 100000,\quad 2\le r\le1.1m,\quad n\le X^{1/6},\\
 \lambda_2\ge C\ge 2^{113} n^2 Z^3,\qquad |G|/|G_0|\le 2^{5m}.
 \end{gathered}                                                     \tag{1}
$$
Let $\alpha,\beta$ be nonnegative integer lists of length $n$ and total $|\lambda|$, with the last $m$ entries of $\alpha$ at most an integer $s_*\le m$, $s_*\ge0$. Assume the decreasing rearrangements satisfy
$$
       \sum_{i\le j}(\alpha_i^\downarrow-\beta_i^\downarrow)
                        \ge 40(n-j)C\qquad(1\le j<n).                 \tag{2}
$$
Then
$$
              \boxed{\quad K^\chi_{\lambda,\beta}
                          \ge 2^m K^{\chi_0}_{\lambda,\alpha} .\quad} \tag{3}
$$

We can assume $K^{\chi_0}_{\lambda,\alpha}>0$. A pattern is an interlacing chain $(\rho^0,\ldots,\rho^n)$ with $\ell(\rho^i)\le i$, top $\rho^n=\lambda$ and successive size differences $\alpha_i$. By branching there are $K_{\lambda,\alpha}$ such patterns. With $\mu=\rho^r$ we have $\mu_i\le\lambda_i$ and $|\lambda|-|\mu|\le ms_*$. Thus if $\Delta_p=\lambda_p-\lambda_{p+1}$,
$$
                     \sum_{p=2}^r\Delta_p\ge C-ms_* .              \tag{4}
$$

Near the top, a single gap suffices. We multiply on the entire input to account for its character, so we must keep the resulting weight at the last $m-3$ positions small. Further down, many pairs can move simultaneously. We can ignore the input character, but must distribute the correction for the output character among several heights. We also count ambiguity after reducing the step size.

Throughout put
$$
                q_n=31(n-1)-36,\quad E=2q_n,\quad
                D_0=(n-3)E<62 n^2,\quad J=2^{32}.
$$
For a block of even length $\ell$ in Chains §3 with $b'=\ell-2\ge6$, the number of admissible walks is at least
$$
             W=\frac{(2J+1)^{b'}}{b'(Jb'+1)}\ge J^{b'-1}.
$$
In this formula the walks can use any positive integer spacing. The choices correspond to increments $0,\ldots,2J$ in units of that spacing. The count follows from the coefficient and cyclic rotation argument of Chains §3 and $2^{b'}\ge b'(b'+1)$.

## 2. A gap near the top

Suppose the gaps with $2\le p\le\min(r,1000Z)$ sum to at least $C/4$. Fix one such $p$ with $\Delta_p\ge C/(4000Z)$. Set aside three small positions, using $r'=r+3,\ m'=m-3$, so $r'\ge p+2$. Apply Graph §5 at **all** $n$ positions. This gives
$$
        K_{\lambda+(D_0^p),\,\alpha+\gamma_1}
                         \ge |G_0| K^{\chi_0}_{\lambda,\alpha}.        \tag{5}
$$
Choose all the auxiliary index sets $T_j$ in Graph §3 inside the first $r'$ positions. There are at least $r'-4\ge p-2$ available indices for each. Since $\gamma_1=q_n\sum_{j=4}^n\eta_j$ in that formula, each of the last $m'$ entries increases by exactly $q_n$. These entries are at most $\widetilde s=s_*+q_n\le32n$. Unlike the restricted version of (5) in Chains §5, this accounts also for permutations of the small entries. No input character remains to be imposed on the enlarged patterns.

Use the proof of Chains §§2–5 with the single selected gap at $p$, $k=Q=1$, $\ell=2\lfloor m'/2\rfloor$ and
$$
             D=\ell J(\widetilde s+1),\qquad H_0=2D_0+D\le2^{40}n^2 .
$$
The two equal rectangular corrections remove the input addition and provide a subtraction for the final output projection. In the interval count we can use the original gap since enlargement has only increased it. The number $N_0$ of disjoint intervals of width $H_0$ satisfies
$$
  N_0H_0\ge\Delta_p-m'\widetilde s-H_0
             \ge 2^{100} n^2 Z^2,\qquad
  N_0\ge 2^{60} Z^2.
$$
Indeed $2^{113}/4000>2^{101}$ and the two losses total less than $2^{41} n^2$. In the notation of Chains §1,
$$
        B_0\le r'p\le 2000mZ,\qquad
        t=\lfloor 2B_0/N_0\rfloor\le m/(100Z),\qquad
        (1+B_0H_0)^t\le 2^{m/100}.
$$
Here $1+B_0H_0\le X$ by $n\le X^{1/6}$ and $Z\ge40000$. The prefix condition there holds since $p H_0\le C$ and $\gamma_1$ is nonnegative. The compressed top is $\lambda-(D_0^p)$, the input weight has lost at most $p H_0$ in any prefix from its enlarged value, and the output subtraction is nonnegative and bounded by $D_0$ in each coordinate. Thus the dominance and projection steps of Chains §4 apply with the original $\beta$.

Combining (5) with the count of Chains gives
$$
 \frac{K^\chi_{\lambda,\beta}}{K^{\chi_0}_{\lambda,\alpha}}
      \ \ge\
        \frac{|G_0|}{|G|}\frac{J^{m-7}}{2\binom{r'}p\, 2^{m/100}}
      \ \ge\ 2^m .
$$
Indeed $\ell-3\ge m-7$ and $2\binom{r'}p\le2^{2m}$. This proves (3) in the first case.

## 3. The correction at more than one height

Choose heights $2\le p_j\le n-2$ for $4\le j\le n$, with repetitions allowed. Put
$$
                     \kappa=\sum_{j=4}^n(E^{p_j}).
$$
For a nonnegative column weight $\gamma$ of total $|\kappa|$ with $\max_i\gamma_i\le D_0$, depending only on the choices of minors, we have
$$
        K^\chi_{\lambda,\beta}\ \ge\
                  |G|^{-1}K_{\lambda-\kappa,\,\beta-\gamma}            \tag{6}
$$
provided $\lambda-\kappa$ is a partition.

Indeed in Graph §3 use the height $p_j$ for the two minors in each entry of $Y_j$, so $|T_j|=p_j-2$. Each $Y_j$ occurs with degree $q_n$, giving a product of $E$ minors of that height. All resulting polynomials are row highest of type $\kappa$ and have the common weight $\gamma=q_n\sum_j\eta_j$. At the Vandermonde specialization use the whole list of $n$ powers starting at zero for each column. At every $j$ the first $p_j$ powers give the very same fractional linear transformation as in Graph §3, even after permuting the columns. The matrix of translates retains full rank. The character projection argument in Graph §4 now gives (6).

## 4. Many available rows

Suppose §2 does not apply. By (4) the gaps with $1000Z<p\le r$ sum to at least $C/2$. We can now ignore the input character and work with all the patterns of weight $\alpha$. Fix a most frequent meeting partition $\mu=\rho^r$. There are at most $(1+ms_*)^r\le X^r$ possibilities, by recording $\lambda_i-\mu_i$ for $1\le i\le r$. All intervals chosen below will work for this common $\mu$.

Split the indicated indices into ranges $(Y,2Y]$ with $Y=2^i1000Z$, $i\ge0$. There are at most $Z$ ranges by $r\le n\le X^{1/6}$. Choose one range, truncated at $r$, with
$$
       \sum_{p\in\mathcal P}\Delta_p\ge C/(2Z),\qquad
           \mathcal P=\{p:Y<p\le\min(r,2Y)\}.
$$
For a walk at any of these gaps use
$$
 \begin{gathered}
 k=\lfloor Y/500\rfloor,\qquad \ell=200,\qquad Q=\lfloor m/200\rfloor-k+1,\\
 e=1+\lfloor s_*/k\rfloor,\qquad L=2Je,\qquad D=Q\ell L/2 .
 \end{gathered}
$$
In particular $k\ge Y/1000\ge Z$, $2k<Y$, $k\le.0022m$ and $Q\ge m/400$ since $Y<r\le1.1m$. We have $(Q+k-1)\ell\le m$. The spacing $e$ gives
$$
               YD\le 2^{43} n^2,\qquad D+nE\le 2^{44}n^2,           \tag{7}
$$
because $D\le mJ(1+m/k)\le2m^2J/k$. This estimate will allow even a narrow gap in the selected range to accommodate the walk.

### Selecting intervals

In the integer gaps $(\lambda_{p+1},\mu_p)$ for $p\in\mathcal P$, ignoring empty ones, split the available integers in each gap into two consecutive halves differing in length by at most one. In one half fit as many disjoint intervals of $D$ consecutive integers as possible, in the other do the same for length $E$. All intervals are disjoint, even across heights. For width $w=D,E$ the total number of intervals in its family satisfies
$$
       N_w w\ge C/(4Z)-ms_* - 2Y(w+2)\ge C/(8Z) .                   \tag{8}
$$
For the first inequality use $\sum_{i\le r}(\lambda_i-\mu_i)\le ms_*$. For the second use (1), (7) and $YE\le62n^2$. In particular $N_E\ge n$.

Choose one walk interval uniformly from its family and $n-3$ different graph intervals uniformly without replacement from theirs, independently. For any fixed pattern, the expected number of entries at levels $1,\ldots,r$ in their union is at most
$$
          2rY\left(N_D^{-1}+(n-3)N_E^{-1}\right)
                \le16rY Z(D+nE)/C .
$$
Only the first $\lfloor2Y\rfloor$ entries at a level can contribute, by interlacing with $\lambda$. Thus there is a single choice with at least half the retained patterns having at most
$$
         t=\lfloor32rY Z(D+nE)/C\rfloor\ \le\ mk/(100Z)              \tag{9}
$$
such entries. This follows by averaging the number of incidences over patterns and applying Markov's inequality. The last bound follows from (1), (7), $r\le1.1m$ and $Y\le1000k$.

Fix these intervals, these patterns and the heights. Denote the walk height by $p$ and the graph heights, in some fixed order, by $p_4,\ldots,p_n$. Use $\kappa,\gamma$ of §3 at the latter heights. We have $2\le p_j\le r\le n-2$. At each selected gap, the total width of the intervals there is strictly less than $\mu_j-\lambda_{j+1}$, using $j$ for the gap index. In particular $\lambda-\kappa$ is a partition.

### Changing the lower levels

Record all the entries at levels $1,\ldots,r$ in the union, recording position and value, with blanks to pad to length $t$. There are at most
$$
                     (1+r^2(D+nE))^t\le X^t
$$
records, since the value is specified by its index within the union. Fix a most frequent record. For an interval $I=\{u+1,\ldots,u+w\}$ let
$$
       g_I(x)=\min(w,\max(0,x-u)),\qquad g(x)=\sum_I g_I(x).
$$
Compress every entry $x$ at these levels to $x-g(x)$. Both $g$ and $x-g(x)$ are weakly increasing and vanish at zero by disjointness. Hence the removed and retained arrays interlace. At level $r$ exactly $\kappa+(D^p)$ has been removed by our choice inside the gaps. Each step weight in the removed array lies in $[0,D+(n-3)E]$ since the size increase of an interlacing pair is at most the largest entry. Fix these removed step weights at cost at most $(1+D+nE)^r\le X^r$.

Add $D$ to the first $\min(i,p-2k)$ entries at each lower level $i$. This adds a fixed interlacing pattern. The new meeting partition is
$$
                   \mu-\kappa-D\sum_{i=p-2k+1}^p\mathbf e_i .
$$
We recover all original lower entries by undoing the addition, restoring the record, and inverting $x-g(x)$ elsewhere. Indeed this function increases by one at every positive integer outside the union of intervals, so it is injective there and at zero.

### Upper levels and the number of possible histories

At all levels from $n$ down through $r$ subtract $\kappa$. Apply the walks of Chains §3 in $k$ pairs ending at row $p$, with the parameters in this section. For clarity, number pairs from the bottom and use intervals of $\ell$ steps. Pair $u$ is active in intervals $u,\ldots,u+Q-1$. In each active block, the extra reductions on the pair have increments
$$
                    (0,L),\quad (x_i,L-x_i)\ (1\le i\le198),
                           \quad (L,0)
$$
in order, with $x_i$ multiples of $e$ between $0$ and $L$. The partial sums of the $L-2x_i$ are nonnegative and the final sum is zero. This gives at least $W\ge J^{197}$ independent choices per block. An inactive pair has zero increments. Each pair finishes with extra reductions $(D,D)$.

Inside a pair the upper row's new extra reduction is at most the lower row's previous one by the partial sums. For adjacent pairs the lower pair starts one block earlier, so its upper row's previous reduction is always at least the new reduction of the lower row of the pair above it, as in Chains §3. At every selected boundary $j$, the original diagonal difference is at least $\mu_j-\lambda_{j+1}$. This covers the drop $\kappa_j-\kappa_{j+1}$ and also $D$ when $j=p$. At unselected boundaries the two entries of $\kappa$ agree. Thus all diagonal inequalities hold, including between the last pair and row $p+1$. Reductions never decrease when descending a row. Nonnegativity follows from the meeting partition and the unchanged rows below $r$. The new lower and upper levels coincide at $r$.

In recovering an input pattern, its top is given. At a downward step the former decrements on the $2k$ paired rows are determined modulo $e$ by the new decrements. All other former decrements are known exactly. The old step has total at most $s_*$ including any entry disappearing at this step, by the last $m$ entries of $\alpha$. Thus after taking least nonnegative residues there are at most
$$
              \binom{2k+\lfloor s_*/e\rfloor}{2k}
                    \le\binom{3k}k\le 2^{3k}
$$
possible lists of decrements. Indeed each further multiple of $e$ uses $e$ of the total and $\lfloor s_*/e\rfloor<k$. Each such list determines the previous increments of all walks by subtraction. Across the $m$ steps, for a fixed output there are at most $2^{3km}$ choices of original pattern and walks together. This is the only loss for ambiguity once the lower record is fixed.

In fact there are at most $2^{k-1}$ choices per step. The extra increments on each pair sum to the known number $0$ or $L$. Thus its two former decrements have a known sum. After the residues are removed let this pair have $u$ units of $e$ left to distribute. There are at most $u+1\le 2^u$ possibilities and $\sum u\le k-1$ over the pairs. We keep the coarser bound for (3).

### Dominance and conclusion

The output patterns constructed so far have common top $\lambda-\kappa$ and weight $\alpha'$, by the fixed lower step weights and the total $L$ added per active pair at each upper step. We have
$$
           \alpha'_i\le\alpha_i+\max(D,kL),\qquad
              \max(D,kL)+D_0\le2^{45} n^2<C .
$$
The first bound follows below from the fixed addition and above from the active pairs. For the second use (7) and $kL\le2J(k+s_*)$. Put $\beta'=\beta-\gamma$ with $\gamma$ of (6). It is nonnegative by (2) at $n-1$, and its total is $|\lambda-\kappa|$. The sums of the smallest $n-j$ entries can increase from $\alpha$ to $\alpha'$ by at most $(n-j)\max(D,kL)$ and decrease from $\beta$ to $\beta'$ by at most $(n-j)D_0$. Hence (2) gives dominance of $\alpha'$ over $\beta'$ after sorting.

Two-coordinate strings as in Chains §4 now give $K_{\lambda-\kappa,\beta'}\ge K_{\lambda-\kappa,\alpha'}$. Applying (6), and collecting the costs of fixing $\mu$, the intervals, the lower record and the removed step weights, and counting histories, gives
$$
 K^\chi_{\lambda,\beta}\ge
   \frac{J^{197kQ}}{2^{1+3km} X^{t+2r}|G|}\ K_{\lambda,\alpha}.
$$
The numerator has base-two logarithm at least $32\cdot197km/400>15km$. Also $Zt\le mk/100$, $2Zr\le2.2km$ and $\log_2 |G|\le n\log_2 n\le.35km$ by (1) and $k\ge Z$. This proves (3) since $K_{\lambda,\alpha}\ge K^{\chi_0}_{\lambda,\alpha}$. $\square$
