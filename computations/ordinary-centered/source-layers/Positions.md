# Assigning positions when the initial interval can be short

Use the parameters and representations of the [main proof](Proof.md). Here a scalar exponent is the index of its class of labels. We assign it a new exponent, called its position, and a nonnegative integer color. At fixed auxiliary data these two numbers determine the index. We store the color in a complementary Schur module.

**Claim.** For an integer $X_0\ge30T$ of size $O(T+\log a)$, the dimension $Z_d$ is at most $\exp(O(T\log a))$ times the ordinary invariant dimension with coefficients in $W^+$ subject to
$$
 \begin{gathered}
  0\le p'_i<X_0,\qquad p'_i\le D_i+g,\qquad \sum_i p'_i\le x+d,\\
  p'_i\ge28T\ \Longrightarrow\ p'_i\le D_i-\lfloor T/2\rfloor,\\
  \sum_{\rm ordinary}|D_i-H|\le a(M+1),\qquad
                D_{y_1}\ge0.9a,\qquad D_{y_j}=a\quad(j>1).
 \end{gathered}                                                       \tag{P}
$$
The $p'_i$'s are ordinary scalar exponents. The effective degrees $D_i=e+w_i$ are evaluated at the new weight.

## 1. The projection lemma in this range

Use [simultaneous Schur projections](../logarithmic-window/Gram.md) with its $K$ replaced by $K'=2K$. Take
$$
 Q=\lfloor19a/20\rfloor,\quad L=\max(1,\#\{i:\nu_i\le Q\}),\quad
       \delta=10^{-3},\quad \alpha=\delta T/(1000\sqrt{K'}).
$$
Indeed $a/4\le K'\le a(\log a)^5,\ q\ge Q$, and $L=O(1+M)=o(T)$ by the distance of $Q$ from the median. For each scalar histogram the occupied indices belong to $0,\ldots,K'$, since $x+d\le K'$ eventually. Their number is at most $1+\sqrt{2(x+d)}$. Take the span of the coordinate covectors of each occupied class as its block. At most $L$ rows of $\omega$ exceed $q-Q$.

Use independent uniform clocks on all possible indices. Take $0=f_0<f_1<\cdots<f_J=0.9<f_{J+1}=1$, the terms from $f_1$ to $f_J$ in geometric progression of ratio $1.1$, with $\alpha/1.1<f_1\le\alpha$. Put $\gamma_s=\max(\alpha,f_s)$ through $J$. The clock batch $s$ has probability $\pi_s=f_s-f_{s-1}$. The projection lemma gives a catalogue of at most $(K')^{10}$ time lists. For each allowed event in Section 2 the following projections over lists meeting the event and exceptional sets of at most $\delta T$ occupied indices are jointly injective. Remove the exceptions at time zero. On the remaining blocks after each stage $s=0,\ldots,J$ project to the types $\mu_s$ with
$$
                         q-(\mu_s)_1\ge0.9\gamma_s Q .                \tag{5}
$$
The same conclusion holds on advancing entire blocks while preserving a nested chain, by branching. The projections commute with block actions, in particular with their tori and the scalar stabilizer.

Here we check the change in the projection lemma's hypotheses. We only have $T\to\infty$, possibly $T\le\log a$, and use $J=O(\log a)$. In its Section 1 the exception bound still follows from $L=o(T)$ and the bound on the number of occupied classes. For the count of early clocks, the exponential moment there bounds the sum of the failure probabilities by
$$
  \sum_{s=1}^J \exp(-18T-c f_s\sqrt{K'})=o(1)
$$
for a fixed $c>0$, since $f_1\sqrt{K'}\ge\delta T/1100$ and the terms $f_s$ grow geometrically. Stage zero has no random count. In its Section 3,
$$
 \frac{L(T+f_s\sqrt{K'})}{\gamma_s Q}
       =O(L\sqrt{K'}/a)=o(1),\qquad
 \frac{\alpha Q}{T\log K'}\longrightarrow\infty .
$$
Thus the determinant and finite catalogue estimates there are unchanged. The earlier conclusion $J=o(T)$ is unnecessary.

## 2. The allowed event and the positions

Give index $i\ge20T$ cost $i/(18T)$ per label, other indices cost zero. Write $W$ for the sum including multiplicities. Then $W\le(x+d)/(18T)=o(a)$. Use the [circle bound and prefix estimates](../logarithmic-window/Schedules.md) to require that the cumulative cost through every clock batch $s\le J$ be at most $1.1 f_s W$. This event has probability at least $1/11$. We use no terminal candidates. The following additional conditions together cost less than $1/11-1/25$ in probability.

Call a batch early when $\pi_s<T^{-2}$, late otherwise. The early batches form an initial segment since $\pi_1\le\alpha=o(T^{-2})$, the middle probabilities increase geometrically and the last probability is $1/10$. There are $O(\log T)=o(T)$ late batches. Put $t=18T,\ N=19T,\ \xi=10^{-5}$. Take a large fixed integer $C$ for the counting and prefix estimates (2) and (3) of [Schedules](../logarithmic-window/Schedules.md#2-a-common-estimate-for-cyclic-assignments), using $P=t,\ \lambda=1/9$ in (3). Write $C'=C+1$.

Number the early batches backwards by $j=1,2,\ldots$, starting with the last early batch. For batch $j$ in that order require that **no** index below $23T+C'j$ has that clock batch, including absent indices. The failure probability is at most
$$
          \sum_{\rm early}\pi_s(23T+C'j)=O(1/T).
$$
Indeed $\pi_s\le T^{-2}(1.1)^{1-j}$ except possibly for the first clock batch, whose contribution is $O(\alpha(T+\log a))=o(1/T)$.

All exceptional indices keep color zero and are removed at time zero. Those below $20T$ keep their positions. Those at least $20T$ take consecutive fresh positions beginning at $20T$, in increasing order, so their positions are at most their indices and below $21T$. All other indices below $20T$ also keep their positions with color zero. Those below $T$ use their original clock batches.

* **Late batches.** Use the interval $[T,20T)$ of $N$ positions, omitting exceptions. Order these positions by the clocks of their own indices. Split the ordered list into consecutive late batches of sizes $c_s=\lceil(1+\xi)N\pi_s+C\rceil$ through $J$, using all remaining positions in the final batch. Require the original clock counts in the full interval to be at most these $c_s$ through $J$. Thus the corresponding zero-cost indices can only be advanced. The last size is at least
$$
       N/10-\delta T-0.9\xi N-O((C+1)\log T)
                       \ge(1+\xi)t\pi_{J+1}+C .
$$
* **Early batches.** For the batch numbered $j$ use the $c_s=C'$ positions in
$$
              [22T+C'(j-1),\,22T+C'j).
$$
Every index using these positions drops by at least $T$, by the avoidance condition.

For each clock batch assign all indices $i\ge20T$ in that batch in increasing order cyclically through its positions, giving positive colors $1,2,\ldots$ by pass. Include absent and exceptional indices in this assignment, then ignore their placements. At $i=20T+n$ the color is $1+\lfloor Y_s(n)/c_s\rfloor$, where $Y_s(n)$ counts the first $n$ high indices in the batch. Require for all prefixes and batches
$$
        Y_s(n)\le ((1+\xi)\pi_s+C/t)(n+2T)\le c_s(n+2T)/t .
$$
For early batches the last bound uses $(1+\xi)t\pi_s<1$. Hence the color is at most $i/t$. The count and prefix conditions cost less than $1/100$ together by the cited estimates with large $C$. This proves the probability assertion. For fixed parameters at most $(m+1)^{K'+1}$ scalar histograms enter, within the event budget of the catalogue.

Take $X_0=30T+C'(J+1)$. All positions are below $X_0$ and at most their old indices. A position at least $28T$ is early and has dropped by at least $T$. For fixed time list and exception list, a position specifies its batch, and the position and color determine the original index. The lists have $\exp(O(T\log a))$ possibilities.

## 3. Realizing the colors

First add just the new direction $y_1^*$ and the top row of length $q$. Follow the [skew decomposition for a chain](../carrying-exponents/Orbits.md#4-the-first-row-carries-the-colors). We spell out the changes. For a fixed scalar histogram use the simultaneous projections (5) with the permitted advances. For the exceptions the initial skew module is unchanged, since
$(q,\omega)/(q,\mu_0)$ is just $\omega/\mu_0$ translated down one row.

Let $C_s$ be the cumulative color sum through batch $s$, including multiplicities, $C_0=0$. In the target use residual types
$$
                            (q-C_s,\mu_s)
$$
through $s=J+1$, with $\mu_{J+1}$ empty. At $s\le J$ we have $C_s\le1.1 f_sW\le1.21\gamma_{s-1} W$. At $s=J+1$ we have $C_s\le W=o(a)$ and $\gamma_J=0.9$. In both cases $q-C_s\ge(\mu_{s-1})_1$ by (5). Thus the new top strip on the batch space is detached from the old skew diagram, contributing a symmetric power of degree $C_s-C_{s-1}$ tensored with the old factor. The last row left over is a power $q-C_{J+1}$ of $y_1^*$.

At each position the monomial orbit of the colors has stabilizer exactly the old classes at that position. Tensoring with these orbits and taking invariants for the new position stabilizers therefore retains the old invariant dimension by Frobenius reciprocity, including the common sign twist. All positions in a batch use the indicated symmetric power together. For fixed records and output positions, distinct input histograms give disjoint color orbits. The target chains also recover the old chains by deleting the first row. Equivalently the direct sums may be taken over chains and then over the monomial orbits in their detached strips.

All decompositions respect coordinate weights. For a fixed coloring the old complementary occurrences are retained and the colors added. Position permutations transport both at once. Thus (4) of the main proof implies the first two lines of (P), since $g=o(T)$. The total increase at ordinary labels is at most $W$, proving the deviation bound, and $D_{y_1}=a-C_{J+1}$. Add each remaining $y_j^*$ at weight $q$ by one-coordinate branching, adjoining one row of width $q$ each time. This removes a horizontal strip with one box in every column in the reverse branching. Finally sum the dimension estimates over the records using joint injectivity. This proves (P). $\square$
