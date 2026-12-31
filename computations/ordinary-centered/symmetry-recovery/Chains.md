# An explicit gain with several pairs of rows

Research draft of 31 December 2026, developed with OpenAI Codex. Work over the complex numbers. Use the notation and the quadratic correction in [Graph.md](Graph.md). This weight comparison assumes a prefix margin on the input. The [application](Proof.md) controls the rank after including every old occurrence of a new degree. Independent review and formal verification are pending.

## 1. Finite criterion

Let $n=m+r$, $m\ge4$, $r\ge2$, and let $\alpha,\beta$ be nonnegative integer lists of length $n$ with the same total. Suppose $K_{\lambda,\alpha}>0$ and at least $m$ entries of $\alpha$ are at most a nonnegative integer $s$. Put
$$
 \delta=\min_{1\le j<n}\sum_{i=1}^j (\alpha_i^\downarrow-\beta_i^\downarrow),
$$
using decreasing rearrangement. Let $G\le S_n$ preserve $\beta$ and let $\chi$ be a linear character.

Take $D_0=2(31(n-1)-36)(n-3)$ from Graph §1. Choose integers $k,Q,J\ge1$ and an even integer $\ell\ge4$ with $(Q+k-1)\ell\le m$. Choose a nonempty set $\mathcal P\subseteq\{2k,\ldots,r\}$ and put $P=\max\mathcal P$. Define
$$
 \begin{aligned}
 b&=\ell-2,& L&=2J(s+1),& D&=Q\ell L/2,& H&=D_0+D,\\
 N&=\sum_{p\in\mathcal P}\max\big(0,\lfloor(\lambda_p-\lambda_{p+1}-ms-1)/H\rfloor\big),&&&&\\
 B&=\sum_{i=1}^r\min(i,P), &
 C_t&=\sum_{u=0}^{\min(t,B)}\binom Bu H^u,&
 W&=\frac{(2J+1)^b}{b(Jb+1)}.
 \end{aligned}
$$

**Finite lemma.** If $\delta\ge PH$ and an integer $t\ge0$ satisfies $N(t+1)\ge2B$, then for some $p\in\mathcal P$,
$$
 \frac{K^\chi_{\lambda,\beta}}{K_{\lambda,\alpha}}
 \ \ge\ \frac{W^{kQ}}{2\binom rp C_t |G|}. \tag{1}
$$
One can replace $\binom rp$ by its maximum over $\mathcal P$ to remove the dependence on $p$. This is a finite inequality at any eligible rank. When $N>0$ the convenient choice $t=\lfloor2B/N\rfloor$ always works. We have $C_t\le(1+BH)^t$ by encoding the recorded entries in order, with blank symbols to pad shorter lists.

## 2. Compressing the lower pattern

Rearrange $\alpha$ with the $m$ chosen entries last. Realize its multiplicity as the number of interlacing chains $\rho^i$ of length at most $i$ with top $\rho^n=\lambda$ and $|\rho^i|-|\rho^{i-1}|=\alpha_i$, by repeated one-letter branching. Pad partitions by zeros. Write $\mu=\rho^r$. Then $\mu_p\ge\lambda_p-ms$ and $\mu_{p+1}\le\lambda_{p+1}$, since only $ms$ boxes at most have been removed.

For each $p\in\mathcal P$ fit consecutive disjoint integer intervals of $H$ entries each inside
$$
 (\lambda_{p+1},\lambda_p-ms).
$$
The intervals from the different gaps are disjoint, giving $N$ in all. Each chain at levels $1,\ldots,r$ has at most $B$ entries that can lie in any such interval, since entries in positions beyond $P$ are at most $\lambda_{P+1}$. Counting incidences, some interval $\{c+1,\ldots,c+H\}$ has at least half the chains meeting it in at most $t$ entries. Fix this interval and its index $p$. Retain those chains. Record the positions and values of all their entries in the interval and fix one record, keeping at least a fraction $1/C_t$.

At each lower level replace an entry $x$ by $x-g(x)$, where
$$
 g(x)=\min(H,\max(0,x-c)).
$$
Both $g(x)$ and $x-g(x)$ are weakly increasing nonnegative functions on nonnegative integers and vanish at zero. Thus both the removed and the retained arrays interlace. The removed pattern has level $r$ equal to $(H^p)$, since no entry there lies in the interval. In particular its successive step sizes are nonnegative and sum to $pH$.

