# What the computations test

Run `python3 -B reproduce.py` here with the neighboring helper directory supplied in the archive. All saved calculations use exact arithmetic, except that some positive rational numbers are displayed to six places by truncation. The finite evidence does not establish the analytic estimates or an onset for either theorem.

## Labeled operators

[operators.py](operators.py) compares the labeled sum with a binary plethysm oracle from [full.py](../common-roots/full.py). The latter uses ordinary cycle traces and vertical strips. The labeled calculation works by choosing the block containing the least remaining label, summing over its size, mark count and permutation cycle type. For a given number of marks, the interaction weights are recovered by multiplicative forward differences and their product is compared with the original ratio.

The logarithm is expanded at bookkeeping parameter zero through degree three. This is done on each irreducible scalar. For a class of cycle type $\rho$, Fourier inversion of a central operator of scalars $P_\nu$ recovers the coefficient of a particular permutation in that class as
\[
            \frac{1}{m!}\sum_{\nu\vdash m} f^\nu\chi^\nu(\rho) P_\nu .
\]
The script checks this vanishes in all tested degrees $h<m-\ell(\rho)$. It also checks the degree-one log differences with the sign scalar subtracted against the exact expression at the end of Section 3 of [Connected.md](Connected.md).

[operators.txt](operators.txt) covers all tails of sizes one through the specified cutoff in each row below, in both orientations. It includes 298 evaluations, 30 column cancellations, 144 degree-one checks and 364 predicted zeros.

| $a$ | $b$ | $q$ | cutoff |
|---:|---:|---:|---:|
| 6 | 7 | 1 | 6 |
| 6 | 9 | 2/3 | 6 |
| 7 | 8 | 5/4 | 5 |
| 8 | 10 | 1 | 7 |
| 8 | 11 | 13/14 | 6 |

## Exact highest weights

[coefficients.py](coefficients.py) uses a monomial recursion, followed by a transverse alternant, cross factors and binary first differences. Write $C_{n,c,\mu}$ for the coefficient at the monomial $X^\mu$ in $h_n[h_c](1,q,X)$. Differentiating in the transverse grading gives, for positive $|\mu|$,
\[
 |\mu| C_{n,c,\mu}=
 \sum_{k=1}^n\ \sum_{0<|\gamma|,\ k\gamma\le\mu}
       |\gamma|\left(\sum_{i=0}^{c-|\gamma|}q^{ki}\right)
                         C_{n-k,c,\mu-k\gamma}.
\]
The initial values $C_{n,c,0}$ are Gaussian polynomials. Only transverse sizes at most the designated cutoff $m<\min(n,c)$ are used. For the smaller test pairs the program also checks the result against the cycle oracle at $q=2/3$.

The code packs coefficients into digits of a large power-of-two base. A monomial count summed over binary degrees is at most
\[
                     2^{n+c} ((m+1)(c+1))^m .
\]
Indeed there are at most $m$ positive transverse factors. Distribute the labeled transverse letters into $m$ slots, choose a binary monomial for each occupied slot, and bound the remaining binary multiset count by $\binom{n+c}{n}$. The alternant has at most $m!$ terms. Each of the two vertical-strip removals has at most $2^m$ choices. The chosen base exceeds twice the resulting absolute bound. All divisions in the recursion are checked exactly, and the final signed decoding is by balanced digits. The program checks reflection symmetry before taking first differences.

The first part of [coefficients.txt](coefficients.txt) checks 10,133 dominant shapes from 152 tails at six pairs. Each individual difference is nonnegative. Among the 6,401 differences with $B>3a/2$ and noncolumn tail there are 24 zeros. [zeros.py](zeros.py) reconstructs and prints them in [zeros.txt](zeros.txt), with their interpretation in [Examples.md](Examples.md).

The second part of [coefficients.txt](coefficients.txt) checks 48 more profiles, including $a=80$, $b=120$. For each fixed tail it checks the first differences for all dominant top rows and reports the closest pair to equality. Let $g=A-B\in\{0,1\}$ there and $v=ab(a+b+1)/12$. The last column is
\[
                 \left(\frac{2 c(\lambda)}{(g+1)D_\nu(1)}\right)^2v^3.
\]
It should tend to $1/(2\pi)$ by the central estimate for fixed tails, since $v$ is the Gaussian variance and $\sigma_U(0)^2/v\to1$. The finite values can differ substantially from the limit. No convergence rate is inferred from this sample.


