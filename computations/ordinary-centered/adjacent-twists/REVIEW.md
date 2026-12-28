# Internal review of adjacent transfers

The draft is awaiting independent mathematical review. The computations in [the reproduction notes](README.md) are exact.

## Parameters

The common-root expansion leaves one positive summand at $i=x+1$ when $t\ge x+1$. The successive exterior differences only occur for $i\le x$. On those indices $n=s-i$, $k=t-i$ satisfy $n\ge2$ and $0\le k\le n-2$. The two restrictions are enforced together. For $n\ge5$ the only omitted parameter below $P=5$ is $x=t=1$.

## Checks on the finite exterior range

- The decomposition removes $T$ only in the two specified cases and tests the exact remainder after removing the neighboring terms. These two overlaps require care at weights two and four. The range of potentially negative outputs for [the short product check](short.py) includes both.
- A Gaussian primitive at its highest weight need not have a partner two steps away. The proof singles out this endpoint before applying the neighboring inequalities. In the one case that can reach it, the factor $[t]$ is available.
- The Gaussian sweep is over unordered pairs only for the symmetric sufficient conditions. The direct checks on the failures retain both orientations. At the two small Gaussian indices where the same total could arise in different ways, the conversion back to $x,t,i$ keeps all admissible indices.
- The test at $i=t$ permits a single loss in the trivial representation. A positive partner at $i-1$ is checked on exactly the same $s,t,x$. There is only one last term per sum.

## Unbounded ranges

The integral for $j=x$ at bounded $x$ uses a separate outer estimate to avoid imposing the large exterior width assumption on that integral. The ratio $r_0\le8$ forces $r_0=P$ in the unbounded total range. For $x\ge129$ the partner for the last term instead comes from $i=1$ and uses strict positivity of a short-output estimate on the supported parity.

In the polynomial checks, step 24 retains both parity and the residues of all halved arguments modulo 12. The linear domains in Section 5 keep every nonzero term within its polynomial continuation, and include the smallest $x$. No extrapolation from a numerical sample is used.

## Implication for ordinary multiplicities

The exceptional terms can have negative trivial multiplicity. Each is the sum of a genuine character and a genuine multiple of $U_2-U_0$. After a genuine multiplier, a negative contribution can still occur only at zero. This gives the unequal-row and odd-area conclusions in Corollary 2. It does not supply the missing trivial multiplicity in general.
