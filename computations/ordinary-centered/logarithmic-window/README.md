# A logarithmic window for the ordinary Foulkes comparison

[The proposed theorem](Proof.md) requires every failure with $\lambda_3\le a$ at large $a$ to satisfy
$$
   b-a+M+(a-\lambda_3)+(\lambda_2-a)/a=O(\log a).
$$
Here $M$ is the total distance of the padded rows three through $a$ from a median, divided by $a$. For $b-a+M=O(\log a)$ the bound on $\lambda_2-a$ also holds at arbitrary $\lambda_3$. There is no numerical onset. The argument uses earlier project drafts.

The [matrix estimate](Barrier.md) supplies the [joint projection argument](Gram.md). [Assignments](Schedules.md) are used in both the [small-excess](Small.md) and [large-excess](Large.md) proofs.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in barrier_check schedule_check interpolation_check nested_check
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Matrix tests](barrier_check.txt) use exact arithmetic for conditional second moments, deletion paths with and without a pinned index, the coupling up to the first threshold, complex Gaussian moments of highest polynomials, and exponential bounds. The small exhaustive tree checks the necessary denominator directly in a relaxed parameter range. The larger example groups repeated matrices.
* [Assignments](schedule_check.txt) use a finite set of geometric levels and deterministic time lists. They test the two decoders and reserved capacities, without estimating the probability that the random design works.
* [Interpolation](interpolation_check.txt) evaluates the permutation tests on integer matrices, checks Weyl dimension ratios and tests the two families from Section 4. Decimal logarithms select example parameters. Shape and dimension checks are exact.
* [Nested projections](nested_check.txt) check the binary budgets, the residual multigraph with a combined vertex, inversion in a truncated polynomial ring and extraction of the two deficient sets and marked labels. Decimal logarithms select parameters for the budget test.

These finite checks test individual claims. They do not certify uniform asymptotic estimates, the representation-theoretic construction as a whole, or the earlier inputs.
