# Saving scalar degree at small cost in the complementary weights

Start with the dimension in [(P)](Positions.md). Throughout, ordinary permutations act on the scalar monomials and complementary weights together, with the sign twist of the [main proof](Proof.md). A joint orbit is specified by the multiset of pairs $(p_i,D_i)$ on the ordinary labels and the individual degrees of the $y_j$'s. It contributes the invariants of the joint stabilizer in a representative weight space. We now write $p_i$ for the current exponents.

An increase of $D_i$ by $l$ charged to $y_j$ is realized by $E_{i,y_j}^l$ in the complementary module, replacing $l$ occurrences of the donor direction. These moves commute. Each unit is injective when the current donor degree exceeds the current receiver degree, by the two-coordinate $\mathfrak{sl}_2$ strings. The shift $e$ cancels in the comparison. We make choices on a representative. If the new stabilizer is a subgroup of the old one and preserves the moves, injection of the old invariants into the new ones follows. In particular a selection can split a class of identical pairs.

The dimension comparisons below use records. For each fixed record the output orbit will recover the input orbit, including donor weights. When several outputs from one input are counted, the choices will be recovered as well. This permits summation over all joint orbits with a loss of at most the number of records.

## 1. Saving enough for the shear

We first arrange
$$
                   \sum p_i\le x-r-u/2                               \tag{6}
$$
by decreasing exponents and increasing some ordinary $D_i$'s. We spend $o(a)$ units from $y_1$ and $\exp(O((\log a)^5))$ records. The first inequalities in (P), including the implication for large exponents, persist. The deviation is now at most $a(M+2)$ and $D_{y_1}\ge0.85a$. No operation is needed where (6) already holds.

Put $v=d+r+u$. By the reduction of the main proof, $v(1+M)=o(a)$. Saving $v$ units of scalar degree suffices, since the old total is at most $x+d$. If (6) fails, the scalar total exceeds $a/6$ eventually, by $x\ge a/5$. Use only positive exponents with
$$
                            |D_i-H|\le100(1+M)p_i .
$$
The excluded positive exponents sum to at most $a/100$ by (P). Choose one parity of the eligible exponents so the total savings $p_i-\lfloor p_i/2\rfloor$ on that parity are at least $a/40$. For each eligible label of this parity that is selected, replace $p_i$ by $\lfloor p_i/2\rfloor$. On that parity this operation is reversible. Group the eligible labels of the chosen parity by their original $D_i=z$. There are $O((M+1)X_0)=O((\log a)^3)$ possible $z$'s.

We assign a distinct destination value of $D_i$ to each selected group. An occupied destination is freed by moving its other original occupants on to a higher value. The records distinguish selected labels from all others by their destination, so the operation on pairs is injective on each of the two parts with disjoint images.

### One large group

If one value $z$ permits savings at least $v$, use just that group. Take enough labels there to first reach $v$, in a fixed order by exponent, splitting one class if needed. Their original exponents sum to at most $2(v+X_0)$. Let
$$
             R=\left\lceil\max\left(2|z-H|+2,
                       \sqrt{(1+M)a/v}\right)\right\rceil .
$$
Then $R=o(a),\ 1+M=o(R)$. Use bands of integers $[H+R_j,H+2R_j)$ with $R_1=R$, successively doubling up to the last $2R_j\le a/100$. In each choose a value of smallest original occupancy. The last band has length comparable to $a$ and only $O(M+1)$ occupants by (P), so its chosen value is empty.

Move the selected labels to the first chosen value, and the original occupants of each chosen value to the next. The selected labels cost
$$
 O\left((1+M)(v+X_0)+(v+X_0)\sqrt{(1+M)a/v}\right)=o(a),
$$
using the eligibility bound and $X_0=o(v)$. In band $j$ with $N_j$ original occupants, at most $N_j/R_j$ move by $O(R_j)$. These moves cost $O(\sum N_j)=O(a(M+1)/R)=o(a)$.

### Many smaller groups

Otherwise the available savings $s_z$ at every $z$ are below $v$. Select groups independently with probability $\rho=1000v/a<1$ eventually, taking all eligible labels of the chosen parity in each selected group. The random savings have mean $\mu\ge25v$ and variance at most $v\mu$. Thus the probability of reaching $v$ exceeds $9/10$ by Chebyshev's inequality.

Use the same bands, now with $R_j=4^j,\ j\ge0$, up to the last $2R_j\le a/100$. A selected group $z$ enters the first band for which $R_j\ge8(|z-H|+1)$. This exists since all eligible values are within $O((\log a)^3)$ of $H$. At each band take as incoming groups the selected groups entering there and the groups of displaced occupants from the preceding band. Assign them different values of smallest original occupancy in this band, breaking ties in a fixed order. For each such destination, its original **unselected** occupants, if any, form one group displaced into the next band. All selected labels have already been accounted for by their own entry rule, regardless of any displacement of others at their original value. A group arriving in a band stays at its assigned destination.

