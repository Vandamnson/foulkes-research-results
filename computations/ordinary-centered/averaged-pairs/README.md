# A filtration for averaged Foulkes transfers

[Eight-page paper](output/pdf/Averaging.pdf) · [Argument](Averaging.md) · [Internal review](REVIEW.md) · [Earlier rank test](../pieri-cuts/Pieri.md)

Byline-free research draft of 20 December 2026 developed with OpenAI Codex. Independent mathematical review and formal verification are pending. The unrestricted ordinary Foulkes conjecture remains open.

## The question

Can a single family of equivariant maps keep its rank when all output slots are symmetrized? Give each intermediate partition its own weight. Order those partitions by the monomials of the extracted factor. As each new partition enters, project its multiplication columns perpendicular to those from the earlier ones.

* [Theorem 1](Averaging.md#2-one-order-on-the-multipliers) adds ranks from the successive spaces. The proof allows an independent matrix at each intermediate partition. [Lemma 5](Averaging.md#6-a-single-parameter-across-an-arbitrary-gap) gives a bound even for fixed matrices using scalar powers of a single parameter. The proofs apply simultaneously to every highest weight.
* [The first two terms](Averaging.md#3-two-exact-contributions) have exact formulas. [Theorem 3](Averaging.md#4-a-bound-at-every-step) bounds every other term by earlier products and correction terms. A two-letter example shows why it is incorrect to drop the corrections. A separate algebra example shows why one cannot assume the successive multipliers form a regular sequence.
* [Theorem 4](Averaging.md#5-compatibility-with-the-canonical-map) imposes compatibility with the canonical map. The second correction under this constraint measures failure of divisibility in the image of the polynomial algebra. The ordinary conjecture allows the free matrices of Theorem 1.
* [Theorem 6](Averaging.md#6-a-single-parameter-across-an-arbitrary-gap) transfers the first two contributions across any gap in one operation. For $a\ge3$ the scalar construction starting at the square is injective on the entire type $(ab-a-1,a+1)$. At $b=a+1$ this includes the [earlier loss under averaging](../common-refinements/Refinements.md#4-a-vector-lost-and-recovered). Ordinary equality for binary inputs is classical.

The open issue is a comparison of the successive product ranks. Pointwise domination would suffice. The preceding subset test still applies if some of the steps do not match.

## Reproducing the checks

Use Python 3.10 or newer, with assertions enabled. The computations use only the standard library and [the earlier character counter](../sum-bound/characters.py). They were run under Python 3.13.5.

* [flags.py](flags.py) forms the highest tensors with their last monomial bounded, multiplies them in the two algebras and checks the formulas against integer character calculations. [Transcript](flags.txt)
* [divisibility.py](divisibility.py) evaluates the algebra map on monomials and checks the two descriptions of the second correction, including an example where it is nonzero. [Transcript](divisibility.txt)
* [binary.py](binary.py) evaluates the weighted transfers in rational arithmetic. It checks the adjoint identity, the ranks on the inherited weights and the effect of scalar weighting in a known singular example. [Transcript](binary.txt)

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in flags divisibility binary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

Run `python3 -B reading_copy.py` with TeX Live and ReportLab to rebuild the paper. The [typesetting script](reading_copy.py) uses the [earlier TeX header](../sparse-increments/reading_copy.py). PDF bytes can vary across installations.
