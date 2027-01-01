# Removing the highest shear terms

The [draft](Proof.md) proposes the ordinary characteristic-zero Foulkes comparison for $b\ge a\ge4$ at every height when $\lambda_2+2\lambda_3\le2a+3$. Theorem 2 is a sufficient condition for individual first differences. Formula (8) covers further ranges, including $\lambda_2=11t$, $(\lambda_3,\lambda_4)=(3t,3t)$, no later rows, $a=8t-1$ and every $b\ge a$ for $t\ge2$. The construction adjusts a centered lift in the kernel of the recovering differential, saving extra sites.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in small missing_scalar_check shear edge
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

- [small.py](small.py) computes all 29 short labels in Section 4 and checks the determinant multiplicity for $3\le s\le8$. The separate [weight recurrence](missing_scalar_check.py) extracts the four exceptions by a Weyl alternant without importing project functions. It also checks numerical inequalities for (8) on parameter ranges with $4\le a<100$.
- [shear.py](shear.py) checks the auxiliary grading and the ranks of the simultaneous maps by exact integer elimination. In ten tests with 389 input dimensions in total, all 69 dimensions in the upper graded pieces occur in the kernel of the recovering differential. Restricting to the remaining pieces recovers all 36 output dimensions. The test checks the positive-site highest equations and recovers each independent output after imposing them.
- [edge.py](edge.py) checks 714 fixed-tail steps on $\lambda_2+2\lambda_3=2a+3$ for $\lambda_3\ge2$, at all heights up to $a$ when $4\le a\le7$ and through height four when $a=8,9$. It also tests five instances of (8).

The scripts use the preceding [differential](../site-differentiation/differential.py) and [step calculations](../site-differentiation/steps.py), with the [centered character](../marked-restriction/boundary.py) and [plethysm](../linear-output/characters.py) routines. The files here belong in that directory tree.
