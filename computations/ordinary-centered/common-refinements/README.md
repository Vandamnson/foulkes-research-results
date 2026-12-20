# Common refinements and an obstruction to averaging in Foulkes transfers

[Seven-page note](output/pdf/Refinements.pdf) · [Argument](Refinements.md) · [Internal review](REVIEW.md) · [Earlier permutation transfer](../forest-transfer/Transfer.md)

Byline-free research draft of 20 December 2026 developed with OpenAI Codex. Independent review and formal verification are pending. The ordinary characteristic-zero Foulkes conjecture remains open.

## What survives the common space

For $2\le a\le b$ take partitions of $N=ab$ letters into $a$ blocks of size $b$ on the input side and $b$ blocks of size $a$ on the output side. Map both permutation modules into functions on common refinements by incidence. [Section 2](Refinements.md#2-reconstruction-from-common-refinements) gives an injective map on each side even after retaining only refinements with at least $a$ parts of size $a$. The map from one endpoint to the other still involves a projection.

## A singular transfer and a rank gain

For $a\ge3$, $b=ha+1$ and $h\ge1$, the transfer $T_h$ that keeps the maximum number $ha$ of whole blocks kills a copy of type $(N-b,b)$. The very next coefficient, with one fewer whole part in the refinement, carries that copy outside the entire old image. For a nonzero leading multiple of $T_h$ and strictly positive invariant weights at the next level, [Section 4](Refinements.md#4-a-vector-lost-and-recovered) gives the generic rank bound on labeled partitions

$$
      \operatorname{rank} A(\epsilon)
       \ge \operatorname{rank} T_h+\binom N b-\binom N{b-1}.
$$

Here the power of $\epsilon$ records how far the number of whole parts falls short of $ha$. This uses an independent parameter. It leaves open full rank both for the new family and for the earlier specialization with one parameter per cycle count.

[Section 5](Refinements.md#5-a-correction-compatible-with-the-canonical-map) gives a different correction $E_l$ by exchanging two letters. For every real linear combination $R$ of the retained-block maps $T_l$ and the exchanges $E_l$, the ordinary target accommodates $C+iR$ with kernel $\ker C\cap\ker R$, where $C$ is the canonical map. The particular vector in the obstruction is already detected by $C$. It illustrates what goes wrong in the auxiliary transfer. It supplies no evidence of failure for the ordinary comparison.

## Reproduction

Use Python 3.10 or later with assertions enabled. The four mathematical checks use the standard library. The last check takes the longest because it enumerates all the tables with ordered input blocks in its examples.

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in incidence projection binary tables
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

* [Incidence](incidence.py) checks the signed reconstruction on labeled sets and the leading coefficient for fixed whole blocks. See [output](incidence.txt).
* [Projection](projection.py) solves the raising equations over the rationals and compares all coefficients with the integral. It also checks the moment recurrence. See [output](projection.txt).
* [Binary matrices](binary.py) computes the ranks of three adjacent transfers on one binary weight. See [output](binary.txt).
* [Intersection tables](tables.py) checks the two leading levels, the signed cycle deformation and symmetry of the cross products. See [output](tables.txt).

To rebuild the PDF, use Python with ReportLab, the [sibling TeX template](../sparse-increments/reading_copy.py) and TeX Live with newpx. Run `python3 -B reading_copy.py`. A different TeX installation may produce a different checksum.
