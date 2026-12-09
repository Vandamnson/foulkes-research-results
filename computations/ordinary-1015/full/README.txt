Ordinary Foulkes comparison at (10,15)

The two final tables give all Schur multiplicities of h10[h15] and h15[h10] for partitions of 150 with at most ten rows. The source vanishes on all longer partitions by Pieri and complete reducibility. The final comparison reports the numbers of strict inequalities, equalities and violations by row count.

Run on this Mac with four workers

    ./run_full.sh 4 > run.log 2>&1

To inspect progress, read run.log and the .progress files in tables. A .done receipt identifies a complete layer whose dimension sum passed. The final result is the TOTAL line emitted after the target layer is complete. At most one writer may work on a table directory. To resume after interruption, append the reopened run to its original log using >>. The executable and tables use the native little-endian format of Apple silicon.

Verification

    python3 bounds.py
    python3 audit.py tables
    python3 slice_audit.py tables
    ./full_compare tables 1 compare

The last command requires both final layers. It recalculates their CRCs and reads all 128,005,367 pairs. audit.py independently checks multiplicities from Gaussian binomial characters on all two-row partitions, and on all three-row partitions with last part one, in every completed layer. For a second implementation check, place the pinned upstream plethysm.hpp in HEADER_DIR, compile and run

    clang++ -O3 -std=c++17 -I HEADER_DIR reference_check.cpp -o reference_check
    ./reference_check tables 2048

The pinned verification/plethysm.hpp has SHA-256 5378c9e8478382b3d469dfca3090bb2fb353c15b5662c4093e8b9e3bd2318022.

This compares deterministic samples throughout the full rank range to the published unoptimized recurrence with its original modulus. Each generated layer also satisfies the full GL10 representation dimension identity modulo 1,000,000,007.

For a second full-character identity, run the independent principal-specialization checker on the finished source and target.

    clang++ -O3 -std=c++17 character_audit.cpp -o character_audit
    ./character_audit tables/h10-h15.bin 15 10 16
    ./character_audit tables/h15-h10.bin 10 15 16

The checker directly enumerates all partitions in increasing order of their bottom rows. It sums the Schur characters by the Vandermonde formula at (1,37,...,37^9) modulo 2,147,483,647. It independently computes the character on the other side of the identity by grouping monomials of the inner symmetric power by their weight, then counting multisets of these monomials of the prescribed outer degree.

The GMP checker verifies both full dimension identities over the integers and repeats the partition-by-partition comparison using direct enumeration. It divides the equality count between positive multiplicities and zero multiplicities. On a Homebrew Apple-silicon setup, run

    clang++ -O3 -std=c++17 -I/opt/homebrew/include -L/opt/homebrew/lib dimension_audit.cpp -lgmp -o dimension_audit
    ./dimension_audit tables/h10-h15.bin 16 10 tables/h15-h10.bin 16 15

For partitions sharing the last eight rows, the checker first sums the contributions of the top two rows to the Weyl numerator. Its final arbitrary-precision division by the Weyl denominator yields the full dimension. The expected dimension is computed directly as a nested binomial coefficient.

Method

Newton's complete-function identity computes j h_j[h_d] as the sum over i from 1 to j of h_d(x^i) times h_{j-i}[h_d]. For i=1, horizontal-strip predecessors with a fixed tail below row two form a consecutive interval in the chosen order. For i>1, write the shifted rows as beta_r=lambda_r+10-r, with r indexed from one. In a given residue class modulo i, lower its beta coordinates by nonnegative multiples of i with total d steps. Each particle must remain strictly above the next endpoint of the same residue. Sorting the lowered sequence gives a predecessor with the sign of the sorting permutation. Once the last eight moves are fixed, all remaining choices for the two largest particles lie on one line. Whenever these two particles stay above the eight fixed endpoints, increasing the sorted second coordinate by one increases its rank by one. The driver reuses the resulting rank offset and lower-particle permutation sign. Contributions with the predecessor having more than j-i parts vanish.

See Xuyang Peng, section 5.4 and the two reference implementations at commit 351cfd82b8fb782f1cc2dcd7b5f95d450eb471bc.

The residue bound can also be seen directly from the Weyl alternant. Multiplication by h_d(x^i) subtracts nonnegative multiples of i from the shifted output rows, with total displacement id, when extracting predecessors. Fix a residue class and let its original positions be u_1>...>u_s. For a given decreasing list of predecessor positions v_1>...>v_s in that class, the signed sum over assignments is the determinant with entries 1 if v_k<=u_j and 0 otherwise. Its nested rows give determinant one precisely when u_j>=v_j>u_(j+1) for j<s and u_s>=v_s. Otherwise it vanishes. Thus each move is bounded by the next original position of the same residue. Distinct residues never end at equal positions. The remaining sign comes from sorting the full list across residues.

Output partitions sharing rows three through ten are consecutive. The batched recurrence visits moves of the bottom eight particles once for the entire group. Once these moves are fixed, the shifted positions of the first two predecessor particles sum to a fixed number. Caching the signed predecessor coefficient by the second position shares lookups among adjacent outputs. The first-row interlacing constraints and the bounds from congruent particles are enforced independently for each output.

After the source is complete, slice_audit.py checks 230 dimension-weighted source sums against symmetric-group character averages. The sums cover the full second-row-16 slice and the part of the second-row-15 slice with first row at least 25. The character computations use the standard representations of the symmetric groups on nine and ten letters.

https://hexagonmath.org/pdf/2612.00293v1
https://github.com/Galuisss/foulkes-verification/blob/351cfd82b8fb782f1cc2dcd7b5f95d450eb471bc/verification/plethysm.hpp
https://github.com/Galuisss/foulkes-verification/blob/351cfd82b8fb782f1cc2dcd7b5f95d450eb471bc/verification/a8/band-pieri.hpp

This implementation ranks a partition using a small dynamic-programming table of partition numbers, stores input values as modular prefix sums and assigns contiguous rank batches to worker threads. Prefix widths include four guard bits, enough for the sum of at most sixteen consecutive coefficients. Longer cross-block prefixes wrap modulo a power of two. Subtraction in the stored width recovers the needed interval exactly.

Each signed Newton numerator is accumulated modulo 2^128. The true numerator is the nonnegative integer j times the new multiplicity. bounds.py proves each such numerator is smaller than 2^128 at every intermediate degree, so the recovered numerator and its quotient by j are exact. The program checks divisibility and the multiplicity bound at each shape.

For the bound, the sum of squared multiplicities is the number of double cosets of the wreath subgroup. These are row- and column-permutation orbits of square nonnegative integer matrices with the given margins. Burnside's lemma on column permutations bounds the number of orbits of row multisets. bounds.py enumerates the possible cycle types, counts invariant row multisets before the column-margin constraint, and bounds their number separately by deleting the last sorted row. The floor of the square root bounds every multiplicity.

https://github.com/Galuisss/foulkes-verification/blob/351cfd82b8fb782f1cc2dcd7b5f95d450eb471bc/verification/a10/orbit-bound.py

Files and recovery

All finished tables together occupy 6.42 GiB. Completed tables are mapped read-only. Contiguous output is written in batches of at most 16,384 coefficients. Each checkpoint stores the number of committed coefficients, cumulative CRC32 and partial dimension sum. When resuming, the program verifies completed inputs and committed partial output by CRC, then resumes from the saved rank. A partial file can have an uncommitted suffix after interruption, which is discarded. The status of a completed layer is published by a .done receipt. Binary tables contain the cumulative prefix modulo their integer width, with a leading zero. Widths, ranking and file decoding are implemented independently in audit.py for validation.
