# A finite certificate with four receivers

**Claim.** For even $4\le d\le 8$, suppose a polynomial in seven vector slots has degrees $(d,d,d,d-2,d-2,d-2,d-2)$. Suppose it is symmetric on the first three slots and separately on the last four, and is killed by $E_{4,1}E_{4,2}E_{4,3}$. Then its slot types have first part at most $d$. Spectators and multiplicities are allowed.

This is a computer-assisted step. The files [chains.py](chains.py) and [four_receivers.py](four_receivers.py) perform two modular calculations of the same vanishing, with results in [four_receivers.txt](four_receivers.txt).

## 1. Reduced system

Project onto an irreducible slot summand. Twisting by $\det^{-d}$ preserves the symmetry conditions since $d$ is even and leaves all off-diagonal operators unchanged. The weight is
$$
                 (0,0,0,-2,-2,-2,-2).
$$
The new label $\gamma$ has size $-8$, with $\gamma_7\ge -d\ge-8$. It suffices to prove zero nullity for **every** such label with $\gamma_7\ge-8$ and $\gamma_1>0$. By symmetry the single triple equation then accounts for all four receivers.

Use the rational Gelfand–Tsetlin basis and generator formulas of [Molev, Theorem 2.3](https://arxiv.org/pdf/math/0211289#page=11). Subtracting a determinant twist translates every entry of every row by a common integer, preserving all differences. Row $k$ interlaces row $k+1$ and its sum is the sum of the first $k$ weights. The simple generators change one entry of row $k$ by one, omitting invalid patterns. For nonadjacent slots use
$$
                E_{ij}=[E_{ih},E_{hj}]
$$
with $h$ strictly between them and adjacent to $j$.

For $r=0,\ldots,4$ enumerate all decreasing rows of length $3+r$, sum $-2r$ and entries at least $-8$. Here and below rows may have equal entries. The largest possible entry is $16+6r\le40$. Independently check the count by extracting the coefficient of $q^{24+6r}$ in $\prod_{i=1}^{3+r}(1-q^i)^{-1}$, translating rows by 8.

* At $r=0$ enumerate all patterns of the required weight, and impose the two adjacent symmetries.
* At every subsequent step, append each interlacing new top row to the preceding solution bases. These are a basis of the solutions to the old equations by multiplicity-free branching. In the formulas the old generators act only on the lower patterns.
* At $r=1$ impose the triple equation. At $r\ge2$ impose the swap of the last two slots. These successively generate all receiver permutations.

At each step use ordinary column elimination over the prime field to form the full nullspace of the added equations on the preceding basis. In particular no characteristic-zero nullspace dimensions are assumed at intermediate steps.

## 2. Two tests for symmetry

In two adjacent slots with equal twisted weight $e=0$ or $-2$, a string has highest weight $(e+s,e-s)$ for an integer $0\le s\le8+e$, by the lower bound on all entries. Put $E=E_{i,i+1}$, $F=E_{i+1,i}$. On the middle weight, the swap acts by $(-1)^{e+s}$, as follows by writing the string as $\det^{e-s}\otimes S^{2s}\mathbb C^2$. Also $FE$ acts by $s(s+1)$.

The first test requires that the following operator fix the vector.
$$
              (-1)^e\sum_{j\ge0}
                        \frac{(-1)^j}{(j!)^2}F^j E^j .
$$
It acts on the middle weight by the swap sign since
$$
               \sum_{j=0}^s(-1)^j\binom{s}{j}\binom{s+j}{j}=(-1)^s .
$$
For example, extract the coefficient of $t^s$ from
$(1+t)^s\sum_j\binom{s}{j}(-1-t)^j$.

The second test requires vanishing under
$$
               \prod_{\substack{0\le s\le8+e\\s\ \mathrm{even}}}
                  (FE-s(s+1)).
$$
Over characteristic zero these tests are equivalent. The second run also reverses the three commuting factors of the triple equation.

## 3. Certification

For each label either test defines a single stacked matrix of rational constraints. Every denominator in the generator formulas is a product of nonzero differences of shifted row entries of absolute value at most $40+8+6$. The factorial denominators use only $j\le8$. Thus the matrices reduce at the two primes $1000003,1000033$. The scripts check primality by trial division. The recursive calculation solves the reduced systems exactly by applying the row formulas to all admissible patterns. It only uses the pattern decomposition of the given matrices, so complete reducibility in prime characteristic is unnecessary.

The two runs give the same counts.

| Receivers | Labels checked | Dimension before new constraints | Dimension after | Surviving labels with positive first part |
|---:|---:|---:|---:|---:|
|0|61|215|39|35|
|1|297|1581|27|25|
|2|1226|1690|9|7|
|3|4494|312|7|4|
|4|14950|145|5|0|

Dimensions here sum over labels, each irreducible counted once. In the last row the full system for each positive first part has full column rank modulo the prime. A nonzero maximal minor lifts to a nonzero rational minor. This proves the claim. No use is made of lifting any of the five surviving vectors.