The number $L_j$ of incoming groups is at most the number of selected $z$'s with entry at or before $j$. Consequently $L_j\le R_j/2,\ \mathbb E L_j=O(\rho R_j)$, by counting the integers with $8(|z-H|+1)\le R_j$. The last band has enough empty values by the same count as before and the polylogarithmic bound on the number of selected groups. Each selected label moves up by $O(1+|D_i-H|)$. Their expected total cost is at most
$$
               O\left(\rho\sum_i(1+|D_i-H|)\right)=o(a).
$$
In band $j$, at most $L_j N_j/R_j$ original occupants are displaced, since we chose the lightest values. Each moves by $O(R_j)$. The expected cost of all displacements is therefore
$$
                   O\left(\rho\sum_j R_jN_j\right)
                           =O(\rho a(M+1))=o(a).
$$
This bound needs no independence between successive assignments. Markov's inequality, for instance with ten times the expectation, gives a choice with cost $o(a)$ and savings at least $v$. Fix one such choice for each input.

### Recovery

In either case record the rule used, the parity and the list of moves of groups, each given by old value, destination and whether the scalar was halved. All destinations are distinct and have no unchanged occupants. Thus the final pair of each label determines the original pair and its move for that record. The new stabilizer refines the old one, all donor charges can be restored, and the moves are injective since all receivers end below $H+a/100$. There are at most $O((\log a)^4)$ group moves, each with $O(\log a)$ bits of data. This proves the asserted loss and (6).

## 2. The gain from unused values

In each output orbit choose $u$ labels with one common pair $(p_*,D_*)$ and $|D_*-H|\le10(M+2)$. At most $a/10$ violate this deviation bound, and there are only $O(X_0(M+2))$ eligible pairs, so this selection is possible. Leave their scalar exponents unchanged.

Put $R=\lfloor a/(100u)\rfloor$. In $[H+R,H+2R)$ there are at most $a(M+2)/R$ occupied values of $D_i$, a polylogarithmic count. Choose in a fixed way an empty interval $\mathcal B$ of integers of length at least $a/(\log a)^{C_1}$ for some absolute $C_1$. Give the selected labels any $u$ distinct values from this interval in increasing order on the chosen representative. Their total increase is at most $u(2R+10(M+2))<0.03a$ eventually. Charge it to $y_1$, using injective transfers as before. We have
$$
        D_{y_j}\ge0.8a,\qquad\sum_{\rm ordinary}|D_i-H|\le a(M+3).
$$
Record the interval and the original pair. At this polynomial record cost all the assigned values are recoverable, and the selected labels are fixed individually by the new stabilizer. The logarithm of the gain is at least
$$
             \log\binom{|\mathcal B|}{u}\ge u\log(|\mathcal B|/u)
                                       \ge (1-o(1))u\log a .
$$

## 3. Small effective degrees

Use the [interval shift](../median-deficit/Bands.md) with $c=g+2$. Here $c=o(H),\ H=o(a),\ c(M+3)=o(a)$. For clarity, choose light intervals of $c$ consecutive values in the regions $[H/4,H/2),[2H,4H),[4H,8H),\ldots$ up to the last upper endpoint at most $a/100$. In each region of length $l$ the count is at most $3c/l$ times the region count, by using disjoint intervals. The last chosen interval is empty. Add $c$ below the first left endpoint, translate the chosen intervals each to the next preserving offsets, and fix all other occupied values. This is an injection on occupied values for the recorded endpoints, even for negative initial $D_i$. The first increase brings $D_i\ge-g$ up to at least two and leaves $p_i\le D_i-2$ there by (P).

All changed labels have original distance at least $H/2$ from $H$, so there are $O(a(M+3)/H)=o(a)$ of them. For interval translations the distance moved is $O(l)$ in a region of length $l$. The total cost is
$$
                        O(ca(M+3)/H)=o(ag).
$$
Distribute every required increase as evenly as possible over the $g$ donors, giving any remainder in order from $y_1$. This rule preserves ordinary symmetry, is reversible from the endpoints and final degrees, and charges each donor at most the total divided by $g$ plus the number of changed labels, hence $o(a)$. Every step is injective. There are $O(\log a)$ endpoints, costing $\exp(O((\log a)^2))$ possible records.

For the final weights set $G=\{i\text{ ordinary}:D_i\ge100T\}$ and define
$$
 c_i(w)=\begin{cases}
      \min(X_0,D_i-\lfloor T/2\rfloor),&i\in G,\\
      \min(X_0,D_i-1),&i\notin G .
 \end{cases}
$$
Before the shift only $o(a)$ labels were below $100T$ by the deviation bound. All values at or above the first left endpoint are greater than $100T$ eventually. On $G$ the reserve for $p_i\ge28T$ follows from (P) and monotonicity of the moves, and for smaller powers it is immediate.

Let $\mathcal J$ count ordinary simultaneous invariants with coefficients in $W^+$ subject to
$$
       D_{y_j}\ge0.7a,\quad |G|\ge m/2,\quad
       0\le p_i\le c_i(w),\quad \sum p_i\le x-r-u/2 .               \tag{J}
$$
All preceding outputs are included. Since the logarithms of the record counts, including [the positions](Positions.md), sum to $o(u\log a)$, this proves
$$
                 \mathcal J\ge\exp((1-o(1))u\log a) Z_d .
$$
