# A mixed contraction comparison at every gap

[The proof](Proof.md) proposes the ordinary Foulkes comparison for every $b>a$ and all sufficiently large $a$ when
$$
           \lambda_2\le a+\frac{\sqrt a}{\log^3(2a)},\qquad
                 \sum_{i\ge2}(\lambda_i-a-2)_+\le\frac a{200000}.
$$
There is no parity, height or tie restriction. The onset is asymptotic.

This treats the even parameters at gaps one and two that required an extra hypothesis in the [moving-column comparison](../past-column-two/Proof.md), in the stated second-row range. The [mixed contraction lemma](Cutoff.md) proves positivity after cutting off the site degrees. [Two profile estimates](Profiles.md) bound the first row and supply the comparison on large profiles. The remaining profiles use orthogonal invariants on two letters and a branching identity that only needs a bound on the longest exceptional row.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in cutoff orthogonal branching
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [cutoff.py](cutoff.py) checks the local commutator and its scalar bounds. It also computes exact one-coordinate moments by interlacing and tests the signed bound at $\exp(t)=101/100$.
* [orthogonal.py](orthogonal.py) compares the original Weyl and contraction coefficients with the two-letter invariant calculation in positive rank three and negative rank two. In each cutoff example it also records one disagreement beyond the sufficient range of (4).
* [branching.py](branching.py) checks the assignment of summands, the use of spare degrees, and the final branching formula on irreducibles. Disagreements when the first-part bound is dropped are counted separately.

These are finite tests of the ingredients. The proof of the large-parameter result is mathematical.