## Partition expansion and cutoff

[partition_shift.py](partition_shift.py) obtains the Laurent coefficients of $P_i C_h$ from [Partition-shift.md](Partition-shift.md) by a transverse Euler derivative and an alternant. It substitutes $q^{i+1}X$ for $X$, putting every input in nonnegative degrees. For maximum tail size $m$ and $a>m$ the lower bound $(a-m)i+ah-m$ permits truncation to $i+h\le\lfloor(B_{\max}+m)/(a-m)\rfloor$. The normalized depth includes an additional $(1+\max i)m$ to allow for undoing the substitution. On the test pairs the remaining prefactor exponent before undoing it is nonnegative, as can be checked directly for all terms with $i+h$ in this range and $i\ne h$.

[partition_shift.txt](partition_shift.txt) reports 1,170 product positivity and shift checks through normalized degree 211, including 1,144 tests of the bound with the prefactor included, 325 with negative $\alpha_{i,h}$. Across seven pairs 4,346 dominant-shape coefficients agree with the independent finite calculation in coefficients.py. The leading expression changes in 2,699 of them.

[tail_profile.py](tail_profile.py) also runs the recursion after the transverse involution. The identity $\omega h_j[X^k]=(-1)^{(k-1)j}e_j[X^k]$ permits squarefree generators in the involuted computation. The first test compares the two calculations and checks the resulting bound of [Tail-profile.md](Tail-profile.md), (10), after including $3(h+1)(1-q)^{-h-3} S_\nu$. The $h+1$ allows summation over slots. There are 1,406 tests through normalized degree 140.

For the second test the finite cutoff follows directly from (6) and (7), without the large constants of the asymptotic theorem. For a trial $I$ and each $N$ use
\[
  T\ge\sum_{L\ge1}(N-W_L)_+,\qquad j\le \lfloor(m+N)/2\rfloor.
\]
The first estimate counts singletons at levels $\ge L$ for every $L$. For allowed $j+h\le l$ with $h>I$ use the lower bound $(I+1)(a+1)$ for the right side of (7). With $h\le I$ and $i>I$ use $i=I+1$ and the largest admissible $j$ under the two bounds. For forbidden $j+h>l$ with $i,h\le I$ use the maximum $j$ allowed by the displayed inequality. Take the minimum over these bounds for both orientations. Whenever $B+m$ is strictly less than this minimum the square suffices.

The independent finite calculation for width two uses the involuted alphabet in two variables $x,y$. In outer degree $l$ and inner degree $c$, the factor types are the scalar, the two exterior letters $x,y$ and the symmetric letter $xy$. Their binary level ranges start at zero and end at $c,c-1,c-1,c-2$ respectively. Thus products of Gaussian polynomials and exterior powers give the raw coefficients. The script then divides by the two involuted cross factors, takes a two-letter alternant and a binary first difference. For $a\le10$ it also compares the finite result with the cycle oracle.

[tail_profile.txt](tail_profile.txt) records 7,033 comparisons from 176 profiles through $a=30$, $m=36$ and $B=72$. Of these, 5,714 have $m>a$ and 4,006 have both $m>a$ and positive source. In 3,158 cases the first term alone differs from the answer. These tests check the finite expansion and sign on the indicated data. They do not test a numerical onset for the asymptotic result.


## Hook tails

[hooks.py](hooks.py) constructs (2) of [Hooks.md](Hooks.md) by the Gaussian recurrence, verifies (1) after clearing denominators, and takes exact first differences through the center. At $d=1$ it also tests the product of two Gaussians. For $3\le a\le30$, $1\le d\le17$, $1\le k\le a-2$, it uses base $2^{176}$. Each unsigned side of the subtraction in (2) has coefficient sum bounded by $k\,2^{2(a+b)}$ from ordinary binomial coefficients. Even after clearing the three binomial factors in (1), the signed differences are strictly below half the base in absolute value by the checked width inequality. Balanced digits recover the coefficients uniquely.

