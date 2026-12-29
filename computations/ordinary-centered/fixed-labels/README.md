# The third part from the end at adjacent powers

The [draft](Proof.md) proposes that for $b=a+1$ the ordinary comparison holds for all sufficiently large $a$ once $\lambda_{a-2}$ passes an absolute threshold. Both last rows can vanish. The proof uses the [parity and row argument](../isolated-edges/Proof.md) to control factors on fixed labels, then applies a determinant identity to the remaining slots. Neither threshold is effective here.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in seven shuffle
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The first check expands every receiver and mark set in the seven-triple test, then verifies the specified rational span memberships. The second checks the auxiliary marks and expands the determinant shuffle on generic entries through size five. The proof of that identity for arbitrary size is in Section 6. These are local checks. They do not certify the asymptotic or representation-theoretic arguments.
