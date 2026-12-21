# Four auxiliary slots in ordinary Foulkes multiplicities

[Eight-page paper](output/pdf/Auxiliary.pdf) · [Proof in text](Auxiliary.md) · [Internal review](REVIEW.md) · [Exact examples](example.txt)

Research draft of 21 December 2026. The arguments await independent mathematical review. The ordinary conjecture remains open.

## Result

[Theorem 1](Auxiliary.md#1-the-finite-comparison) gives an explicit test for injectivity of the averaged one-letter transfer at $b=a+1$. It covers some partitions with one missing row, including the [family in Section 7](Auxiliary.md#7-a-family-approaching-one-half) with $\lambda_2/a^2\to1/2$ and positive source multiplicity. The [previous two tests](../one-free-slot/Independent.md#1-the-comparison) for this height required a residual second row below $(a+1-t)^2/4$. An [asymptotic draft](../quadratic-second/Second.md#1-result-and-outline) already addresses the multiplicity inequality for positive limiting second-row share. The added conclusions here are a finite criterion, control of a specific map and the auxiliary kernel calculation.

[Theorem 2](Auxiliary.md#2-the-auxiliary-problem) treats a distinguished slot of degree $n+2$ and $N$ symmetric auxiliary slots of degree $n$. Give one letter from the distinguished slot to an auxiliary slot and symmetrize that pair. At $N=2$ the entire kernel has an explicit Schur decomposition. At $N=3$ its binary part is precisely the invariant space for the special linear group. At $N=4$ a kernel vector requires at least $\lceil n/3\rceil$ letters outside any given plane. Thus the binary kernel is zero. The paper makes no claim of unrestricted injectivity at $N=4$.

## Reproduction

Use Python 3.10 or newer with assertions enabled. The mathematical checks use the standard library and two earlier project files for the small direct counts, [multiplicities.py](../marked-interpolation/multiplicities.py) and [characters.py](../sum-bound/characters.py). The optional PDF build uses pdfLaTeX, ReportLab and the [shared header](../sparse-increments/reading_copy.py).

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in kernel plane example cycles
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
python3 -B reading_copy.py
~~~

* [Kernel ranks](kernel.py) use exact integer elimination in sorted weight spaces. [Output](kernel.txt)
* [Plane projection](plane.py) tests the two successive coefficient bounds on full admissible monomial spaces. [Output](plane.txt)
* [Family and ordinary multiplicities](example.py) check the parameters and use multiset generating functions. At $(a,b)=(72,73)$ and $\lambda=(2880,1962,6^{69})$ the ratio $T/S$ lies between 887763 and 887764. [Output](example.txt)
* [Cycle sums](cycles.py) recompute all four large integers by a separate recurrence using the same [mixed character identity](../mixed-center/Mixed.md). [Output](cycles.txt)
