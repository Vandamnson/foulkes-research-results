# Two common factors with labelled donors

In [the proof](Proof.md) we propose that a labelled tensor in $(S^b V)^{\otimes m}$ killed by extracting $b-m+2$ common factors, $b\ge m\ge2$, must alternate under donor permutations. This extends the earlier [symmetric result](../two-linear-factors/Proof.md). A binary example shows that alternating tensors really can be lost.

[The prescribed transfer](Marked.md) takes one letter from each donor into the same slot and a further $b-m+1$ from a fixed donor. It detects the entire letter component for $\lambda_2\le b$ except for the rectangle $(b^m)$. Its proof by exchanging wedge entries also gives an alternative to the last section of the first proof.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in labelled_check marked_check
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The first script checks all dominant letter weights for inputs symmetric in a fixed pair at four small parameter choices. It also checks the graph spans through six labels. The second checks the prescribed transfer on full weight spaces in eight examples and the spanning claim on 563 lists of column heights. Both use ranks modulo 1,000,003. The finite checks support the arguments and do not certify the general statements.
