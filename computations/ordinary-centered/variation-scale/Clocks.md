# Assigning rare batches one position each

Use the [main proof](Proof.md), including its peeled tags. Write $R=\lceil2k\rceil$ and $\delta=10^{-3}$. We use all possible nondeficient indices $(x,c)$ with $0\le x<R,\ 0\le c\le a$, all deficient exponents in $[0,1001T)$, and the $\lfloor T/4\rfloor$ peeled indices. Complete the last color group below even if it extends past $a$. These are $O(K)$ index names. Missing indices are included in the random assignment before being ignored. An occupied index carries the span of its labels' coordinate covectors as its block.

Set $\alpha=\delta T/(1000\sqrt K)$. Use $f_0=0,\ f_J=0.9,\ f_{J+1}=1$, with $f_1,\ldots,f_J$ in geometric progression of ratio $1.1$ starting at $\alpha/1.1<f_1\le\alpha$. Put $\pi_s=f_s-f_{s-1}$, $\gamma_s=\max(\alpha,f_s)$ through $J$. Then $J=O(\log a)$. An independent uniform time on each index gives it clock batch $s$ with probability $\pi_s$.

## 1. Assignment lemma

Use at most $K^{C_0}$ time lists for an absolute constant $C_0$, with up to $\delta T$ occupied exceptions removed at time zero. The following conclusions are simultaneous over the choices with the specified properties. For the residual blocks after the exceptions and through each $s=0,\ldots,J$, use the nested isotypic projections on $S_\omega$ to types $\mu_s$ with
$$
                       q-(\mu_s)_1\ge0.9\gamma_s Q.                 \tag{A}
$$
These simultaneous projections are jointly injective over the choices. They commute with the block tori and stabilizers. The assignments have the following properties.

* Each position determines its role and batch, given the time list and exceptions. At that position the assigned color determines the old tag. Exceptional tags have their own positions and color zero.
* Peeled labels have separate positions beginning at $2T$, except for exceptions. At least $T/100$ of them are terminal, remaining after the last ordinary batch. They all have color zero.
* Deficient tags have positions below $2T$ no larger than the original exponent and colors at most $4000$. No other tag uses these positions.
* Nondeficient tags have positions below $4T$ for exceptions or peeled labels, and otherwise at most $1.02x+6T$, except that early batch $j$ of Section 2 uses position $\lceil4k\rceil+j$ with assigned color at least $10^6(k+j)$.
* The cumulative assigned color sum counting multiplicities is at most $1.01\cdot1.1 f_sW_0$ through each $s\le J$, and at most $1.01W_0$ in total.

The batch of a clock can be advanced only for tags of cost zero outside the exceptions. In (A) we use the actual residual blocks, including these advances.

## 2. The clock events and the decoder

