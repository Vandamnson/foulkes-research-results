# Scalar positions with a total degree budget

Use the [main notation](Proof.md) and assume
$$
 \begin{gathered}
 a\to\infty,\quad q\le a,\quad 0\le e=a-q=O(\log a),\quad
 a/4\le K,\quad k=K/a=O(\log a),\quad M=O(\log a),\\
 H=a-\operatorname{median}(\nu)=o(a),\qquad
   \log a=o(T),\quad T\le(\log a)^2,\quad (1+M)T=o(H).
 \end{gathered}                                                    \tag{1}
$$
Use an integer median with the lower choice at a tie. Write $m=a-2,\ N=a-1$. A complement in width $q$ gives
$$
  \omega=(q-\nu_m,\ldots,q-\nu_1),\qquad \beta=(q,\omega).
$$
Use $m$ ordinary labels and one extra active label $y$. For ordinary permutations write $U$ for the permutation space on these $m$ labels. Take
$$
       W^-=\operatorname{sgn}^q S_\omega U^*,\qquad
       W^+=\operatorname{sgn}^q S_\beta(U^*\oplus\mathbb C y).
$$
The symbols $v,w$ count occurrences of the basis directions. Set $D_i=e+w_i$, $D_y=e+w_y$.

## 1. The comparison to prove

In the notation $U_j,V_j$ for the permutation and sum-zero representations, set
$$
       Z(K)=\dim\left(U_N\otimes\operatorname{Sym}^K U_N
                      \otimes S_\nu V_N\right)^{\mathfrak S_N}.
$$
Fix the mark given by $U_N$, leaving $m$ ordinary labels. On their permutations $V_N$ becomes the ordinary permutation space $U$, and complementation gives $S_\nu V_N\simeq W^-$. Hence $Z(K)$ is the sum over ordinary exponent histograms of total at most $K$ of the invariant dimension of $W^-$ under the product of permutation groups on the classes of equal exponents. Indeed the unused degree is exactly the marked exponent, and Frobenius reciprocity gives the sum.

For the output take ordinary exponents in $[0,28T)$ with total at most $K-2-59T$. Two additional labels will later have their own distinct exponents $29T,30T$. Let $\mathcal J$ be the sum over output histograms of the invariant dimension under their ordinary stabilizers, in the sum of the weight spaces of $W^+$ satisfying
$$
              D_y\ge0.7a,\qquad D_i\ge50T\quad(1\le i\le m).
$$
We prove that for some absolute $c>0$, eventually
$$
                    \mathcal J\ge \exp(cT\log a)\,Z(K).              \tag{2}
$$

It suffices to use a preliminary output dimension $\mathcal J_0$ with the same histograms but weight conditions
$$
           D_y\ge0.8a,\qquad \sum_i|D_i-H|\le a(1+M).              \tag{3}
$$
Indeed [the interval lemma](Bands.md) with $U_0=1+M$ costs $\exp(O((\log a)^2))$, negligible in the claimed exponent. At input
$$
                    \sum_i|e+v_i-H|\le aM                         \tag{4}
$$
by majorization of weights by $\omega$ and convexity of absolute value. In particular (3) holds whenever we add a new direction initially of weight $q$, then raise ordinary weights without decreasing any, spending at most $0.2a$ from that direction.

## 2. Many classes

