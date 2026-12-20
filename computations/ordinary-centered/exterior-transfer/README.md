# A reverse transfer for the ordinary Foulkes comparison

[Six-page paper](output/pdf/Exterior.pdf) · [Argument](Exterior.md) · [Internal review](REVIEW.md) · [Centered frames](../centered-jets/Jets.md)

Byline-free research draft of 20 December 2026 developed with OpenAI Codex. Independent mathematical review and formal verification are pending. The unrestricted ordinary characteristic-zero conjecture remains open.

## Comparing via the relations

Consider adjacent degrees $b=a+1$ and partitions with $a$ rows and last part one. Removing a determinant gives an input $X$ and a quotient $E/jJ$ as output. The simultaneous derivative $D:X\to E$ is injective. We use a self-adjoint operator $L$ built from inverses of two-site transfers. The map $Lj$ sends the relation space $J$ into the orthogonal complement of $DX$. Whenever this reverse map is injective on a type, the ordinary comparison holds there. [Section 3](Exterior.md#3-inverting-a-single-transfer) turns this into an explicit map from input to quotient.

The main result concerns every $a\ge4$ and $\dim V\le a+1$. If $Lj$ kills a nonzero tensor in $V\otimes\bigwedge^{a+1}(\operatorname{Sym}^{a-1}V)$, the exterior factors together require **at least $a+3$ independent forms**. [Section 5](Exterior.md#5-a-smallest-support) proves this without enumerating partitions. [Section 6](Exterior.md#6-rank-and-scope) deduces a rank bound and exhibits failures beyond the stated hypotheses.

This leaves open whether a relation with larger support can defeat the construction. A failure of this particular map would still leave other maps available.

## What the checks measure

* [reverse.py](reverse.py) checks the inverse formula, the pair coefficients and the vanishing of $D^*Lj$ on whole balanced weight spaces. In the $a=5$ calculation on three letters, $Lj$ has rank 384 on 384 columns. Compressing to $j^*Lj$ loses five dimensions. The ranks in [reverse.txt](reverse.txt) use modular lower bounds and null vectors checked over the integers.
* [support.py](support.py) imposes the raising equations together with the evaluation formula on all upper triangular stable monomial supports of the two relevant sizes for $4\le a\le12$. It checks both boundary examples. See [support.txt](support.txt).
* [gradient.py](gradient.py) tests the necessary gradient equation at donor degree $c=a$, before any output averaging. [gradient.txt](gradient.txt) records labeled, symmetric and alternating calculations. In these tested weights the kernel equals the marked image. No general sufficiency assertion is used in the paper.

## Reproduction

Use Python 3 with NumPy and assertions enabled. The recorded results used Python 3.13.5 and NumPy 2.3.1. Run from this directory.

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in reverse gradient support
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

To regenerate the reading copy run `python3 -B reading_copy.py` with TeX Live. [The generator](reading_copy.py) uses the [earlier TeX header](../sparse-increments/reading_copy.py). PDF bytes can vary with the TeX installation.
