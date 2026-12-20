# Removing the tangent directions in Foulkes transfer

[Twelve-page paper](output/pdf/Tangent.pdf) · [Proof](Tangent.md) · [Internal review](REVIEW.md) · [Earlier linear presentation](../cartan-relations/Presentation.md)

Research draft of 20 December 2026 developed with OpenAI Codex. Independent mathematical review and formal verification are pending. The unrestricted ordinary Foulkes conjecture remains open.

## A uniform comparison

Let $2\le a\le b$ and $\lambda\vdash ab$. Let $p=ab-\lambda_1$ count boxes below the first row and $t=p-\lambda_2$ count those below the second. [Theorem 1](Tangent.md#1-a-bound-for-the-canonical-kernel) proposes injectivity of the canonical map on the entire type $\lambda$ if either

$$
                p\le 2b-a+3\qquad\text{or}\qquad 2p+t\le6b-4a+9 .
$$

This gives the ordinary characteristic-zero comparison in these ranges, at every height. The bounds come from a restriction on a single transfer and a separate argument at the square.

* [Theorem 2](Tangent.md#2-one-multiplication) uses $W=S^a V^\vee$ and $K_n$, the kernel of the canonical map $S^a(S^n V^\vee)\to S^n W$. Fix independent letters $x,y$ and set $A=x^{a-2}(xV^\vee+yV^\vee)$. For every $n\ge a$, extracting one letter from each slot and projecting away from $A$ gives an injection $K_n\to(W/A)\otimes K_{n-1}$. This is equivariant for the group preserving the ordered flag. The quotient removes $2\dim V-1$ directions.
* [Corollary 4](Tangent.md#6-iteration-and-the-ordinary-comparison) excludes ranks one through three for nonzero kernel vectors. This resolves the two-equation rank-two question from [Section 11 of the earlier draft](../strip-relations/Strips.md#11-what-would-a-defect-of-rank-two-look-like). It strengthens the estimates for small ranks in [the abstract module argument](../cartan-relations/Cartan.md#9-an-interpolation-bound-for-every-rank) by using the actual slot derivatives.
* [Proposition 5](Tangent.md#7-four-marked-labels-at-the-square) removes the first remaining degree at the square. The proof inverts the change from elementary symmetric products to distinct-slot sums. The two scalar coefficients are explicit functions of a harmonic number. The [calculation](Tangent.md#8-computing-the-two-coefficients) includes all intermediate set partitions.
* [Theorem 6](Tangent.md#9-arbitrarily-many-pairs) treats the line $p+\lambda_2=2b+2$. The only possible kernel profile there has $c=\lambda_2$ singletons and $j=b+1-c$ pairs. For every fixed $j$ and sufficiently large $b$ the matrix on pairings is invertible, uniformly in $a\le b$. No effective onset or uniformity in $j$ is asserted.

## Reproduction

The scripts use exact arithmetic. Tests used Python 3.13.5 and SymPy 1.14.0. Run in this directory within the repository. The complete partition inversion is the slowest check.

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in square slots identities boundary matchings inversion
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

* [square.py](square.py) reconstructs a genuine highest kernel vector in four letters. [Transcript](square.txt)
* [slots.py](slots.py) checks both projected transfers, the high-degree reduction, the initial weights and a failure below the degree threshold. [Transcript](slots.txt)
* [identities.py](identities.py) tests the repeated polarization, slot recurrence and adjoint highest equations. [Transcript](identities.txt)
* [boundary.py](boundary.py) builds all block patterns on at most eight labels, proves the Laurent table identities symbolically and simplifies both sums in the paper. [Transcript](boundary.txt)
* [inversion.py](inversion.py) uses a separate calculation on labeled partitions with no limit on the number of merges. [Transcript](inversion.txt)
* [matchings.py](matchings.py) computes the two-pair and three-pair matrices from finite factorial series. [Transcript](matchings.txt)

The slot tests use [flags.py](../averaged-pairs/flags.py) and its import [characters.py](../sum-bound/characters.py). The [PDF builder](reading_copy.py) uses the [common header](../sparse-increments/reading_copy.py). Run `python3 -B reading_copy.py` with ReportLab and pdfLaTeX including the newpx fonts to regenerate the reading copy.
