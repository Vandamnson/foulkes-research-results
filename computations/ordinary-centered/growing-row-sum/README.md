# A growing extension of the sum of two rows

The [main proof](Proof.md) gives a proposed bound for the ordinary comparison at every gap and height. Write $B=\lambda_2$, $q=\lambda_3$. One sufficient condition for $b\ge a\ge4$ is
$$
              q\le 2a/5,\qquad B+q\le2a+\min(q/2,\sqrt a/256) .
$$
The exact threshold in the theorem can give a larger range. For fixed $D=B+q-2a\ge2$ and $q\ge2D$, it suffices to have $K=B-a-1\ge\max(90D,H(D,q)+2)$ with $H(D,q)=q+O(\sqrt q\log q)$. The [scalar count](Scalar.md) reserves a range of degrees on a quotient of the transverse module. [Two scalar alphabets](Coding.md) fit in this range by an explicit assignment of monomial orbits.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in growing_arithmetic growing_restriction coding scalar
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The [parameter check](growing_arithmetic.py) and [rank check](growing_restriction.py) test the propagation estimates and the new-direction lemma. The [encoding check](coding.py) implements forward and inverse maps on monomial orbits. The [scalar test](scalar.py) uses the [hook-content calculation](../simultaneous-powers/charge.py), [centered truncation](../last-power/one.py) and [exact determinants](../marked-restriction/boundary.py). None of these finite checks is needed to deduce the general bounds.
