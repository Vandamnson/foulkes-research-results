# When the gradient determines a simultaneous transfer

[Proof](Proof.md) · [Internal review](REVIEW.md)

For $n$ donors of equal degree $c\ge n$, write $U=nc-\mu_1$ for the area below the first row. The draft shows that the individual inverse equations and the gradient equation characterize the simultaneous image for $U\le c+1+p$, or $U\le c+n-1+p$ with alternating donors. The allowed $p$ grows with $n$. The estimate (20) suffices at $p=0,1,2,3$ starting at $n=4,116,862,5284$ respectively.

In the adjacent ordinary problem a separate change of origin proves injectivity of the test at two equal arguments when $U<3n-4$ after determinant removal. In the overlap the gradient detects every nonzero determinant relation. This gives a description of the maps in a range where the ordinary comparison was largely known in this project. The unrestricted conjecture remains open.

## Reproduction

Use Python 3.10 or later with assertions enabled, from this directory in a shell supporting pipefail. No third-party packages are needed.

```sh
set -eo pipefail
for name in series metric chart collision
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Series](series.py) compares the ordered derivatives with the factored equations in 17,320 coefficient tests. The [counts](series.txt) include zero entries. These tests use a scalar transverse direction.
* [Metric](metric.py) compares the two-letter norm expansion with (17), tests the bounds on block ratios and computes the [integer thresholds](metric.txt) in (20) by rational arithmetic.
* [Chart](chart.py) gives [exact ranks](chart.txt) at fixed transverse weights, imposing translation invariance directly and separately imposing the interior and receiver equations. The columns are all polynomials in the degree box, alternating where indicated. Each listed weight precludes two full sites. The resulting ranks concern the kernel of the first-letter raisings and retain the specified transverse weight.
* [Collision](collision.py) imports the rational rank routine from the chart calculation and checks [dimensions](collision.txt) in and beyond the range of Section 7. The last lines give positive source examples using all monomials through degree three.

These computations complement the proof. None certifies the unrestricted conjecture or independent review.
