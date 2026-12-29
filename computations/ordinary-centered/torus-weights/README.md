# Large degrees and the stabilizer of a ternary cubic

The [proof](Proof.md) gives an identity in the ternary bracket ring. At bounded excess, many labels above a threshold force one of two balanced factors after multiplying by fresh tetrahedra, unless the maximum degree is at least a fixed fraction of the number of high labels. The proof uses the stabilizer of $xyz$ and the determinant of the cubic Hessian.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in weights orbit jets
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The [weight tests](weights.py) check concrete witnesses and an obstruction. The [orbit calculation](orbit.py) verifies the polarized six-factor identity term by term. The [normal calculation](jets.py) checks the Hessian derivative on all ten cubic basis vectors and tests covariance under integer changes of basis. These finite checks supplement the general proof.