For $i\le r$ count the entries strictly larger than $c+H$ at level $i$. The counts increase by zero or one and end at $p$ by interlacing. Fix the subset $S$ of levels of increase, at cost at most $\binom rp$. This fixes the removed step sizes because the record fixes all other nonzero contributions to $g$. Take any fixed $S'\subseteq S$ of size $p-2k$. Add $D$ to the first $|S'\cap[1,i]|$ entries at each lower level $i$. This adds an interlacing pattern of weight $D$ on $S'$ and top $(D^{p-2k})$. The resulting intermediate partition is
$$
 \mu'=\mu-(D_0^p)-D\sum_{j=p-2k+1}^p\mathbf e_j.
$$
The lower chain can be recovered uniquely. Undo the fixed addition, restore the recorded entries, and invert $x-g(x)$ elsewhere by leaving values at most $c$ alone and adding $H$ to larger values.

## 3. Staggering pairs of rows

In the upper levels $n$ down to $r$, subtract $(D_0^p)$ everywhere. Group the last $2k$ rows of these first $p$ rows into consecutive pairs. In each pair, subtract additional cumulative amounts $A,B'$ from its upper and lower row respectively, initially zero. The notation $B'$ is unrelated to the count $B$ in §1.

One active block for a pair has $\ell$ downward steps.

* The first increment is $(0,L)$.
* For the $b$ interior steps choose increments $(x,L-x)$, where $x\in\{0,s+1,2(s+1),\ldots,L\}$. Require $\sum x=bL/2$ and every partial sum of $L-2x$ to be nonnegative.
* The final increment is $(L,0)$.

This block adds $E=\ell L/2$ to each of $A,B'$. It keeps the new $A$ at most the previous $B'$ on each step, assuming they started equal. Indeed the lead before each interior step is at least $L$ and that before the final step is exactly $L$.

There are at least $W$ choices per block. With $c_i$ the coefficients of $(1+z+\cdots+z^{2J})^{b/2}$, the number satisfying the total constraint is $\sum_i c_i^2\ge(2J+1)^b/(Jb+1)$ by symmetry and Cauchy–Schwarz. Cutting a zero-sum list of differences after a minimum partial sum gives a nonnegative walk. Each cyclic orbit contains at most $b$ lists, proving the bound, including periodic orbits.

Use $Q+k-1$ consecutive time intervals, each of length $\ell$. Number the pairs **from the bottom** by $u=1,\ldots,k$. Pair $u$ is active in intervals $u$ through $u+Q-1$, inclusive. Each active interval uses an independent block. Elsewhere all increments for that pair are zero, including any leftover steps.

At the start of an interval in which an upper pair is active, the pair immediately below has completed at least one more block than the upper pair. Thus the previous reduction of the first row of the lower pair is always at least the new reduction of the second row of the upper pair throughout that interval. When the upper pair is inactive before starting it has zero extra reduction, and when finished the lower pair is already finished. This proves the diagonal interlacing inequalities between pairs. Inside pairs the lead argument above proves them. Above the pairs the extra reduction is zero. Between rows $p,p+1$ the original diagonal difference is at least $\lambda_p-\lambda_{p+1}-ms>H$ since the chosen interval exists. No reduction exceeds $H$, so nonnegativity and the remaining diagonal inequalities follow. Along each row the reductions never decrease downwards. All pairs end at $A=B'=QE=D$, giving exactly $\mu'$ at the meeting level.

In each upper step the former row decrements lie in $[0,s]$. The extra increments are multiples of $s+1$, so the former decrements are recovered as residues. The top is known, and the differences of decrements recover every choice. Together with §2 this yields a joint injection of the retained patterns and all block choices.

## 4. Passing to the output weight

The new top is $\lambda'=\lambda-(D_0^p)$. Every output chain has the same weight $\alpha'$ because the lower record and $S,S'$ are fixed and an upper step adds $L$ per active pair. In §2 the total removed weight was $pH$ and all subsequent changes to the weight were additions. Thus the sum of the largest $j$ entries of $\alpha'$ is at least the corresponding sum for $\alpha$ minus $pH$ for every $j$.

Take $\gamma$ from [Graph.md](Graph.md) at the chosen $p$ and put $\beta'=\beta-\gamma$. The margin at $n-1$ gives $\min\beta_i\ge\delta\ge D_0$, so $\beta'$ is nonnegative. Since $\gamma\ge0$, the largest-$j$ sums of $\beta'$ never exceed those of $\beta$. The totals of $\alpha'$ and $\beta'$ agree, each having dropped by $pD_0$. Hence $\alpha'$ dominates $\beta'$ after sorting by the margin $\delta\ge PH$.

