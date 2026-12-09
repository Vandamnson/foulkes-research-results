Ordinary Foulkes multiplicities: computation and general results
5 December 2026

The problem is Schur positivity of h_b[h_a]-h_a[h_b] in characteristic
zero, for all a<=b. This directory contains proofs for particular
infinite families and an exact computation for the pair (10,15).

Complete comparison at (10,15)

The Schur coefficient of h_15[h_10]-h_10[h_15] is nonnegative for
every partition of 150. Among all 128,005,367 partitions with at most
ten parts, the inequalities are strict at 128,002,147 and equal at
3,220. The source vanishes beyond ten rows by Pieri.

An independent arbitrary-precision reader summed the Weyl dimensions
and repeated every comparison. There are 1,998 simultaneous zeros,
1,222 positive ties, 28,351 shapes with positive target and zero
source, and 127,973,796 shapes with positive source and strict gap.
The table by number of rows is in full/exact-checks.txt. Both full
tables also pass an independent principal specialization at q=37.
The table algorithm calculates exact coefficients from Newton's
identity and explicit integer bounds. See full/README.txt.

Peng's 3 December 2026 preprint singles out (10,b) for 15<=b<=49,
https://hexagonmath.org/pdf/2612.00293v1 . The present computation
settles the first pair in that interval. It provides no canonical-map
rank certificate. On fixing any tail of width <=15 that fits at (10,15),
the ordinary inequality also propagates to every b>=15, as proved in
width-propagation.txt. All tails of length <=9 and width <=15 fit.

Research index

* full/README.txt documents the complete-table algorithm, coefficient
  bounds and independent checks. Its tables/ directory holds the raw
  layers. The run log records comparisons by row count.
* width-propagation.txt proves that a counterexample can be sought
  with a<b<=lambda_2 and at most a rows. second-part-at-most-13.txt
  applies the reduction to all ranks for lambda_2<=13.
* ordinary-adjacent-transfer.txt proves an exact identity expressing a
  gap as a sum of ordinary adjacent-pair gaps, with fixed tail nu, when
  |nu|+nu_2<=3a+2 and a>=6. It includes the first sharp correction.
* tail-size-and-third-row.txt proves the inequality in every rank when
  the first-row deficit plus the length of the third row is <=2a+3.
* weyman-three-row.tex, third-part-three.txt, and fourth-part-general.txt
  prove the three-row cases of third part 2, 3 and 4 respectively. The
  fourth-part proof refers to the adjacent, sign and absorption notes.
  three-row-gap.txt also gives equality for every shape with third
  part at most one, in all ranks.
* ternary-total-defect.txt, ternary-next-defect.txt, and
  ternary-adjacent-width.txt give uniform three-row proofs when the
  first-row deficit is <=2a+2, or the second row has length a+1.
* rectangles-and-first-row.txt covers all first rows <=b+1 and gives
  propagation by full columns. fixed-distance-rectangle-theorem.txt
  treats eventual positivity at a fixed distance from a rectangle.
  adjacent-quadratic-complements.txt covers additional first-row
  b+2 families through an ordinary multiplicity calculation.
* hook-tail-gap.txt and hook-tail-critical-map.txt give an exact
  coefficient formula for (L,r,2,1^k) and identify the missing
  injectivity step for a proposed uniform proof of that family.

The files below document the earlier, partly independent comparison
of 1,894,137 shapes at (10,15), out of 128,005,367 shapes with at most
ten rows. Their checks can be rerun separately from the full table.

1. All shapes with at most six rows. The signed-strip Newton recurrence
   computed both multiplicities at all 1,229,120 shapes. In six_rows.txt,
   the final dimension sums agree with the binomial dimension of each
   representation in six variables. As all coefficients are nonnegative
   and the computed entries are their least nonnegative residues, these
   equalities certify that every entry equals its exact multiplicity.

2. All shapes with at most 30 cells below their second row. This includes
   803,694 shapes, of which 664,016 have seven or more rows and are new
   relative to (1). The componentwise lower ideal of allowed tails is
   closed under the signed-strip recursion, since subtracting nonnegative
   amounts and reordering cannot increase any sorted coordinate. The
   source multiplicities are less than 2^83. Indeed, the sum of their
   squares counts wreath-product double cosets, given by ten-by-ten
   contingency tables of margin 15 up to row and column permutations.
   Sort the rows. Their first nine form a multiset of nine among
   C(24,9) possible rows, and column sums determine the last row.
   Taking the square root of C(C(24,9)+8,9) gives the bound. The modulus
   2^107-1 therefore recovers the source exactly. The target residue
   provides a lower bound. Equal residues in tail30.txt certify the
   inequality and can in principle conceal a strict inequality.

3. All shapes with first row at most 17 or tenth row at least 13 (absent
   rows are zero). This is a disjoint set of 1,001 further shapes. To see
   that just twenty source coefficients survive, use the Cauchy identity
   and take the invariants under permutation of ten letters in the
   (15,...,15) weight space of the Schur representation S_lambda(C^10).
   In the first region dualize and twist by det^17, and in the second
   region subtract 13 full columns, twisting by det^(-13).
   Both produce the sign part of a (2,...,2) weight space, i.e. a
   coefficient of exterior^10(Sym^2). The classical multiplicity-free
   decomposition has Frobenius labels (p_i | p_i-1) for strict
   partitions p of 10. The twenty transformed shapes each have source
   coefficient one. The generation and counts are in check_coverage.py.

   To bound their targets, the even-partition theorem gives a highest
   vector of weight (6,...,6) with ten rows in Sym^15(Sym^4), first in
   sufficiently many variables, then in dimension ten by specialization.
   Realize these plethysms as multihomogeneous polynomials in fifteen
   vector slots invariant under permutation of the slots. Multiplication
   by this nonzero vector injects highest vectors of weight lambda-(6^10)
   from multidegree 6 into highest vectors of weight lambda in
   multidegree 10. The last column of rectangle_results.txt is the exact
   degree-6 multiplicity computed by a truncated signed-strip recurrence.
   All twenty lower bounds are positive. Their minimum is 21.
   https://arxiv.org/abs/1003.4474

Reproduction

Run python3 check_coverage.py for the partition and overlap counts.
The C++17 drivers use the following headers from Xuyang Peng's public
verification programs at commit 351cfd82b8fb782f1cc2dcd7b5f95d450eb471bc.
https://github.com/Galuisss/foulkes-verification/tree/351cfd82b8fb782f1cc2dcd7b5f95d450eb471bc/verification
Put verification/plethysm.hpp, verification/a8/band-pieri.hpp and
verification/a9/tail-ideal.hpp together in one include directory.
From this folder set H to that include directory and compile as follows.

c++ -O3 -std=c++17 -I"$H" compare_six_rows.cpp -lgmpxx -lgmp -pthread -o /tmp/foulkes-six
c++ -O3 -std=c++17 -I"$H" check_tail.cpp -o /tmp/foulkes-tail
c++ -O3 -std=c++17 -I"$H" check_rectangle.cpp -o /tmp/foulkes-rectangle
/tmp/foulkes-six
/tmp/foulkes-tail 30
/tmp/foulkes-rectangle < rectangle_queries.txt

Compare stdout to six_rows.txt, tail30.txt and rectangle_results.txt,
respectively. On Apple Silicon with Homebrew GMP, add
-I/opt/homebrew/opt/gmp/include -L/opt/homebrew/opt/gmp/lib to the first
compilation command. The C++ code requires a compiler with signed __int128.
