# Repeated bottom ones and the two low sites

The [proposed proof](Proof.md) removes the penultimate-row condition from [Two low sites at adjacent powers](../adjacent-tail-plus-one/Proof.md). Suppose $b=a+1$, $\ell(\lambda)=a$, $s=\lambda_2-a\ge3$, $P_{\rm ex}=\sum_{i=2}^a(\lambda_i-a)_+=a+1$ and $\lambda_1-\lambda_2\ge a+s-2$. The result compares the ordinary multiplicities with any number of bottom ones. The first-row condition may be dropped for $a\ge2s+21$, or for even $a$ with $a\ge2s+16$.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in boundary wedge omissions ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

- [boundary.py](boundary.py) checks the counting estimates of Sections 8–10 for $5\le a\le128$. The [counts](boundary.txt) are triples of numerical parameters, including necessary conditions that may have no corresponding partition.
- [wedge.py](wedge.py) checks Section 8 by simultaneous wedge matrices over the field of order 1009. It enumerates sorted contents, skipping an absent-letter case by a unique donor. The [output](wedge.txt) covers 60 nonempty matrix blocks and 73,896 columns. Full column rank modulo 1009 implies full column rank over the rationals for that integral matrix. Nullity outside the proposed vanishing range is reported only over the finite field.
- [omissions.py](omissions.py) uses [wedge.py](wedge.py) for rank and tests the distinct-omission projection on 1,137 columns. It also checks 120 nonzero derivative identities up to global sign with integer coefficients. See the [output](omissions.txt).
- [ordinary.py](ordinary.py) uses the Newton recursion and power-sum substitution from TP. It checks the 138 previously exploratory labels with repeated ones through $a=7$ and four labels at $a=8$, $s=4$, $e=10$. In the [output](ordinary.txt), $N=a-(e-a+2)$ is the formal residual count for the boundary. Nonpositive $N$ excludes that boundary. Of the 142 labels, 141 have positive source multiplicity.

These checks concern algebraic identities and finite instances. They do not verify the infinite argument.