Use $d=\lceil 3K/(2a)\rceil+20T=(20+o(1))T$ and suppose there are $h\ge d+2T$ distinct ordinary exponents. Apply [the many-class argument](../logarithmic-window/Small.md#2-many-exponent-classes) with the actual input total bounded by $K$. We recall the details relevant to this change. In that argument the smaller bound on the input total was not needed for the many-class branch. Here $Q=\lfloor19a/20\rfloor$ and $L=\max(1,\#\{i:\nu_i\le Q\})=O(1+M)$ since $H=o(a)$.

Peeling $\lfloor T/4\rfloor$ individual labels into unused exponents below $T$ if there are fewer than $T/2$ low classes costs at most $T^2/4$. The largest classes suffice, using $o(T)$ donors, since $h\le\sqrt{2K}+1=o(a)$. Use [the fixed initial interval](../logarithmic-window/Schedules.md#3-a-fixed-initial-interval), assigning cost $b_i i/(d-2T)$ to each high class $i\ge d$ of multiplicity $b_i$. The total is at most $K/(d-2T)=o(a)$. Other costs are zero. The [projection lemma](../logarithmic-window/Gram.md) applies by (1), and the cost conditions and terminal count hold as there. Use the exceptional placements of the many-class argument. Every output position is below $d+T<28T$ eventually. At least $T$ original classes have index at least $d+T$. Except for at most $\delta T$ of them, $\delta=10^{-3}$, these indices drop by at least $T$. The total ordinary degree is therefore at most
$$
             K+T^2/4-(1-\delta)T^2\le K-2-59T.
$$

The record count at fixed output has logarithm at most
$$
      (\delta+o(1))T\log(a/T)+O(T+\log K)
$$
as in the linked proof. The sorted-index bound there applies since $K=O(aT)$. For each fixed output and record, follow the good chains with the additional first row of length $q$, decreased by the cumulative assigned color costs. These costs obey the same detached-strip bounds, and we use terminal powers through $\lfloor Q/12\rfloor$. The monomial orbits in the detached strips recover each old stabilizer with its sign twist. The terminal gain is at least
$$
                  \exp((T/100)\log(a/T)-O(T)).
$$
For precision about weights, all the Littlewood–Richardson splittings here respect the coordinate torus. The added symmetric powers in the strips increase ordinary weights by the assigned colors, translating the colors and old weights together within the position groups. The terminal powers add nonnegative degrees on the terminal labels. The $y$-weight is $q$ minus their total and the total cost on the strips, by one-variable branching. This is precisely the weight bookkeeping of [the two-row construction](../transverse-weights/Direct.md#5-putting-the-colors-in-the-top-row). The amount lost at $y$ is at most $o(a)+Q/12<0.2a$ eventually. Thus (3) holds throughout. Joint injectivity and the record bound prove (2) with $\mathcal J_0$ for this range, since $\log(a/T)\sim\log a$.

## 3. Few classes

Suppose $h<d+2T$, so $h<23T$ eventually. We give a different construction that creates spare scalar degree even with initial total $K$.

Replace the distinct ordinary exponents by $0,\ldots,h-1$ in increasing order. Their sum $S$, counting repetitions, is at most $K$, and their stabilizer is unchanged. At a fixed list of these new exponents, split the old invariant dimension further by the orbits of weights $v$ under the exponent stabilizer. For a representative we count invariants under the joint stabilizer of exponents and weights, keeping the sign twist. This follows again by taking one component on a transitive orbit.

Let $u=1000T$. We will select $u$ labels in one joint class, leaving it nonempty. If $S>K-2-59T$, require the selected labels to have positive new exponent. In this case $S\ge a/5$ eventually, and at least $a/(115T)$ labels have positive exponent. Otherwise all ordinary labels are eligible. In either case require also
$$
            |e+v_i-H|\le\Lambda,\qquad
                       \Lambda=\lceil 10^4 T(1+M)\rceil .
$$
By (4) at most $a/(10^4T)$ labels are excluded by this last condition. There are at most $23T(2\Lambda+1)$ joint classes in the indicated range, a polylogarithmic number. Hence one of them has more than $u$ eligible labels eventually. Fix one such class by a deterministic rule and take any $u$ of its labels. Call their common value $D_*=e+v_i$. Lower their scalar exponents to zero. This gives an admissible output in both cases, since when space is needed the saving is at least $u>59T+2$.

**Distinguishing the selected labels.** Put $R=\lfloor a/(100u)\rfloor$. We have $\Lambda=o(R)$ and $H+2R=o(a)$. Among the integers in
$$
                            [H+R,H+2R)
$$
at most $aM/R$ occur as $e+v_i$, by (4). There is an empty interval $\mathcal B$ of at least $a/(\log a)^{C_1}$ consecutive integers for some absolute $C_1$ eventually. Indeed the number of occupants is $O(u(1+M))$, and splitting into one more than that many subintervals of almost equal lengths suffices. Fix such an interval deterministically before any weights change.

Use the multiplicity-one inclusion of $S_\omega U^*$ in the $y$-weight $q$ part of $S_\beta(U^*\oplus\mathbb C y)$ by branching. This preserves all ordinary weights. For **every** $u$-element subset of $\mathcal B$, assign its values in order to the selected labels in fixed order. Increase their effective degrees to those values by applying
$$
                  \prod_{i\ {\rm selected}} E_{i,y}^{D_i-D_*},
$$
where $D_i$ are the assigned values. The total increase is at most $u(2R+\Lambda)<0.03a$ eventually. During every move the receiver is below $H+2R=o(a)$ in effective degree and the donor stays above $0.97a$. Thus the map is injective on the weight space by the two-coordinate strings. It meets (3).

**Stabilizers and counting.** In the new pair of lists consisting of scalar exponents and ordinary weights, each selected label has a distinct effective degree in $\mathcal B$, and no other label has a value there. The joint stabilizer is the old one with the selected labels fixed individually. The product of operators commutes with this subgroup, so the old invariants inject into the new joint invariants. Their translates give the corresponding contribution to the invariant dimension for the output exponent histogram, including the sign twist. In particular no choice of $u$ named labels needs to be recorded.

At fixed output, record the old sorted list of distinct exponents, the chosen class by its compressed exponent and $D_*$, and the endpoints of $\mathcal B$. With that record the output pair of lists up to permutation recovers the original pair up to permutation. Indeed the interval identifies all moved labels and the assigned subset. Restore their old weight and compressed exponent and invert the compression on every label. The old marked exponent is fixed by the total $K$. Thus at fixed output and record, the contributions from distinct original pairs and distinct assigned subsets lie in independent weight orbits.

The log count of these records, including $h$, is at most
$$
                       23T\log(K+1)+O(\log a).
$$
The number of choices of the subset has logarithm at least
$$
           \log\binom{|\mathcal B|}{u}
                 \ge u\log(|\mathcal B|/u)
                 \ge (1000-o(1))T\log a .
$$
Since $\log K\sim\log a$, summation proves (2) with $\mathcal J_0$ also for this range. The two ranges may share outputs since each has an exponential surplus. Applying the interval lemma as in Section 1 finishes the proof. $\square$
