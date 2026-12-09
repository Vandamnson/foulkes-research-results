Streamed ordinary Foulkes comparison at (10,16)

This directory computes the ordinary Schur multiplicity inequality in
degree 160. There are 210,440,370 partitions with at most ten parts.
All longer partitions have zero source multiplicity by the Pieri rule.
The complete result is written to streamed/result.txt after every rank
has been compared and both full dimension and character identities pass.

The read-only target prerequisites h_j[h10] for 0<=j<=15 come from
the adjacent certified (10,15) calculation. The only new coefficient
files are h_j[h16] for 0<=j<=9, which total 695,308,970 bytes. The two
final sequences are computed in matching blocks of 16,384 ranks and
compared in memory. The last block can be shorter. On this Mac, run

    sh run.sh 6 > run.log 2>&1

Running the same command again resumes the final calculation. The new
directory lock prevents concurrent writers. The driver opens the previous
case's tables read-only. The compiler is clang++ with C++17. The exact and
cryptographic audits use Homebrew GMP and OpenSSL, respectively.

The 26 precursor-table files used in this run are identified in
inputs.sha256. Their bytes can be checked with shasum -a 256 -c inputs.sha256.

The pair of hashes for each block uses its raw unsigned 128-bit
multiplicities in little-endian order. Every manifest row records
the starting rank, count, two hashes, the optional upstream sample,
two integral Weyl-numerator sums, two character sums modulo
2,147,483,647 and five comparison counts for each positive length.
The categories are both zero, equal positive, target only, strict
with positive source, and violations. The last field is SHA-256 of
the hexadecimal preceding chain value, a space, and the row payload.
The initial chain value is SHA-256 of the ASCII text Foulkes-stream-v1-16.
Only a complete newline-terminated row commits a block. Restart
authenticates the existing chain and reconstructs all running totals.
An incomplete trailing line can be recomputed from the retained inputs.

The coefficient kernel extends the signed-strip Newton computation
of the (10,15) case to weight 160. The original source file is identified
by the hash in engine.hpp. Input layers keep their prior layouts. The
new source uses five guard bits because each horizontal-strip interval
has at most 17 coefficients. The maximum source and target coefficients
are bounded by 37366790574459834862467 and
6914683243761797449986502735764955326 respectively. The two Newton
numerators have at most 79 and 127 bits. All intermediate bounds are
checked by controls.py, with the double-coset argument in the previous
case's bounds.py. The partition index fits a signed 32-bit integer.

The streaming auditor uses a separate bottom-row partition traversal.
It sums exact Weyl dimensions with GMP and Schur specializations at
(1,37,...,37^9) modulo 2,147,483,647 for all ranks. At completion these
sums must agree with both nested binomial dimensions and both symmetric
power characters. verify_manifest.py reads every committed row in
Python, independently counts partitions by length and computes the
expected specialized characters by Gaussian binomials and Newton's
identity. For a read-only partial progress query, run

    python3 verify_manifest.py streamed/blocks.txt --partial

The controls also replay thirteen blocks against both old coefficient
tables and reproduce the old exhaustive comparison and exact checksums.
The separate precursor_characters.py program checks the principal
specialization of every new source precursor. To verify deterministic
final samples against the original unbatched recurrence, supply the
pinned upstream header described in ../ordinary-1015/full/README.txt.

    python3 build_reference.py /path/to/plethysm.hpp
    ./raw107 ../ordinary-1015/full/tables tables streamed/blocks.txt
    ./raw31 ../ordinary-1015/full/tables tables streamed/blocks.txt

The checks use the relatively prime Mersenne moduli 2^107-1 and 2^31-1.
Their product exceeds the proved coefficient bound for both sides. The
second build substitutes only the modulus in the pinned upstream header.
Each check also samples, or exhausts, every new positive-degree source
precursor. To re-evaluate entire final blocks with a different worker
count and compare their recorded hashes, run

    ./stream 16 ../ordinary-1015/full/tables streamed 2 recheck

Append a zero-based block index to recheck a particular block. Individual
coefficients can also be recovered from the retained precursors at any
time. For example, the rectangle below has ten parts and total degree 160.

    ./stream 16 ../ordinary-1015/full/tables streamed 1 lookup 16,16,16,16,16,16,16,16,16,16

A determinant twist gives an independent exact check on the last
6,292,069 source coefficients. In the Cauchy decomposition with GL(j),
the multiplicity in h_j[h_d] is the dimension of the S_j-invariants
in the weight (d,...,d) of the corresponding Schur module. Tensoring
by det^6 shifts every one of its j rows and every weight coordinate
by six. The determinant has even exponent, so the symmetric-group
action on this weight space is unchanged. Hence each coefficient of
h_j[h16] with j-th row at least six equals the h_j[h10] coefficient
after subtracting six from each of the first j rows. This bijection
preserves the order of the entire final rank interval. The following
command checks every such stored precursor coefficient and reconstructs
the final source block hashes from the previously certified h10[h10].

    ./stream 16 ../ordinary-1015/full/tables streamed 1 determinant

At the final rank the rectangle (16^10) has source 1. Its target
equals the coefficient of (16^6) in h16[h6]. In GL(16) the two
rectangular Schur modules are dual after a det^16 twist, so their
balanced weight spaces correspond, with trivial permutation sign.
The degree-96 GL(6) calculation can be repeated independently with
the pinned upstream header. Every predecessor remains in the 6-by-16
rectangle because lowering and sorting cannot increase a sorted part.

    clang++ -O3 -std=c++17 -I HEADER_DIR rectangle.cpp -o rectangle
    ./rectangle
