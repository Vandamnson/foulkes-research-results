# Separating one letter in the Foulkes transfer

[Seven-page paper](output/pdf/Signature.pdf) · [Argument](Signature.md) · [Internal review](REVIEW.md) · [Earlier reverse transfer](../exterior-transfer/Exterior.md)

Byline-free draft of 20 December 2026 developed with OpenAI Codex. Independent review and formal verification are pending. The ordinary conjecture remains open in this project.

## What the paper proves

At adjacent degrees and last part one, the [determinant reduction](../exterior-transfer/Exterior.md#2-removing-a-determinant) gives two sufficient tests for the ordinary comparison. They concern the same self-adjoint operator $L$ on $C\otimes\bigwedge^a B$, where $B=\operatorname{Sym}^{a-1}V$ and $C=\operatorname{Sym}^a V$.

Here the first slot $C$ is unrestricted. We prove injectivity on $C\otimes\bigwedge^a K$ in two settings.

* [Separating one letter](Signature.md#3-an-explicit-large-subspace) gives explicit monomial spaces $K$ with no common factor and dimensions approaching one third of $\dim B$ when $\dim V=a-1$. Injectivity follows for a general space of the same dimension.
* [The signature argument](Signature.md#4-the-compression-at-a-power-of-one-letter) covers $K=f\operatorname{Sym}^t V$ for every nonzero $f$ of degree $a-1-t$ when $3t\le a$. It also treats symmetric factors shared by the slots. [Section 5](Signature.md#5-changing-the-factor-and-testing-the-sign) exhibits a family where the sign changes outside the hypotheses.

The fraction in the first statement measures available forms. It gives no fraction of partitions solved. The example of a whole type in [Section 6](Signature.md#6-how-this-bears-on-ordinary-foulkes) concerns a long first row range already studied. The unresolved issue is cancellation between different spaces. [Section 7](Signature.md#7-one-equation-without-inverses) translates it into one equation involving a two-slot transfer and an orthogonal projection.

## Exact checks

* [signature.py](signature.py) constructs the compressed form in two ways. It checks both signs on entire weight blocks by integer elimination. [Results](signature.txt) include a failed sign test outside the range.
* [unrestricted.py](unrestricted.py) keeps every first-slot monomial and uses the full target. [Results](unrestricted.txt) include a 17,640-column rank certificate, sign reversal checks, an actual small kernel and the density calculation.
* [projection.py](projection.py) builds the new equation directly and compares it to the inverse sum on two complete weights. [Results](projection.txt) include a common nullity of three.

Use Python 3 with NumPy and assertions enabled. The scripts import the [previous two-slot computation](../exterior-transfer/reverse.py). The recorded runs used Python 3.13.5 and NumPy 2.3.1.

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in signature unrestricted projection
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

To rebuild the PDF run `python3 -B reading_copy.py` with TeX Live and ReportLab. [The generator](reading_copy.py) reuses [the project header](../sparse-increments/reading_copy.py). PDF bytes may vary with the TeX installation.
