# Many labels of degree at least three in ternary products

Research draft of 29 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending, including for the earlier inputs.

## 1. Statement

Use the [ternary omission setting](../ternary-degree-growth/Proof.md#1-result-and-scope) at an ordinary adjacent failure
$$
                   [s_\lambda]h_a[h_{a+1}]>[s_\lambda]h_{a+1}[h_a].
$$
Write $b=a+1$. Pad $\lambda$ to $a$ parts and put $e_a(\lambda)=a-\max_j\#\{i:\lambda_i=j\}$. Let $F$ be any nonzero symmetric letter highest vector of this type in the kernel of $M=\operatorname{Av}_{a+1}\prod_{j=1}^a E_{uj}$, where $E_{uj}=z_u\cdot\partial_{z_j}$. A ternary bracket $[ijk]$ is the signed determinant differential in the first $a-3$ letter coordinates on the slots outside $i,j,k$. Use the signs of the omitted list followed by its increasing complement and work without projection.

For a product of $k$ such brackets the degree $d_i$ counts occurrences of label $i$ in the omitted triples. Write
$$
 \begin{aligned}
   s&=\#\{i:d_i>0\}-k, &\tau&=\#\{i:d_i\ge2\}-k,\\
   H&=\#\{i:d_i\ge3\}, &v&=\sum_i(d_i-2)_+ .
 \end{aligned}
$$
Thus $v=k-s-\tau$ and the singleton count is $s-\tau$. A product is called nonzero if it acts nontrivially on $F$.

**Theorem 1.** For every fixed $B_0$ there exists $K$ such that the following holds at the indicated failures. If
$$
                 k\ge K,\qquad e_a(\lambda)>2k
$$
and some product of order $k$ is nonzero, then a nonzero product of the **same order** has $H>B_0$.

By the [bounded-exception comparison](../reverse-growth/Theorem.md#1-statement), for each such fixed $k$ the row hypothesis holds at all sufficiently large failures. The theorem rules out the possibility that at large fixed test orders all degrees above two are confined to a bounded number of labels. The [preceding degree theorem](../ternary-degree-growth/Proof.md) supplies an arbitrarily large individual degree, possibly on a different product.

We prove the theorem by contradiction. Take a sequence with $k\to\infty$ satisfying the hypotheses but with $H\le B_0$ on **every** nonzero product of order $k$. As $e_a(\lambda)>2k$, we have $a>2k$. We compare only products of order $k$ for the same $F$. All extrema at a given index are taken over nonzero products. Pass to subsequences as needed.

## 2. Coefficients and transfers

We record the changes needed in the [simultaneous coefficient lemma](../ternary-degree-growth/Proof.md#2-a-simultaneous-coefficient-lemma). The main list consists of marked positions of bounded old degrees, allowing degree zero. Ordinary unmarked positions have arbitrary degrees, split into vectors before construction and identified afterwards. A fixed auxiliary list may have any fixed old degrees $d_i\ge0$ and marks $m_i=0,1$ with $d_i+m_i>0$. The receiver $u$ has output degree $h$ for any fixed $h\ge3$. Use $k-h$ old marks, increasing each marked degree by one.

Suppose the number of main positions at one designated degree $p_0\in\{0,1,2\}$ tends to infinity. For large enough list size prescribe any old ternary bracket polynomial at the target, full exponent $h$ at $u$ and precisely the indicated marks. When no ordinary position changes, the following zeros can be imposed simultaneously, with arbitrary auxiliary exponents of the required total.

1. At $u$ full, only main misses away from $p_0$, excluding the target itself.
2. With exponent $\epsilon=0,1$ at $u$, a full main receiver of old degree $d\ge2$ and $m<d$ main misses, none at $p_0$. If $p_0=2$, $\epsilon=1$ and $d\ge3$, one miss may be at degree two.
3. With exponent one at $u$ and no main changes.

Indeed with $D=\mathbb Cz\oplus U$, $U=\mathbb C^3$, take the coefficient argument
$$
     V=\left(\operatorname{Sym}^h D\otimes
            \bigotimes_i\operatorname{Sym}^{d_i+m_i}D\right)
                   \otimes\det_D^{-h-\sum_i m_i}.
$$
The normal polynomial in the cited lemma requires the full power at $u$ on a common line. All its zero and tangent checks in these three cases use only this power, the fixed auxiliary prescription and the weights $d,-1,\ldots,-1$ with fewer than $d$ negatives. In particular no positive ordinary derivative is requested. For a main entry of old degree zero take $X_0=D\otimes\det_D^{-1}\otimes\chi$ with fixed part $Y_0=\mathbb Cz\otimes\det_D^{-1}\otimes\chi$ as in that proof. If $p_0=0$, at a minimum with this entry nonzero there is only one common line, and the Lie maps $z\mapsto U$ act injectively on this entry. Thus the negative directions on all other degrees may be taken normal. The same finite-module argument applies with the sole bad locus given by a vanishing degree-$p_0$ list. There is no bound on the degrees obtained by identifying ordinary positions.

Use the [transfer rule](../bounded-pieri/Proof.md#7-three-disjoint-sets). At receiver $w$ take the full exponent there and exponents zero or one elsewhere of total $k$. Each coefficient gives old degree equal to output degree minus that exponent away from $w$. At $w\ne u$ the new old label $u$ has degree $h-\epsilon$ with $\epsilon=0,1$. A surviving coefficient requires some nonzero monomial of this old multidegree. After isolating the target with old product $G$, set $g=GF$, $D_0=b-k$. The remaining identity is
$$
                  \prod_{j\text{ unmarked}} E_{uj}\,g=0 .              \tag{1}
$$
There are $D_0+h-1$ donors, each of degree $D_0+d_j$ on $g$. Use them in increasing degree. A transfer is strict when its donor degree exceeds the current degree at $u$, hence is injective by factorial adjunction. At equality vanishing implies vanishing of the reverse.

## 3. If the maximum of $\tau$ tends to minus infinity

First suppose along a subsequence the largest $\tau$ tends to $-\infty$. At each order maximize $\tau$. Among the maximizers, if any have $s\le-1$ choose the largest such $s$. Otherwise choose the least $s\ge0$. Finally minimize $W=\sum_i d_i^2$. Pass to a subsequence with the same support rule.

Only boundedly many degrees exceed two. After passing to a subsequence, exactly $p$ of the sorted degrees diverge and the others are uniformly bounded. Call those $p$ positions centers and leave them unmarked. In the negative support case $p\ge2$, since $v=k-s-\tau$ exceeds $k$ by an unbounded amount and each degree is at most $k$.

Use the following choices.

| Case | $h$ | Old marks outside the centers |
| --- | ---: | --- |
| $s\le-1$ | $p+1$ | All positive positions and $-s-1$ arbitrary zeros |
| $s\ge0$, $p\ge1$ | $p+2$ | All repeats and $-\tau-2$ singletons |
| $s\ge0$, $p=0$ | 3 | All repeats and $-\tau-3$ singletons |

Each row uses $k-h$ marks. Zeros are available because $a>2k$. Either the number of marked zeros tends to infinity or it is bounded after a subsequence, in which case the number of marked singletons tends to infinity. Use the corresponding $p_0=0$ or $1$ in Section 2, with every marked position on the main list.

All originally repeated labels other than a possible receiver remain repeated. Every receiver outside the repeated positions and $u$ raises $\tau$, since $u$ enters with degree at least two. Any missed singleton mark also raises $\tau$. The remaining terms still maximize $\tau$. In the negative support case, missing $\eta$ marked zeros gives $s'=s+\eta\le-1$, excluded unless $\eta=0$. In the other cases newly marking any singleton donor would decrease $s$ among the $\tau$ maximizers, all of which have nonnegative $s$. Thus all singleton and zero exponents are as prescribed.

A center of degree $d$ receiving would require at least $d-h$ misses among the marked repeats. All but boundedly many of these create new labels of degree three, impossible. At any bounded repeated receiver or at $u$, a mark at any center decreases $W$ by an unbounded amount. The other gains are bounded because the number of misses is bounded by the receiver degree plus $p+1$, and all noncenter degrees and $h$ are bounded. Thus there are no center marks.

At $u$ only the target remains. At any surviving repeated receiver of bounded degree $d$ there are exactly $d-h+\epsilon<d$ main misses, all on repeated labels. The second zero condition of Section 2 applies.

In the first row (1) uses $D_0$ zeros and then $p$ centers. In the second it uses $D_0-1-s$ zeros, $s+2$ singletons and $p$ centers. All steps are strict, since $p$ is fixed and the center degrees diverge. In the third it uses $D_0-1-s$ zeros then $s+3$ singletons with equality only at the last step. Vary the singleton donors using the arbitrarily many marked singletons. As in the [singleton transfer argument](../ternary-degree-growth/Proof.md#4-the-remaining-transfers), reversing the two possible last steps, commuting and cancelling the strict steps gives $\det^{D_0+1}$ on all singleton positions. Moving a singleton incidence to another used label either increases $\tau$ or keeps it maximal and decreases $s$. Hence every such move vanishes. The [determinant compression estimate](../singleton-blocks/Proof.md#7-when-all-the-fixed-factors-are-balanced) gives $D_0+1\le D_0-1-s$, a contradiction.

## 4. Choosing large degrees above a fixed lower bound

We may now assume the maximum of $\tau$ is bounded below. Fix an integer $B\ge4$ with this maximum at least $-B$ throughout the sequence. Consider only products with $\tau\ge-B$.

First we verify that $v$ is unbounded on these products along a subsequence. Otherwise all their degrees are uniformly bounded. If the maximum $\tau$ is at least $-4$ infinitely often, the [degree-growth theorem](../ternary-degree-growth/Proof.md#1-result-and-scope) contradicts the bound by its first selection rule. If the maximum is below $-4$, take that maximum, then minimize $s$, then maximize $H$. Here $\tau$ lies in a fixed finite range, so $s=k-v-\tau\to\infty$. Mark all repeated positions and $-\tau-3$ singletons, taking $h=3$. Use the singletons as auxiliaries with $p_0=2$. The repeated positions contain $k+\tau-H$ twos. Maximal $\tau$ forces a repeated receiver or $u$ and prevents any singleton miss. Minimal $s$ then prevents new singleton marks. At a repeated receiver of degree $d$, the $d-3+\epsilon$ misses include at most $\epsilon$ twos by maximal $H$, with a miss at two requiring $d\ge3$. This follows by counting the lost receiver if $d\ge3$ and the new label of degree three if $\epsilon=0$. Section 2 and the third-row singleton argument of Section 3 apply. This proves the assertion.

Choose the largest $p\ge1$ for which some sequence of products in this range, on a subsequence of the given indices, has $p$ simultaneously divergent degrees. This maximum exists by $H\le B_0$. Call the corresponding labels $C$, the centers. Put
$$
 v_o=\sum_{i\notin C}(d_i-2)_+,\qquad H_o=\#\{i\notin C:d_i\ge3\},\qquad
 \Phi=v_o+\min(0,\tau+2)+\min(0,s+1).
$$
There is a common eventual bound on $v_o$ over sequences realizing $p$ at this **fixed** lower bound. Otherwise one could select successively later indices with the $p$ largest degrees and $v_o$ all tending to infinity. Since at most $B_0$ labels contribute to $v_o$, the next largest degree would diverge as well.

Maximize the eventual integer $\Phi$ attainable on such sequences, then $H_o$, then $\tau$. The first two choices are bounded, using $s\ge\tau\ge-B$. For the last choice take $\tau\to\infty$ if possible, and otherwise the largest attainable constant, using diagonal selection. Pass to a subsequence making all the bounded choices constant. We use the last maximum only when $\tau$ is bounded. Any competing profiles on infinitely many indices with all $p$ centers still divergent and with $\tau'\ge-B$ would be eligible for the same selection. Thus they cannot improve the first two choices, or the last in its bounded case.

## 5. Mark choices and competing profiles

Leave all $p$ centers unmarked. Mark all other positions of degree at least three. The table specifies the rest, with $z$ the number of marked zeros. A singleton or a two called a donor is unmarked.

| Row | Case | $h$ | $z$ | Choices on singletons and twos |
| --- | --- | ---: | ---: | --- |
| 1 | $\tau\ge-1$ | $p+3$ | 0 | All singletons and $\tau+3$ twos are donors |
| 2 | $\tau\le-2,\ s\ge-1$ | $p+2$ | 0 | Mark all twos and $-\tau-2$ singletons |
| 3 | $s\le-2,\ p\ge2$ | $p+1$ | $-s-1$ | Mark all |
| 4 | $s=-2,\ p=1$ | 3 | 1 | Mark all except one singleton, or one two if no singletons exist |
| 5 | $s\le-3,\ p=1$ | 3 | $-s-2$ | Mark all |

Each row gives $k-h$ initial marks by the definitions of $s,\tau$. The number of marked twos tends to infinity, since there are $k+\tau-H$ twos and in row 1 only $\tau+3$ are donors. The numbers of marked singletons and marked zeros are bounded by constants depending on $B$. Place both in the auxiliary argument. Also place there the one positive noncenter donor in row 4 and the single singleton donor in row 2 if $s=-1$. All other donors, including the centers, are ordinary. Use the marked repeats as main labels with $p_0=2$.

Let $m,\gamma,\eta$ be the numbers of missed initial marks among repeated positions, singletons and zeros, respectively. Let $x,y,p'$ be the numbers of newly marked twos, singletons and centers. Omit the receiver from all these counts.

### 5.1. At $u$, a marked repeated receiver or a center

In these cases the repeated count gives
$$
                    \tau'=\tau+\gamma-x\ge-B .
$$
Indeed in row 1 it is at least $-3$. In the other rows only the choice of a degree-two donor in row 4 allows $x>0$, and then $\tau=-2$.

A center receiving with degree $d$ forces at least $d-h$ missed marks. Since $\gamma,\eta$ are bounded and $H\le B_0$, arbitrarily many marked twos would become threes, a contradiction. Otherwise all centers remain divergent. At $u$ or a marked repeated receiver of old degree $d$, counting positive positions, exponents and degrees gives
$$
 \begin{aligned}
     s'&=s+\eta-y,\\
     v_o'-v_o&=x+y+p'-\gamma-\eta,\\
     m&=x+y+p'-\gamma-\eta+
       \begin{cases}
        0 & (w=u),\\
        d-h+\epsilon & (w\ne u).
       \end{cases}
 \end{aligned}                                                        \tag{2}
$$
For the middle line, each missed repeated mark adds one to $v_o$, and replacing the receiver if present contributes $h-\epsilon-d$.

In row 1, $s'\ge\tau\ge-1$ and
$$
              \Phi'-\Phi=x+y+p'-\max(0,x-\tau-2).
$$
As $\tau+2\ge1$, this excludes every change on the donors. In row 2, $\tau'\le-2$ and $s'\ge-2$. Here
$$
              \Phi'-\Phi=y+p'-{\bf1}_{s'=-2}.
$$
Thus $p'=0$ and $y=0$ except for the possible single donor at $s=-1$. In rows 3–5 we have $s'\le-1$ and $\tau'\le s\le-2$ since $\gamma\le s-\tau$. Both correction terms are linear and $\Phi'-\Phi=p'$, forcing $p'=0$.

All remaining terms tie in $\Phi$, with no change on ordinary donors. At $u$ a missed main two would increase $H_o$. At a marked repeated receiver the change in $H_o$ is
$$
       \#\{\text{missed main twos}\}
             +{\bf1}_{h-\epsilon\ge3}-{\bf1}_{d\ge3}\le0 .
$$
So at most $\epsilon$ such misses occur and a miss requires $d\ge3$. Also $m\le d-1$ by (2) since $x+y\le1$ and $h\ge3$. The first two conditions of Section 2 now leave only the target.

### 5.2. Other receivers

Write $e=1$ if an unmarked two receives and zero otherwise. Let $\delta=1$ if the receiver was outside the original support, including a marked zero, and zero otherwise. Then
$$
           s'=s+\eta-y+\delta,\qquad
           \tau'=\tau+1+\gamma-e-x,\qquad
           v_o'-v_o=m+h-\epsilon-2 .                                 \tag{3}
$$
No high label is lost. In particular $H_o'\ge H_o$ and all centers remain divergent. In row 1, $\tau'\ge-2$, and in all other rows $\tau'\ge\tau$. Thus all profiles meet the same lower bound.

* In row 1, $s'\ge-1$ and $v_o$ increases by at least $p$.
* In row 2, $\tau'\ge\tau+1$ and $s'\ge-2$. The possible loss of one at the $s$ correction requires $s'=-2$. Then $\tau'\le s'\le-2$, so the $\tau$ correction gains at least one. The change in $v_o$ is nonnegative. Any tie in $\Phi,H_o$ violates the last choice of $\tau$.
* In rows 3 and 5, $\tau'\ge\tau+1$ and $s'\ge s$, with the same conclusion.
* In row 4 with a singleton donor, $\tau'\ge\tau+1$ and $s'\ge s-1$. Any decrease of $s$ forces $\tau'\le s'\le-3$, so the $\tau$ correction again compensates for the loss.
* In row 4 with a degree-two donor, $\tau=-2$, $\tau'\ge\tau$ and $s'\ge s=-2$. Equality in the three successive choices requires $m=0,\epsilon=1$, $e+x=1$ and $\eta=\delta=0$. There are no singletons. Thus the receiver must be the degree-two donor itself. Its two units and the one unit at $u$ fill the three available exponents above the prescribed marks. All main marks are exact and the centers are untouched. The third zero condition in Section 2 applies.

Consequently the target is isolated throughout.

## 6. The last donors

There are $D_0-1-s-z$ unmarked zeros. The following counts precede the $p$ center transfers, which are all strict because the center degrees diverge.

* Row 1 uses $D_0-1-s$ zeros, $s-\tau$ singletons and $\tau+3$ twos. The receiver reaches $D_0-1-\tau\le D_0$ before the twos and $D_0+2$ before the centers.
* Row 2 uses $D_0-1-s$ zeros and $s+2$ singletons, reaching $D_0+1$.
* Rows 3 and 4 use $D_0$ zeros, followed only in row 4 by a positive donor.

All these transfers are strict. Equation (1) contradicts $g\ne0$.

In row 5, write $C=\{c\}$, and let $Z$ be the full set of old zero positions. It has size $D_0-1-s\ge D_0+2$. We can mark any $-s-2$ of them, so (1) gives
$$
               E_{uc}\prod_{j\in J}E_{uj}\,g=0
                  \qquad (J\subset Z,\ |J|=D_0+1).
$$
The final center step is strict and can be cancelled. For any two distinct $i,j\in Z$ use $D_0$ other positions as common donors, all strict. At the next step either $i$ or $j$ can transfer at equal degrees with zero result. The reverse transfers also vanish. Commuting and cancelling the common transfers gives $E_{ij}g=0$. Thus $g$ carries $\det^{D_0}$ on $Z$.

Each old bracket differentiates in every slot of $Z$, intertwining the slot action there up to the inverse determinant. Hence $F$ has a constituent $\det^b$ on $Z$. By matrix Cauchy the full slot type of $F$ is $\lambda$. Interlacing forces all but at most $2(a-|Z|)=2(k+s)$ parts of $\lambda$ to equal $b$. This contradicts $e_a(\lambda)>2k$. Theorem 1 follows. $\square$

The argument uses a bounded number of centers and a bounded degree for every remaining position. It does not give a bound on the number of centers in the general case.
