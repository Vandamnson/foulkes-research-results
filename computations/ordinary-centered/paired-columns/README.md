# Paired columns and multiplicity growth in the Foulkes comparison

[18-page paper](output/pdf/Paired-columns.pdf) · [Manuscript](Comparison.md) · [Internal review](REVIEW.md)

Byline-free research draft of 20 December 2026, developed with OpenAI Codex. Independent review and formal verification are pending. The unrestricted ordinary Foulkes conjecture remains open in this work.

## Main proposal

[Theorem 7](Comparison.md#11-a-uniform-first-row-theorem) proposes that for all sufficiently large $b$, simultaneously for every $1\le a\le b$ and every partition $\lambda$ of $ab$,
$$
      \lambda_1\le b+2\quad\Longrightarrow\quad
         [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$
There is no condition on the other rows and no numerical onset. The comparison concerns ordinary characteristic-zero multiplicities. The source has multiplicity at most one under this shape condition.

[Section 9](Comparison.md#9-removing-the-other-row-restrictions) gives the fixed-gap proof. For even $b$ the complementary source is a symmetric power of quadratic forms. Its positive labels are sums of pairs of columns. A sufficiently tall pair can absorb the remainders after grouping the shorter ones. For odd $b$ the exterior square-power character forces a bound on the number of exceptional rows when the last row is bounded.

[Sections 11–12](Comparison.md#11-a-uniform-first-row-theorem) give a polynomial bound for evaluation of covariants of a form of degree $D\ge4$ on $r\ge3$ letters. Corollary 9 proposes that every partition of length $r$ with size divisible by $D$ occurs in the symmetric algebra on the degree-$D$ forms as soon as its last part is at least $(r+D)^B$ for an absolute $B$. [Sections 13–15](Comparison.md#13-even-width-when-the-gap-grows) use this bound and earlier drafts in the repository to obtain the proposed uniform comparison. The [review](REVIEW.md) lists the dependencies.

## A different estimate when both multiplicities can grow

[Theorem 2](Comparison.md#1-a-bound-on-the-first-row-alone) fixes $q=b-a\ge1$ and $h\ge1$. Put $p=h+q$, take $c=b+h+1$ even, and suppose $\lambda_1\le c$. Pad to $a$ parts. If the last $h$ rows have total size at most $\epsilon b$ and the largest deficit below $c$ among the other rows is at most $\epsilon b$, the proposed target gain is a positive constant times $b^\kappa$ for large $b$. Here $\kappa=1$ for $p=2$ and otherwise
$$
                \kappa=\binom{2p}{p+1}-p^2-\binom{2h}{h+1}+1.
$$
Constants depend on $h,q$. The deficits in the other rows can have total size asymptotic to $b$. [Section 10](Comparison.md#10-examples-and-scope) gives examples with both multiplicities unbounded.

## Reproduction

Run from this directory with the repository siblings in place, Python 3.10 or newer, assertions enabled and a shell supporting pipefail. All six checks use the standard library. The coefficient check imports the [mixed formula implementation](../mixed-center/mixed.py) and its [cycle routine](../rectangular-labels/cycle.py).

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in coefficients planes shears binary assembly mixed_layers
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

The paper uses TeX Live with newpx, Python with ReportLab and the [earlier template](../sparse-increments/reading_copy.py). To rebuild the PDF run the following command. Other TeX installations may give a different checksum.

~~~sh
python3 -B reading_copy.py
~~~