We modify [the schedules for two kinds of tags](../logarithmic-window/Schedules.md#4-two-kinds-of-tags). Keep the cumulative original cost through clock batch $s$ at most $1.1 f_s W_0$ for all $s\le J$. By the [circle estimate](../logarithmic-window/Schedules.md#1-conditions-in-common) this costs probability at most $10/11$. Among peeled tags use those with time above $0.9$ as terminal, keeping the others in their batches. The count before exceptions exceeds $T/100+\delta T$ with probability tending to one by independence.

Call a clock batch early when $\pi_s<T^{-12}$ and late otherwise. There are $O(1+\log T)=o(T)$ late batches, including the final one. For the early batches use the index $j=1,2,\ldots$ in order of decreasing probability, resolving ties by batch number. The geometric progression of probabilities apart from the first and last gives
$$
               \sum_{\rm early}(1+j)\pi_s=O(T^{-12}),               \tag{B}
$$
since re-inserting the first probability alters each other index by at most one, and the sorted sequence is bounded by the corresponding geometric tail with at most one extra term. This numbering only locates positions. The projections always use the original time order.

As in Schedules group the colors in $\{0\}$ and consecutive groups starting at $r\ge1$ of sizes $b_r=1+\lfloor r/100\rfloor$, writing $b_0=1$. Output colors use the original group and are thus at most $1.01$ times the original color.

**Early batches.** Require that there are no deficient tags or peeled tags in an early batch and no nondeficient tags with group start $r<10^6(k+j)$ in the batch numbered $j$. Include all absent indices. The failure probability is at most
$$
                O\left(\sum_{\rm early}
                       \pi_s(T+R(k+j+1))\right)=o(1)
$$
by (B), $R=O(k)$, $k\le4T^2$. Also require at most $b_r$ tags of each remaining group in that batch, over **all** $R$ residues together. The probability of at least $b_r$ among $R b_r$ trials is bounded by
$$
                   \binom{R b_r}{b_r}\pi_s^{b_r}
                        \le(\mathrm e R\pi_s)^{b_r}\le2^{-b_r}
$$
eventually. Summed over $j\ge1,\ r\ge10^6(k+j)$, this is $o(1)$. Thus the single position $\lceil4k\rceil+j$ suffices. In each group assign the distinct colors in increasing order to the tags sorted by $(x,c)$. Ignore unused and exceptional assignments after this step.

**Late nondeficient tags.** Use the prefix construction of Schedules on late batches only. For $\xi=1/250$, a large fixed integer $C$, and $1\le X\le R$, allocate
$$
               C_s(X)=\left\lceil
                        ((1+\xi)\pi_s+C/T)(X+T)\right\rceil
$$
positions to each late batch. Start at $4T$, appending the increases in batch order at each successive $X$. Within each group at a batch use the positions in order, each with the $b_r$ different colors in order, assigning tags sorted by $(x,c)$. For every prefix $x<X$ the needed count is at most $b_r C_s(X)$, except with probability below $1/100$ for sufficiently large $C$, by [the prefix estimate (3)](../logarithmic-window/Schedules.md#2-a-common-estimate-for-cyclic-assignments) with $P=T,\lambda=b_r$, summing over the groups. Each size occurs at most $101$ times. At $X=x+1$ the last position used is at most
$$
 4T+\sum_{s\ {\rm late}} C_s(X)
      \le4T+(1+\xi+O((\log T)/T))(X+T)+O(\log T)
      \le1.02x+6T
$$
eventually. These positions stay below $\lceil4k\rceil$ since $T=o(k)$.

**Deficient tags and exceptions.** Keep all deficient exponents below $T$ in their own positions. Exceptional deficient exponents at least $T$ get consecutive positions beginning at $T$ in increasing order. All other exceptions get separate consecutive positions beginning at $3T$, using peeled tags first and then code order. The nonexceptional peeled labels keep their own positions beginning at $2T$.

After excluding exceptional deficient tags below $T$, order the remaining low positions in $[0,T)$ by their own clocks. Divide them consecutively into late batches with
$$
                c_s=\lceil1.01T\pi_s+C\rceil
$$
through $J$, using the rest in the final batch. That last batch has at least $0.08T$ positions because $\sum_{s\le J}\pi_s=0.9$, at most $\delta T$ positions were lost, and rounding costs $O(\log T)$. Require the original counts through $J$ at each late batch of the full interval to be at most $c_s$. Since the low clocks avoided early batches, the time ordering can only advance a low tag. Its color and cost are zero.

For tags $T\le b_i<1001T$ at each late batch assign the indicated positions cyclically in increasing order of exponent with positive colors by pass number. Require counts at most $4000c_s$ through $J$, and at most $320T$ at the last batch. The count estimates (2) of Schedules at means $T\pi_s$ and $1000T\pi_s$, and the final mean $100T$ for the latter, give total failure probability below $1/100$ with large $C$. All of this is on the original independent clocks. No condition here requires independence after choosing exceptions. Removing exceptions from a high-tag assignment simply leaves their spaces unused.

The intersection of the required clock events has probability at least $1/25$ eventually. It is specified before the exceptions, for each occupancy and cost list, and guarantees the decoder for **every** exceptional set within budget. Assignments after removing the exceptions have the required cumulative cost bounds. This proves the deterministic and probability assertions.

## 3. Obtaining a catalogue

There are $O(K)$ possible index names, at most $5\sqrt K$ occupied at any input, and at most $\exp(O(K\log K))$ clock events in Section 2 since the occupancy and integer costs have polynomial ranges per index. There are at most $L$ rows of $\omega$ above $q-Q$.

**For $k<a^{1/4}$.** Use the [Gram projection proof](../logarithmic-window/Gram.md), allowing the parameters of this note. We check the changes from its original hypotheses. We have $L=O(P)=o(T)$ and
$$
         L\sqrt K/a=o(1),\qquad (\log a)\sqrt K/a=o(1),
                       \qquad T=o(\sqrt K).
$$
Indeed $\sqrt K\le a^{5/8}$ and $L=a^{o(1)}$. The exception bound in Section 1 of that proof follows with the same $\alpha$ since $C_\eta L=o(T)$. As in [the short-interval projection](../source-layers/Positions.md#1-the-projection-lemma-in-this-range), the count failure probabilities are bounded in sum by
$$
                 \sum_{s=1}^J\exp(-18T-c f_s\sqrt K)=o(1)
$$
for fixed $c>0$, since $f_1\sqrt K\ge\delta T/1100$. The grid mesh $K^{-6}$ still changes each subset sum by $o(\alpha)$, the number of representatives is at most $\exp(O((1+\sqrt K)L^2\log K))$ for fixed occupied indices, and the catalogue size $K^{10}$ suffices.

In its determinant estimate the relative column cost is
$$
         L(T+f_s\sqrt K)/(\gamma_s Q)=O(L\sqrt K/a)=o(1),
$$
and $\alpha Q/(T\log K)\to\infty$. Thus the unitary net and final Gaussian union bound over lists and exceptions still apply, with $J=O(\log a)$. This gives the joint injectivity for the original clocks. Advancing the indicated cost-zero blocks only shrinks residual spaces at each stage. By branching the good projections enlarge, preserving joint injectivity.

**For $k\ge a^{1/4}$.** Use [the sampling and Casimir proof](../carrying-exponents/Stages.md#4-sampling-slots-and-bounding-the-casimir) with independent uniform clocks. Here
$$
    L^2(1+\log a)=o(T),\qquad \alpha Q/T\asymp a/\sqrt K\to\infty ,
$$
since $T\ge a^{1/8}/2$ eventually and $K=o(a^2)$. The proof uses $K=O(aT)$ only through this last growth condition and $\log K=O(\log a)$, as in [the general block version](../transverse-weights/Direct.md#4-assigning-scalar-positions).

In detail use an empirical list of $K^{30}$ time realizations preserving all one- and two-index clock indicator moments at the stages and the probabilities of all the events of Section 2 within $K^{-10}$. It exists by the bounded-variable estimate of [Stages, Section 2](../carrying-exponents/Stages.md#2-the-chain-assertion) and the event count above. For each nonzero vector apply the ordered-slot reduction of its Section 3. If $n_i$ slots are assigned to class $i$, then $\sum n_i\le LQ$. Include $i$ in the exceptional set independently with probability
$$
                  \min(1,\alpha+10^6(J+1)L n_i/Q).
$$
The expected size is at most $\delta T/200+10^6(J+1)L^2$, so the probability of exceeding $\delta T$ is below $1/100$ eventually. This choice is independent of the time list.

In the variance computation of Stages use the independent clock indicators before the cost-zero advances. The residual estimate is needed at those original clocks. The thinning of a sorted interval in that proof is unnecessary, and the conditional off-diagonal covariances for independent clocks vanish. Thus (4) there bounds the expected squared slot discrepancy. Passing to the empirical list adds the same $O(K^{-10}L(LQ)^2)$ error per stage, by its one- and two-index moments. The expected sum of squared norms of the bad projections on the unit ordered-slot vector is at most
$$
       \frac{3(J+1)L^2}{(1/10)^2\alpha Q}
                     +\frac{2}{10^6(1/10)^2}+o(1)=0.0002+o(1).
$$
The probability of both the Section 2 event and an admissible exceptional set is greater than $1/40$ eventually. Since the nested projections commute, some such choice has nonzero simultaneous good projection. The Cartan and ordered-slot argument transfers this to the original vector, as in Stages. The cost-zero advances again preserve the assertion. These projections commute with the block actions because every residual space is a sum of whole blocks. This proves the lemma. $\square$