A one-unit transfer from a larger entry to a smaller one towards balance does not lower the weight multiplicity, by the two-coordinate $\mathfrak{sl}_2$ strings. Such transfers and permutations go from $\alpha'$ to $\beta'$ by dominance. Thus $K_{\lambda',\beta'}\ge K_{\lambda',\alpha'}$. The injection in §§2–3 and (1) of Graph.md prove (1) here.

## 5. A version that recovers the old symmetry

Suppose a subgroup $G_0$ acts on just the first $r$ positions, preserving $\alpha$, with character $\chi_0$. The $m$ small entries are in the last $m$ positions. Fix a **single** index $p\in[2k,r]$ in advance and assume $r\ge5$ and $p\le r-2$. Put
$$
    D_1=2(31(r-1)-36)(r-3),\qquad H=D_0+D_1+D .
$$
Use this new $H$ throughout §1, with $\mathcal P=\{p\}$. All the size tests still refer to the original $\lambda,\alpha,\beta$. Then
$$
 K^\chi_{\lambda,\beta}
    \ \ge\ \frac{|G_0|\,W^{kQ}}{2\binom rp C_t |G|}
                        K^{\chi_0}_{\lambda,\alpha}.                \tag{2}
$$

Indeed [the input multiplication](Graph.md) in §5 gives
$$
  K_{\lambda+(D_1^p),\,\alpha+\gamma_1}
                    \ge |G_0|K^{\chi_0}_{\lambda,\alpha}
$$
with $\gamma_1$ nonnegative, supported on the first $r$ columns. The last $m$ entries stay small. When the right side is zero there is nothing to prove. Apply §§2–3 to these enlarged data using $D_0+D_1$ as the initial rectangular subtraction. The gap at $p$ has only increased, so one may still use the original $N$ intervals. The resulting top is exactly $\lambda-(D_0^p)$ and the weight loss from the enlarged data is $p(D_0+D_1)$. Since $\alpha+\gamma_1$ has every sorted prefix at least the corresponding one for $\alpha$, the original $\delta\ge pH$ gives the dominance in §4. Use the original $D_0$ and $\gamma$ for the **output** character projection there. This proves (2). Fixing $p$ before the input multiplication ensures all the patterns being counted have a common enlarged top and weight.

## 6. A uniform estimate

Use a real parameter $X\ge 2^{40000}$ and assume
$$
 \begin{gathered}
    m\ge100000,\qquad r\ge2,\qquad n=m+r\le 2.1m,\qquad n\le X^{.121},
                  \qquad 0\le s\le n,\\
    v=\max\alpha_i\ge\sqrt X/2,\qquad
    \lambda_2\ge X^{.375},\qquad \delta\ge v/(20n).
 \end{gathered}                                                     \tag{3}
$$
Arrange the $m$ chosen small entries of $\alpha$ last. Let $G_0$ be a subgroup acting on just the first $r$ positions and preserving $\alpha$, and $G$ a subgroup preserving $\beta$. Suppose
$$
                     |G|/|G_0|\le n^{1.001m}.
$$
For any linear characters as above,
$$
                    K^\chi_{\lambda,\beta}
                         \ge X^{m/200}K^{\chi_0}_{\lambda,\alpha}.    \tag{4}
$$

To prove this put $\Delta_j=\lambda_j-\lambda_{j+1}$. Since $K_{\lambda,\alpha}>0$, removing the last $m$ letters gives $\sum_{i>r}\lambda_i\le ms$. In particular $\sum_{j=2}^r\Delta_j\ge X^{.375}-ms$. For each of the two choices of $\mathcal P,H$ below we have
$$
                NH\ge\sum_{p\in\mathcal P}\Delta_p-
                              |\mathcal P|(ms+H).                    \tag{5}
$$
This holds by integer rounding even at gaps too small for a full interval. Take $t=\lfloor2B/N\rfloor$. Throughout, $s+1\le2X^{.121}$, $ms\le X^{.242}$ and $\delta\ge X^{.379}/40$. For every block used below $b\ge6$, so $W\ge J^{b-1}$ since $2^b\ge b(b+1)$.

### A gap near the top

Suppose $\sum_{j=2}^{\min(79,r)}\Delta_j\ge X^{.375}/4$. Choose one $p$ in this sum with $\Delta_p\ge X^{.375}/320$. Set aside three of the small positions and count them with the first $r$ positions, using
$$
     r'=r+3,\quad m'=m-3,\quad k=Q=1,\quad
     \ell=2\lfloor m'/2\rfloor,\qquad J=\lceil X^{.130}\rceil .
