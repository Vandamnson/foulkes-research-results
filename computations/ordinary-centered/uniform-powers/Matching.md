# Packing a specified scalar degree with many copies

For the symmetric group on $N$ labels write $U_N$ for its permutation module and $P_j=\operatorname{Sym}^j U_N$. Work over $\mathbb C$.

**Lemma.** Suppose $N\ge K\ge 2^{18}$ and $0\le H\le\lfloor9K/10\rfloor$. Then
$$
 \left(\bigoplus_{j=0}^{\lfloor9K/10\rfloor}
       ((\mathbf1\oplus U_N)\otimes P_j)^{\oplus2}\right)
             \ \oplus\ (U_N\otimes P_H)^{\oplus(K+1)}
                        \hookrightarrow P_{K-1}.                 \tag{1}
$$

The [earlier matching](../retaining-support/Deletion.md#a-scalar-packing-lemma) used three copies at every degree through $4K/5$. Here the extra copies at a single degree cost little in the reverse count. To reach $9K/10$ we use a longer interval of available exponents, controlling their total weight by reflection.

An input monomial orbit specifies a multiset of $N$ nonnegative exponents of sum $j$, an optional mark on one exponent, and a copy. A zero can be marked. For each orbit regard an unmarked input as having a temporary marked zero, remembering its original status. We give a multigraph of possible output orbits. Each edge raises the marked exponent and assigns new positive exponents to fresh zero labels. The raised exponent and all newly assigned exponents are distinct and occur nowhere else in the output. The stabilizer of the output is thus contained in that of the input, after choosing representatives. A matching of the input orbits to distinct output orbits suffices for (1), by taking fiber sums for the corresponding projections of transitive sets.

Put
$$
   s=\lfloor\sqrt K\rfloor\ge512,\quad b=\lfloor s/51\rfloor\ge10,
        \qquad I=[2s,6s)\cap\mathbb Z .
$$
Here $b$ is an auxiliary count. We need the following bounds for every multiset of nonnegative integers with sum at most $K$.

* Fewer than $1.5s$ distinct positive values can occur, by summing the first $\lceil1.5s\rceil$ positive integers.
* At most $0.46s$ distinct values occur in $I$. Indeed $r$ such values have sum at least $2sr+r(r-1)/2$, exceeding $(s+1)^2$ if $r>0.46s$.
* At most $0.17s$ values can be at least $6s$, since $K<(s+1)^2$.

## Outgoing choices

Choose $b$ unused values in $I$ of sum at most $4.23sb$. At least
$$
                    \tfrac12\binom{\lceil3.54s\rceil}{b}
$$
choices exist. In fact at least $A=\lceil3.54s\rceil$ values are absent. In any chosen list of $A$ of them in increasing order, opposite entries have sum at most $12s-1-A\le8.46s$. Pair each subset with its reflection in the list. At least one of each pair satisfies the bound, as does any fixed subset.

Assign the chosen values to fresh zeros. Then add some integer $h\in[1,\lfloor 5s/2\rfloor]$ to the marked exponent. Put the remaining weight $T$ on one fresh zero. There are enough zeros since $\lfloor0.9K\rfloor+1+b+1\le N$. Also
$$
            T\ge K/10-1-4.23sb-2.5s
                  \ge s^2(0.1-4.23/51)-2.5s-1\ge6s .
$$
Consequently $T$ cannot be one of the chosen $b$ values. Reject a choice if the raised exponent or $T$ coincides with an unchanged positive value or a newly assigned one, or the raised exponent equals $T$. Just before raising, the sum is at most $K$. The three tests therefore exclude at most $1.5s+0.17s+1$ values of $h$, leaving at least $0.8s$. We have at least $0.4s\binom{\lceil3.54s\rceil}b$ outgoing edges per orbit.

## Incoming choices

For a given output, prescribe the degree, marking status and copy of the input in at most $4(\lfloor0.9K\rfloor+1)+K+1\le6K$ ways. Then specify $T$, the raised marked value and the chosen subset of $I$. This recovers the input orbit and the edge. After removing these entries, subtract the sum of what remains from the prescribed $j$ to recover the original marked value. This determines the increment as well. The number of incoming edges is at most
$$
          6K(0.17s)(1.5s)\binom{\lfloor0.46s\rfloor}b .
$$

The ratio of the outgoing binomial to the incoming one is at least
$$
         (177/23)^b > 4(51(b+1))^3 > 4Ks .
$$
The strict estimate at $b=10$ is an integer comparison after clearing denominators. It persists because $(12/11)^3<177/23$. The last step uses $K<(s+1)^2$ and $s+1\le51(b+1)$. Since $4\cdot0.4>6\cdot0.17\cdot1.5$, the lower bound on outgoing degree exceeds the upper bound on incoming degree. Counting edges from any set of inputs proves the marriage condition, giving (1). $\square$
