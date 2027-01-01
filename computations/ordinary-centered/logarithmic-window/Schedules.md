# Assigning exponents and colors at logarithmic scale

Use the parameters of [Gram](Gram.md) with stage probabilities $p_s=f_s-f_{s-1}$ for $1\le s\le J+1$. Write $U_i$ for independent times. Unless specified otherwise, the time batch of index $i$ is $s$ when $f_{s-1}<U_i\le f_s$. All the designs here include absent indices and are fixed before ignoring exceptions. Each design supplies a single allowed event for given occupied indices, costs and designated terminal candidates. We need only the alternatives indicated in the applications.

## 1. Conditions in common

Each occupied class is given a nonnegative cost $w_i$, with $W=\sum_i w_i$. This includes its multiplicity. With probability at least $1/11$,
$$
          \sum_{U_i\le f_s} w_i\le 1.1 f_s W
                  \quad\text{for every } 1\le s\le J .              \tag{1}
$$
This is the [circle estimate](../carrying-exponents/Stages.md#2-the-chain-assertion) there with $\epsilon=1/10$. The joint law here is again invariant under rotating all times together. For example when $W>0$, lift the mass measure to the real line periodically and take its normalized cumulative function minus $1.1x$. Its running supremum over all future times drops by $0.1$ per period, has no jumps, and has slope zero or $-1.1$. The latter slope occurs where the function meets its future supremum. Thus starts satisfying all forward bounds occupy at least $1/11$ of a period.

At least $\lfloor T/4\rfloor$ designated occupied indices of cost zero are candidates for terminal positions. Use their time batches through $J$, keeping the rest as terminal. With probability $1-o(1)$ at least $T/100+\delta T$ are terminal, by independence and the first $\lfloor T/4\rfloor$ candidates alone. Candidates have distinct scalar positions used only by themselves.

These two events, and up to two assignment feasibility events below, have intersection of probability at least $1/25$ for all sufficiently large parameters. In fact we take each feasibility failure probability below $1/100$. All of this is before removal of the exceptional set $F$ with $|F|\le\delta T$. Removing it only reduces the costs, and at least $T/100$ terminal indices remain. Rescheduling may advance indices of cost zero. By [Gram, (1)](Gram.md) the residual first-row estimates are still available.

In both applications there are $O(K)$ possible index names. The events depend on the occupied subset, terminal candidates, the specified schedule and the cost list. The costs are nonnegative numbers at most $K^2$ with a common denominator at most $K$. Hence the number of events at fixed parameters is at most $\exp(O(K\log K))$. A single catalogue as in Gram suffices for all inputs in an application. Record only the index of the time list, in addition to the exceptional and other data specified in the applications.

## 2. A common estimate for cyclic assignments

Use a large fixed constant $C$ and a fixed $0<\xi\le1/100$. If a batch of probability $p_s$ is counted among $N$ possible independent indices, its count $Y_s$ is binomial of mean $y=Np_s$. For every $z>0$,
$$
 \Pr(Y_s>(1+\xi)y+C)
       \le \exp\{ y(\mathrm e^z-1)-z((1+\xi)y+C)\}.
$$
If $y\ge1$ take $z>0$ small enough that $\mathrm e^z-1\le(1+\xi/2)z$. Otherwise take $z=\log(1+1/y)$. The resulting bounds are
$$
      \exp(-c(y+C)),\qquad \exp(1-C\log(1+1/y))                     \tag{2}
$$
with fixed $c>0$.

For an ordered list of possible indices let $Y_s(n)$ count the first $n$ in batch $s$. For $P>0$, $d_s=(1+\xi)p_s+C/P$, and fixed $\lambda>0$, the probability that for any prefix
$$
                         Y_s(n)>d_s(n+\lambda P)
$$
is at most $\exp(-z\lambda P d_s)$, provided $p_s(\mathrm e^z-1)\le z d_s$. Indeed $\exp(z(Y_s(n)-d_sn))$ is a nonnegative supermartingale starting at one. Stop at the first crossing or the end of the finite list. The same choices of $z$ work for $y=Pp_s$, $C\ge2$, giving
$$
       \exp(-c\lambda(y+C)),\qquad
       \exp(-\lambda C\log(1+1/y)).                                 \tag{3}
$$
All these bounds sum to arbitrarily little over $s$ by choosing $C$ large. Except for the first and last terms, $y$ runs through a geometric progression of ratio $1.1$. Below one, successive terms going down are at most $1.1^{-j}$ for $j=0,1,\ldots$, so $\log(1+1/y)\ge c'(1+j)$. Above one use $y\ge 1.1^j$ in the other direction. The same argument sums (3) over $\lambda=1,2,\ldots$, even with bounded repetitions.

## 3. A fixed initial interval

This is used in [the small-$k$ case](Small.md). Let $20T\le d\le 322T$, $t=d-2T$. The possible indices are $0,\ldots,K$. Indices below $T$ are terminal candidates, using their own positions. The $N=d-T=t+T$ indices in $B_0=[T,d)$ also keep their positions and have cost zero. All $i\ge d$ are to use positions in $B_0$, each with an assigned positive integer color at most $i/t$. Indices of $B_0$ use color zero. Exceptions will be kept separate and their positions unavailable.

Take $\xi=10^{-5}$. Remove $F$ from $B_0$, order the rest by time, and split them into consecutive batches with sizes
$$
         c_s=\lceil(1+\xi)N p_s+C\rceil\quad (s\le J),
$$
using all remaining indices in batch $J+1$. The last size is at least
$$
       N/10-\delta T-0.9\xi N-J(C+1)
                             \ge(1+\xi)t p_{J+1}+C
$$
eventually by $J=o(T)$. Demand that each of the first $J$ time batches on the whole of $B_0$ has size at most $c_s$. By (2) this has arbitrarily small failure probability. Thus placing these indices in the batches specified by the sorted order only advances them, for any $F$.

For each batch place its high indices $i\ge d$ in increasing order cyclically through its $c_s$ positions, with positive colors $1,2,\ldots$ counting the passes. Include all possible indices through $K$, then ignore absent and exceptional indices. Thus the pair of position and color recovers the original index. For $i=d+n$ of this batch the color is $1+\lfloor Y_s(n)/c_s\rfloor$, counting the preceding high indices. By (3) with $P=t,\lambda=2T/t\ge1/160$, except with arbitrarily small probability we have for every prefix in every batch
$$
     Y_s(n)\le ((1+\xi)p_s+C/t)(n+2T)
                     \le c_s(n+2T)/t .
$$
This gives the required bound $1+(n+2T)/t=i/t$. Choose $C$ to put both failure probabilities together below $1/100$.

## 4. Two kinds of tags

For [the large-$k$ case](Large.md) the tags on the ordinary labels, apart from a list of peeled singletons, are of two kinds. Write $R=\lceil2k\rceil$.

* A nondeficient tag is a pair $(x,c)$ with $0\le x<R,\ 0\le c\le a$, of cost $c$ per label.
* A deficient tag is one exponent $b_i\in[0,1001T)$, of cost zero per label below $T$ and $4000$ per label otherwise.
* The peeled singletons are terminal candidates, each of cost zero. Assign distinct fixed positions beginning at $2T$. There are $\lfloor T/4\rfloor$ such singletons. They alone use these positions.

Use disjoint index names with independent times for all tags. For an exception among the peeled or nondeficient tags give it a separate position in $[3T,4T)$ in code order with peeled tags first. Other placements are as follows.

### Nondeficient tags

Group the colors consecutively, starting with $\{0\}$. A group beginning at $r\ge1$ has $b_r=1+\lfloor r/100\rfloor$ colors, with $b_0=1$. Include the whole last group even if it extends beyond $a$. At most $101$ groups have any given size. Each assigned color will be in the original group, hence at most $1.01$ times the input color.

Use $\xi=1/250,\ P=T,\ d_s=(1+\xi)p_s+C/T$. The first
$$
              C_s(X)=\lceil d_s(X+T)\rceil,\qquad 1\le X\le R
$$
positions for each batch $s$ are allocated by increasing $X$, appending new positions as needed in batch order. Number the combined list consecutively beginning at $4T$. For each group and batch, enumerate its tags of that time batch in increasing order of $(x,c)$. Assign them successively to the positions of that batch, using each position $b_r$ times with the distinct output colors of the group. Include all absent and exceptional tags and then ignore them.

For every group, batch and $X$, the number of its tags with $x<X$ is at most $b_r C_s(X)$ except on an event of arbitrarily small probability. This follows from (3) with $n=b_r X,\ \lambda=b_r$, summed also over the group sizes. Thus the assigned positions exist, and setting $X=x+1$ bounds their values by
$$
       4T+\sum_s C_s(X)
       \le 4T+(1+\xi+(J+1)C/T)(X+T)+J+1
       \le 1.02x+6T
$$
eventually, since $J=o(T)$. The position and output color determine the input tag.

### Deficient tags

Each $b_i<T$ keeps position $b_i$, even when exceptional. Exceptional tags $b_i\ge T$ get positions in $[T,2T)$, beginning at $T$ in increasing order. The $j$-th of these in zero-based order has $b_i\ge T+j$.

Use $B_0=[0,T)$ as in Section 3, excluding the positions of the exceptional deficient tags below $T$. Order the remaining indices by time and split them with $c_s=\lceil1.01T p_s+C\rceil$ for $s\le J$, putting the rest in the last batch. The last size is greater than $0.08T$ eventually by $J=o(T)$. Demand that each of the first $J$ time batches on $B_0$ has size at most $c_s$. Thus the indices being sorted can only move earlier, and have cost zero.

For tags $T\le b_i<1001T$ use their own time batches and place them cyclically at the batch positions just specified, with positive colors counting passes as in Section 3. Again include absent and exceptional tags before ignoring them. For $s\le J$ require at most $4000c_s$ such tags in the time batch, and at the last stage at most $320T$. The assigned colors are then at most $4000$. The original $B_0$ tags have color zero. All deficient positions are below $2T$ and never exceed the original exponent $b_i$.

The first $J$ conditions on both lists follow with arbitrarily small failure probability from (2) at $y=Tp_s$ or $1000Tp_s$, with $\xi=1/100$. For the last time batch use its mean $100T$ and the same exponential moment. Thus all conditions for deficient tags cost less than $1/100$ in probability for large $C$, as do those for nondeficient tags.

At fixed exceptional list and time list, positions identify their role as exceptional, terminal or assigned to a particular batch. At any ordinary batch position the output color determines the input tag. Different tags at that position always have different assigned colors. Only zero-cost tags may move into earlier batches, so the total assigned color cost through stage $s\le J$ is at most $1.01\cdot1.1 f_s W$ by (1). The total cost through all stages is at most $1.01W$.