$$
Here $r'\ge5$, $p\le r'-2$. Use (2) at this $r',m'$ so that $G_0$ still acts only on the first $r'$ positions. In particular it fixes the three positions just set aside. With $D_1$ at $r'$ we have
$$
 H\le124X^{.242}+4X^{.372}\le5X^{.372},\quad
       NH\ge X^{.375}/400,\quad
 B\le79r'\le90m,\quad pH\le395X^{.372}\le\delta .
$$
These are (5) with $m'$ and the definitions. Thus $t\le360000m X^{-.003}\le.001m$. Since $1+BH\le X$, the record cost $C_t$ is at most $X^{.001m}$. The exponent of $X$ in the numerator $W$ is at least $.130(m-7)$. In the denominator after accounting for $G_0$ it is at most
$$
            .001m+.121\cdot1.001m+.0001m ,
$$
where $2\binom{r'}p\le 2^{r'+1}\le X^{.0001m}$. This leaves at least $m/200$ as required.

### Many rows are available

Otherwise take $\mathcal P=\{80,\ldots,r\}$, whose gaps sum to at least $X^{.375}/2$. This set is nonempty. Forget the input symmetry and use (1). Take
$$
           k=40,\quad\ell=200,\quad Q=\lfloor m/200\rfloor-39,\qquad
                   J=\lceil X^{.008}\rceil .
$$
This gives
$$
  H\le62X^{.242}+4X^{.250}\le5X^{.250},\quad
  r(ms+H)\le X^{.363}+5X^{.371},\quad NH\ge X^{.375}/4 .
$$
Also $PH\le5X^{.371}\le\delta$ and $B\le r^2$. Hence $t\le40r^2 X^{-.125}\le44m X^{-.004}\le.001m$. Once again $1+BH\le X$ and $C_t\le X^{.001m}$. Now $|G|\le n!\le X^{.2541m}$ and $2\binom rp\le X^{.0001m}$. The numerator has exponent at least
$$
              40\cdot197\cdot .008(m/200-40)
                             =.3152m-2521.6 .
$$
After subtracting $.2552m$ this leaves at least $m/200$ by $m\ge100000$. This proves (4). $\square$

## 7. Finite checks

The script `blocks.py` tests the interlacing, weights, recovery, and intermediate record for intervals that can contain entries. It covers $p=2k$ and $p>2k$, odd and even $m$, a range of block lengths, and directions of staggered contact. The additional script `forty.py` checks the full schedule on forty pairs at $m=100000,100199,100200$ with $\ell=200$, keeping the two successive reductions at each step. The transcripts are in `blocks.txt` and `forty.txt`. These tests concern the finite transformations. The uniform estimate uses the inequalities in §6.

A concrete example of the finite lemma uses $n=6$, $m=4$, $r=p=2$, $k=Q=1$, $\ell=4$, $s=1$ and $J=1440$. Here $D_0=714$, $H=12234$. Take $u=9H=110106$ and
$$
 \lambda=(u,u),\quad \alpha=(u-2,u-2,1,1,1,1),\quad \beta=((3H)^6).
$$
We have $\delta=3H-1\ge2H$, $N=8\ge2B=6$, and can take $t=0$. With $G=S_6$ the bound (1) for either linear character is $2881/2880$ times the input multiplicity. The much larger exact output multiplicities are recorded in `nonuniform.txt`.

Run `python3 -B nonuniform.py` in this directory. It imports the two-row trace routines in `tworow.py` and checks 34 examples with the full nonconstant $\gamma$ and 388 characters, including all characters of each cyclic group generated by a full cycle. For a permutation preserving the weight, a cycle of length $d$ and common weight $w$ contributes $1+x^d+\cdots+x^{dw}$ to the binary trace polynomial. The difference of coefficients at $u$ and $u-1$ extracts the multiplicity trace for $(u,u)$ by the two-row highest-weight rule. The code obtains these coefficients by exact rational series extraction, independently of the pattern construction.

The check `recovery.py` evaluates both sides of (2) and its two intermediate character estimates using the same trace method in 27 examples at ranks 9 to 13. The old permutation group has order $(r-2)!$, with $r=5,6,7$. Both the trivial and sign characters are tested on the input and the output. The transcript is in `recovery.txt`.
