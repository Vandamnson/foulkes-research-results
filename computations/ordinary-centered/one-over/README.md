# One excess box in the second row at adjacent powers

The [draft](Proof.md) proposes the ordinary characteristic-zero Foulkes inequality
$$
           [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
$$
for every $b=a+1$ and every partition of $ab$ with **exactly** $a$ rows and $\lambda_2=b+1>\lambda_3$. The [main argument](Proof.md#1-even-width-and-the-singleton-filtration) works with $\lambda_1-\lambda_2\ge a$ and $b\ge6$. [Section 8](Proof.md#8-removing-the-first-row-restriction) covers the remaining shapes using the earlier transfer arguments and finite calculations. It gives no result for an arbitrary number of omitted rows.

The proof complements the tail in the centered model and compares two joint kernels of derivatives. One of the intermediate maps has an actual one-dimensional kernel over a function field. The first weight of its primitive polynomial generator excludes that kernel at the types under consideration.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in forms ordinary boundary recursion
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The exterior tests check example ranks and kernel identities. The ordinary Newton calculation checks every full-height type in the statement for $3\le a\le6$. The mixed character calculation checks both boundary shapes at every width from 5 to 22. The final check reads the recorded boundary output and recomputes the multiplicities using the [mixed recursion](../mixed-center/mixed.py), which imports the [cycle calculation](../rectangular-labels/cycle.py) and its [packed coefficient routine](../rectangular-labels/packed.py). Keep the repository directories together. All calculations use integer arithmetic or the indicated finite field.
