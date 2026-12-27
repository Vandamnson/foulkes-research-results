# Fixed orders of coincidence in the adjacent Foulkes comparison

[Proof](Proof.md) · [Internal review](REVIEW.md)

For the two-operator lift at $b=a+1$ and $\lambda_a=1$, fix the number of missing boxes above the last row and an odd order $r\ge3$. The proposed theorem rules out a vector of that exact order in the kernel for all sufficiently large $a$. The argument computes a limit of the leading equations on a bounded number of sites and proves its injectivity. It provides a finite procedure for an onset.

At $r=3$ an exact calculation covers every odd $a\ge5$ with no missing boxes above the last row and every odd $a\ge7$ with at most one such box. A family below the first-row cutoff of the preceding determinant test gives a rank bound growing with $r$ along a sequence of widths. The ordinary comparison at bounded deficit was already covered asymptotically here. The unrestricted conjecture remains open.

## Reproduction

Use Python 3.10 or later with assertions enabled. The checks use only the standard library. Run these in this directory in a shell supporting pipefail.

```sh
set -eo pipefail
for name in direct limit ranks family
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Direct differentiation](direct.py) checks 504 coefficients by determinant expansion on simplex frames, including auxiliary letters and repeated scalar factors. See [counts](direct.txt).
* [Limit](limit.py) checks (8) against the leading terms of the exact operator. It evaluates the squarefree coefficient functional by separate univariate interpolations. See [values](limit.txt).
* [Cubic certificate](ranks.py) proves the finite rank claims in Section 6 subject to the reductions in the proof. It reconstructs polynomial determinants over the rationals and tests their common divisors. The [output](ranks.txt) records primitive coefficients in increasing powers and strict positivity after a shift.
* [Family](family.py) expands (12) from its minors at $(a,r)=(11,3),(17,5)$ and interpolates through the full possible degree. The [determinants](family.txt) test independence of the leading terms. They do not certify an onset for the order-five theorem.

These calculations and the argument have had internal checks. Independent review and formal verification are pending.
