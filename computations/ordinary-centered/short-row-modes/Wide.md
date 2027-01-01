# Many core monomials

Use the hypotheses of the proposition in [the main proof](Proof.md) and suppose $S>0$ and $N(s,d)\ge a^\epsilon$, where $0<\epsilon\le0.01$ is fixed. Decreasing a larger exponent gives this range. We give the second argument for that proposition.

## 1. Two uses of a nonzero short vector

For any fixed $0<\nu\le0.2$, take a largest gap between parts of $\beta$ inside $[a^\nu,2a^\nu]$, including the endpoints of this interval when measuring gaps. Write $h$ for the number of parts above its midpoint. Then $h\ge s\ge d$, $\beta_h-\beta_{h+1}\ge a^\nu/(H+1)$, and $\beta_{h+1}\le2a^\nu$. By [the tail construction, Section 7](Tail.md#7-restoring-arbitrary-positive-tail-lengths), there is a partition $\gamma$ on the first $h$ letters with
$$
  d\mid|\gamma|,\quad T\ge m_d(\gamma),\quad
  0\le\beta_i-\gamma_i\le 3a^\nu,\qquad
  \gamma_h\ge a^{\nu-o(1)}.                                       \tag{1}
$$
Indeed the subtracted amounts are a common quantity at most $\beta_{h+1}+(16H)^{41}(1+M)$ and residues of total size at most $h^2d$. These extra costs are $a^{o(1)}$. The hypotheses of that argument hold because $d\to\infty,\ h\ge d\ge g+1$.

First take $\nu=0.2$. We have at least $a^\epsilon-h$ nonpure atoms, and we may use [the ground estimate (3)](Proof.md#3-ground-multiplicities-with-a-prescribed-minimum-row) with $L=\lfloor a^{\epsilon/2}\rfloor,\ \rho=\epsilon/2,\ \tau=0.1,\ \eta=0.19$. This gives
$$
                          \log T\ge a^{0.49\epsilon}                \tag{2}
$$
eventually.

For the second use put $\zeta=\epsilon/10000$, and use (1) with $\nu=100\zeta$. Thus $\gamma_h\ge a^{99\zeta}$. In [Section 3 of the main proof](Proof.md#3-ground-multiplicities-with-a-prescribed-minimum-row) use the same block cuts but take $R=a^{\zeta/10}$ in the construction of $q_j,w$ and in the trace parameters and multiplicity bound. This $R$ exceeds $100(h+d)$ eventually. The proof there still gives
$$
                   m_d(\gamma)\ge D_*\exp(-O(h^3\log a))           \tag{3}
$$
for $D_*$ distinct lists of weight $w$ satisfying (4) there. In detail $q_j$ is now the floor of $a^{-3\zeta}$ times the last part of its block. It exceeds $R^{24}$, $w_i$ is between $(1-2a^{-3\zeta})\gamma_i$ and $\gamma_i$, and $w_i\ge R^{140}$. The allowed error $q_j/R^{22}$ is smaller than required at the actual rank, and the nonpure multiplicity cap is $a^{-16\zeta}w_i$.

## 2. Preparing source lists

Expand in monomials in the source algebra. The dimension $S$ is at most the number of multisets of $a$ atoms $(X,Y)$ with $r,p$ coordinates respectively and
$$
             |X|=k+|Y|,\qquad \sum X=\omega,\quad\sum Y=\alpha .
$$
Here $Y$ denotes the negative letters of the main proof. Recording a type and its full multiplicity costs $O(H\log a)=a^{o(1)}$ in logarithm, since the total sizes are polynomial in $a$. Lists with fewer than $a^{0.4\epsilon}$ distinct types thus number at most $\exp(a^{0.41\epsilon})$ eventually.

Fix a number $J\ge a^{0.4\epsilon}$ of distinct types, and write $C_J$ for the number of source lists with this many. In each list discard all copies of the following types.

1. Those with $|Y|>0$.
2. Those using any coordinate $i$ with $\omega_i\le a^{120\zeta}$.
3. Those using a coordinate $i$ at which their multiplicity exceeds $\omega_i a^{-30\zeta}$.

The numbers of types removed by these rules are at most $M,\ H a^{120\zeta},\ H a^{30\zeta}$ respectively, by summing occurrences or total mass. All surviving letters belong to the first $h-g$ old positions. Delete each remaining type independently, with all its copies, with probability $p_0=a^{-\zeta}$. We can choose the deletion so as to discard at most $2p_0J$ further types and leave
$$
   N\le(1-p_0/4)a,\qquad
   v_i\le(1-p_0/4)\omega_i
                         \quad(\omega_i>a^{120\zeta})              \tag{4}
$$
where $N$ is length and $v_i$ is the remaining sum at position $i$.

Indeed each type contributes at most $k a^{-30\zeta}$ of any row capacity and at most $2a^{-30\zeta}$ of the length capacity, since $k\ge1$ and $\omega_i\le c\le2a$. If the current total exceeds half the capacity, the sampled removal has expectation at least $p_0/2$ times the capacity, and variance at most this removal's expectation times the largest individual contribution. Chebyshev's inequality and a union bound over $H+1$ tests give (4) with probability tending to one. The other totals already have the claimed margins. Markov's inequality for the total number of deleted types gives simultaneous success. Fix a deterministic successful choice for each input.

## 3. Choices inside the core

Each remaining atom has $|X|=k$. Prepend $g$ entries equal to one to get a target ground atom of degree $d$. The new entries use the first $g$ positions of $\gamma$. In each of these the sum is $N$, and in each old position the sum is $v_i$. These are all at most $w_i$ in the corresponding positions. Indeed for every occupied position the part $\beta_i$ exceeds $a^{120\zeta}$. Therefore
$$
            w_i\ge (1-2a^{-3\zeta})(\beta_i-3a^{100\zeta})
                        \ge (1-p_0/4)\beta_i
$$
eventually, and each new capacity is $c>a$. The multiplicity of each retained atom is at most $2a^{-30\zeta}w_i$ at every occupied coordinate, using rule 3 on an old coordinate also for the new ones.

There are at least $J/2$ distinct remaining types. Some old coordinate $i$ is positive on at least $J/(2H)$ of them. Take $2j$ such types in a fixed order, where $j=\lfloor J/(10H)\rfloor$. For one copy of each of any $j$ of these types move one unit from that old coordinate to the first new one. For one copy of each of the others move a unit in the opposite direction. All sums stay fixed. The first new entry in the modified atoms is two or zero, and in all unchanged atoms it is one. Each move is injective on its inputs. In particular each changed atom has multiplicity one.

As in [the ground count](Proof.md#3-ground-multiplicities-with-a-prescribed-minimum-row), fill the remaining sums to $w$ with pure powers, then group the fewer than $hd$ remaining units into degree $d$ atoms, possible since $d\mid |w|$. Every nonpure multiplicity at any occupied position is at most
$$
                 2a^{-30\zeta}w_i+1+h\le a^{-16\zeta}w_i,
$$
using $w_i\ge a^{98\zeta}$. Thus (3) applies.

Record the counts of the pure fillers and the remainder vector, the chosen old index, and the discarded types with multiplicities. The output and record recover the original list and the $j$-subset. First subtract the specified fillers, even when they coincide with other atoms. Then read the first new entry to invert or keep each atom, remove the added coordinates and restore the discarded types. Finally the record cost in logarithm is at most
$$
           O((H+M+H a^{120\zeta}+p_0J)H\log a)=o(J/H)
$$
uniformly for these $J$. The loss in (3) is also $o(J/H)$. From $\binom{2j}j\ge2^j$ we conclude
$$
                             T\ge C_J\exp(J/(20H)).
$$
There are at most $a$ possible values of $J$. Together with (2) and the count for the smaller lists this gives $S\le T\exp(-a^{0.39\epsilon})$ eventually, finishing the proposition. $\square$
