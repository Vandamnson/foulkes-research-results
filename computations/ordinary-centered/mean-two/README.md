# Ordinary Foulkes for tails averaging at most two boxes

The [main argument](Proof.md) proposes the ordinary comparison at every pair $1\le a\le b$ when the partition $\nu$ after deleting the first two rows satisfies $|\nu|\le2\ell(\nu)$. Both the degree gap and the largest part of $\nu$ can grow arbitrarily.

* [The case below two](GeneralRow.md) allows many starting indices in the centered multiplicity. Their signed contributions are handled by a [binary character comparison](GeneralPair.md).
* [The case of equality](EqualMean.md) uses a separate calculation at the smallest site count, a [restriction on centered shapes](Strip.md), and [interval estimates](EqualMoment.md) for the remaining scalar terms.
* [Mixed increments](FreeMixed.md) gives a stronger comparison for three subfamilies with a free decomposition. The hypotheses in this last statement are separate from the condition on the average.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in edge_moments edge_small general_pair edge_interval shift_check mixed_check
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

Run from a checkout containing the neighboring directories. The finite steps in these arguments are as follows.

* [general_pair.py](general_pair.py) gives the [finite binary comparisons](general_pair.txt), using the [range certificates](../all-occupied/ranges.py), [Gaussian arithmetic](../odd-exterior/gaussian.py) and [exception list](../adjacent-twists/spectrum.txt).
* [edge_small.py](edge_small.py) checks [157 adjacent comparisons](edge_small.txt) by [ordinary Weyl extraction](../root-contraction/involution.py), using [binary characters](../root-contraction/cluster.py), [Weyl strips](../common-roots/full.py) and [weight routines](../common-roots/weights.py).
* [edge_moments.py](edge_moments.py) and [ranksweep.py](ranksweep.py) give the [finite moment tests](edge_moments.txt). The final 13 lines cover the five exceptional shapes and site counts for each $19\le m\le31$.
* [edge_interval.py](edge_interval.py) evaluates exact rational enclosures over $0\le1/m\le1/32$. The [reported margins](edge_interval.txt) are rounded down to thousandths. All comparisons use the unrounded rational numbers.

Two additional tests are supplementary. [shift_check.py](shift_check.py) combines [negative twists](../neighboring-tails/neighbors.py) computed by [direct extraction](../hook-generators/residue.py) with the centered increments from cycle traces, and [tests the recurrence](shift_check.txt) including cases with more than one positive increment. [mixed_check.py](mixed_check.py) computes the ordinary multiplicity at each of the four corners in [six examples with all indicated orders and second rows](mixed_check.txt).

The earlier drafts cited by the proofs have their own dependencies, review records and checks.
