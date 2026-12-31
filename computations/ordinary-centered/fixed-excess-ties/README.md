# A fixed excess and a bound through the column a + 3

The [draft](Proof.md) proposes $[s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a]$ whenever $\lambda_2\le a+3$, for all sufficiently large $a$, all $b>a$, and all heights. Both parities are included. For any fixed $s\ge2$ it also gives the comparison at $\lambda_2=a+s$ if at least $a^{1/2+\epsilon}$ rows after the first attain $\lambda_2$, with $\epsilon>0$ fixed.

The [marker argument](Promotion.md) uses several determinant insertions and a filtration by high degrees. A [weight estimate](Lemma.md) controls the loss from symmetrizing or alternating groups of sites at a common degree. The argument uses earlier research drafts, including a [quarter-area bound](../mixed-quarter/Proof.md) for the corollary. The onset is asymptotic, with no practical numerical threshold.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in orbit weights profiles casimir
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* The [orbit](orbit.py) and [weight](weights.py) checks are described in [the weight estimate, §7](Lemma.md). The latter includes small inputs where the output multiplicity is smaller than the input.
* The [profile check](profiles.py) verifies the marker recurrence, sizes, ordered degree margins, shifts past the top degree and reverse records for synthetic lists. The data in [its transcript](profiles.txt) test the bookkeeping without imposing the asymptotic thresholds or requiring an actual failure of Foulkes.
* The [operator check](casimir.py) forms the sum of cross terms directly on monomials in two, three and four sites. It verifies the predicted annihilator on each weight space and determines the eigenvalue multiplicities by traces against the Pieri and branching rules. See [its transcript](casimir.txt).

These finite tests cover ingredients of the proof. They do not establish any asymptotic claim.