[hooks.txt](hooks.txt) records 6,902 triples and 1,685,817 coefficients with $K\ge0$. The program also checks 5,400 ordinary coefficients, including $K<0$, against the separate cycle calculation for $a\le10$ and $d\le4$. There are 324 overlapping checks with the small-denominator calculation of Section 3. For each of four fixed choices of $x,d$, the latter is also used to check all coefficients from $K=0$ through the center at $a=100,1001,10000$.

Every extra zero in this grid for $d\ge2$ has $k=1$ and $a\le6$. This observation gives no threshold outside the grid. The printed central first differences are exact integers.


## Two-column tails

[collapse.py](collapse.py) compares the Vandermonde expansion in [Two-columns.md](Two-columns.md), (2)–(3), with the original sum of [Shifted.md](../super-characters/Shifted.md), (4). For each group $(k,j)$ the program multiplies the old sum by the common denominator, $[a]$ or $[k][k-1]$, and compares all integer Laurent coefficients with the new numerators. It uses the two Jacobi–Trudi determinants in the old calculation, checks parity and symmetry, and tests the individual first differences through the center.

[collapse.txt](collapse.txt) covers $3\le a\le12$, $1\le b-a\le6$ and $1\le n\le m\le a-2$. There are 1,320 profiles, 9,037 group identities, 22,940 collapsed terms and 80,757 individual dominant-shape comparisons. For $a\le8$ and $b\le11$ the 6,043 individual differences also agree with the independent cycle calculation. These tests establish identities for finite inputs and do not verify the uniform analytic estimates.


## The size of the shifts

[moments.py](moments.py) computes the weights $w_R=R(1)$ by ordinary binomials in exact rational arithmetic, verifies $\sum w_R C=0$ and tests the absolute first-moment inequality of [Height.md](Height.md). The last column of [moments.txt](moments.txt) is
\[
         \frac{3\sum_R w_R C^2}
              {\sum_R w_R\sum_{(i,j)\text{ in }R}ij(i+j+1)} .
\]
The denominator after division by three is the sum of the rectangle variances in binary weight coordinates with the same weights. This diagnostic excludes the prefactors. The value is about $2.866$ at $(a,b,m,n)=(100,102,98,98)$ and about $0.021$ at $(400,544,264,16)$. Neither value is a sign test for Foulkes. A uniform bound of one on this variance ratio would be false.


## Dense tails and a second Vandermonde sum

[dense.py](dense.py) checks [Dense.md](Dense.md), (1)–(3), against the previously tested collapsed summands. It verifies the relative exponents, the normalization over all choices of $k$, the factorization term by term, and the resulting grouped sum. [dense.txt](dense.txt) records 600 profiles with $4\le a\le11$, $2\le d\le6$, $2\le n\le m\le a-2$. The 11,509 summands in 4,887 groups are tested at each of $1,2/3,5/4$. Four further profiles through $(a,b,m,n)=(120,123,117,101)$ contribute 2,305 terms at each of $1,1/2$. The evaluations are exact. They check instances of the rational identities and do not establish an asymptotic threshold.


## Proportional parameters

[proportional.py](proportional.py) computes the grouped contributions at fixed $i,k$ in two ways. The first sums the original shifted determinants. The second uses the endpoint multiplier from Section 2 of [Proportional.md](Proportional.md), the five ordinary Gaussian binomials in Section 3 and the exact quadratic exponent including its lower-order terms. [proportional.txt](proportional.txt) reports agreement at $z=1,3/2,17/16$ for 12,071 terms in 7,003 groups at each value. These include 1,467 groups with $k=d$. All computations use rational arithmetic.


## Changing scales in the two-column comparison

[bridge.py](bridge.py) checks the rounding in Section 3 of [Bridge.md](Bridge.md) on every ordered pair in (4) for $1\le n\le12$, $0\le a-m-2\le8$. In the tested 653,718 pairs both rounded points remain in the lattice region and the sum is preserved. The largest number of preimages is four. [bridge.txt](bridge.txt) also reports exact-mass calculations at $z=1$ through $a=640$. They check the endpoint determinant by telescoping and display the sum of the two variances divided by $a-m+n$, and the second moment of the index $l$. Only the displayed values are truncated. The analytic proof of a uniform bound is separate from these finite measurements.

