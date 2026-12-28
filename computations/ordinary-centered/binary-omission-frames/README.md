# A squarefree Pieri projection and the adjacent Foulkes transfer

The [coefficient draft](Proof.md) proves a squarefree coefficient theorem for ternary determinants by induction with a finite rank certificate. In [Pieri form](Proof.md#8-a-projection-on-two-row-modules), for even $p\ge8$ and $\beta$ of at most two rows and width at most $p$, tensoring with the squarefree degree-$p$ monomial and projecting to $(p,\beta)$ is injective on every weight space on the $p$ labels of maximum weight entry at most $p-2$.

In the [application](Transfer.md), let $b=a+1$, $\lambda\vdash ab$ have at most $a$ rows, and $w=\lambda_1-b$. For every order $1\le k\le\min(a,\lambda_{a-2}-\lambda_{a-1})$, a nonzero vector in the kernel of the averaged transfer has a nonzero projected determinant derivative with two omitted slots per factor. Regard these pairs as edges. In every nonzero such product **all but at most $64(w-2)_+$ edges admit distinct endpoints**. The [restriction bound](Transfer.md#5-restriction-to-a-subset-of-the-slots) gives the consequence on each coordinate subset. These statements constrain the kernel and leave open whether it vanishes.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later, assertions enabled, and a C++17 compiler with 32-bit or wider int. The Python checks use only the standard library and local files.

```sh
set -eo pipefail
for name in crosscheck pairings exchange triples bicycles
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
bin=$(mktemp -d)
c++ -std=c++17 -O3 certificate.cpp -o "$bin/certificate"
"$bin/certificate" | diff -u certificate.txt -
echo "reproduced certificate"
shasum -a 256 -c SHA256SUMS
```

Only the C++ rank certificate is a computational input to the proof. The other programs give smaller independent tests of the rank and checks of the induction, graph identities and transfer signs. See [review notes](REVIEW.md) for their scope.
