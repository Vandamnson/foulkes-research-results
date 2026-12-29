# A bound at the fourth part from the end for adjacent powers

The [draft proof](Proof.md) proposes absolute constants $A,L$ for which the ordinary adjacent inequality holds at $a\ge A$ whenever $\lambda_{a-3}\ge L$, padding to $a$ parts. It bounds the order of nonzero products of ternary omission operators at failures. The proof uses sampling after splitting high-degree columns and a simultaneous coefficient construction for mixed derivatives whose weights can cancel. The constants are nonexplicit.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in sampling leibniz receivers center_steps
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The sampling examples and the product-rule checks test the combinatorial calculations in Sections 2–3. The receiver enumeration covers the six rows with centers and the separate bounded-degree case. The last check covers donor order and the equality cases. The programs use exact arithmetic. None of the checks establishes the orbit-extension theorem, the invariant-theoretic degree bounds or the representation-theoretic implications by enumeration.
