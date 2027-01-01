# A linear bound past twice the smaller parameter

The [proposed proof](Proof.md) gives the ordinary Foulkes comparison at every height for $b\ge a\ge320400$ when $B=\lambda_2$ and $q=\lambda_3$ satisfy
$$
                  9B+10q\le19a-1,\qquad 5B+8q\le11a-1 .
$$
For $q\le(a-1)/11$ this permits $B$ through $2a+\lfloor(a-1)/99\rfloor$.

The main change concerns $N=a-1$ smaller than $K=B-a-1$. For [small supports](Scalar.md), the proof counts the errors from the finite length of the first row of a tableau. At [larger supports](Deletion.md) it deletes one of the labels and uses a matching of scalar monomial orbits. A separate [restriction lemma](Restriction.md) preserves the support bound under substitution and may be useful elsewhere. It is independent of the proof of the bound.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in ranks hall tableaux codes
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The rank checks use [the earlier minor routines](../growing-row-sum/growing_restriction.py). The tableau checks use [the hook calculation](../last-power/one.py) and [the sign calculation](../growing-row-sum/scalar.py). Keep the sibling directories in place. The smaller examples test ingredients outside the numerical range of the theorem.
