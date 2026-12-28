# Threes and ones, and the major index of a tableau with two long rows

The [draft](Proof.md) gives the ordinary comparison for all gaps and all leading rows when the tail consists of threes and at least one one. It applies the [occupied result](../all-occupied/Proof.md) and proves the missing sign by comparing consecutive coefficients of a tableau major-index polynomial. The isolated exception in Theorem 2 is included in the proof of Theorem 1. Together with [the mixed case](../hook-generators/Proof.md), the number of intervening twos can be arbitrary.

This is a proposed proof awaiting independent mathematical review. The [internal review](REVIEW.md) records checks and scope. The unrestricted conjecture remains open here.

## Proof and checks

- [Theorem statements, reduction, finite and narrow ranges](Proof.md). The [finite driver](check.py) compiles [check.cpp](check.cpp). The [output](check.txt) includes totals and checks against both Gaussian products. For fixed smaller parts [narrow.py](narrow.py) verifies polynomial positivity over all larger values. See [counts](narrow.txt).
- [The large tilt](Edge.md) uses [deep.py](deep.py) for auxiliary estimates and integration. See [bounds](deep.txt).
- [The central angle](Center.md) uses [center.py](center.py) for the normalized logarithm, scale and integration. See [bounds](center.txt).
- [The remaining angles](Outside.md) use [outside.py](outside.py) for the two pointwise estimates and the maximum modulus argument. See [counts](outside.txt).
- The three analytic calculations share [directed.py](directed.py). They use integers and rational arithmetic. The [supplementary tests](audit.py) include a recurrence for major indices defined by descents and separate coefficient calculations near the boundaries. See [output](audit.txt).

## Reproduction

Use Python 3.10 or newer with assertions enabled, and a C++17 compiler supporting unsigned 128-bit integers, such as Clang or GCC. The full finite check is the longest, taking about 13 minutes on the development machine. From this directory run

```sh
set -eo pipefail
for name in narrow deep center outside audit check
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```
