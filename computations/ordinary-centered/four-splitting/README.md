# Splitting tails beginning with two fours

The [proof draft](Proof.md) treats $\lambda=(A,B,4^u,3^v,2^w,1^f)$ with $u\ge2$ in the ordinary characteristic-zero Foulkes comparison.

* The occupied series splits into free terms and one explicit correction for tails with all rows even. The last possible degree occurs only at $f=0$ and $u-w=1$ or $3$. A generator at the next site count compensates for it at every gap.
* When $v+f>0$ the [ordinary comparison](Proof.md#8-ordinary-multiplicities) follows for every gap at least two and for unequal leading rows at the adjacent gap. Odd $v+f$ also covers the adjacent gap in full. The proof leaves the all-even tails and part of the adjacent equal-row problem open.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later, assertions enabled. The Python checks use the standard library and the neighboring research directories.

```sh
set -eo pipefail
for name in positive splitting partner
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

[partner.py](partner.py) computes the terms of (9) and the numerator used in the two polynomial tests. [positive.py](positive.py) is part of the proof of Lemma 5. Its [output](positive.txt) lists the dimensions of the parameter sets and the least values at their origins. It also tests the cleared formulas against ordinary character arithmetic at small parameters.

The [partner checks](partner.txt) compare (9) with a [direct extraction from occupied sites](../neighboring-tails/neighbors.py) using [the Euler alphabet](../hook-generators/residue.py). [splitting.py](splitting.py) instead inverts both series on actual ordinary multiplicities. It uses the [character operations](../neighboring-tails/characters.py), [binary characters](../root-contraction/cluster.py), [ordinary Weyl extraction](../root-contraction/involution.py) and a small [cycle check](../common-roots/full.py), with the latter modules also importing [weights](../common-roots/weights.py). It checks 457 generator degrees across 14 tails, including the correction and both last-degree patterns. See [the site ranges](splitting.txt). These tests of the formulas are supplementary. The comparison also invokes earlier drafts with their own computations.
