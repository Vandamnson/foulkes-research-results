# A square multiplicity and arbitrary deficit tails

Read the [main theorem](Proof.md) and [internal review](REVIEW.md). For $b=a+1$ let $g=\sum_{i<a}(b-\lambda_i)_+$. The draft proposes the ordinary inequality when $b\ge21g+4$. Independent mathematical review and formal verification are pending.

The even-width proof uses a [projection for an arbitrary tail](Projection.md), [several tall determinants](Words.md) and [binary order separation](Binary.md). It [computes the kernel](Kernel.md) and [places its character inside the square increment](Increment.md). The argument is uniform. The computations below are checks.

* [Size estimates](corners.txt), [binary orders](orders.txt) and [complementing all choices](switch.txt).
* [Positive formula against actual increments](increments.txt) and [the loss against Pieri](loss.txt).
* [Two character calculations at the threshold](example.txt) for the partition $(94,46^{42},44)$ with $a=45$, $b=46$.

Use Python 3.10 or later with assertions enabled and the repository layout intact. The scripts import [the symmetric mixed formula](../hook-projection/small.py) and [the Schur recursions](../three-groups/finite.py), which use [the Newton transitions](../linear-output/characters.py). No external packages are required. Run in this directory

```sh
set -eo pipefail
for name in corners orders switch increments loss example
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```
