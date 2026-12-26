# Any fixed lower offset with upper edge three

The [draft](Proof.md) gives an ordinary comparison in characteristic zero for partitions with a small sum of distances from $[b-L,b+3]$ through row $a-r$, uniformly in $b\ge a$ for sufficiently large $a$ and fixed nonnegative $L,r$. It includes a quantitative transfer at even consecutive powers. The [minor calculation](Minors.md) is uniform in the exterior degree and alphabet dimension. See the [internal review](REVIEW.md) for dependencies and limitations. Independent review and formal verification are pending.

## Reproduction

Work in this directory in the repository, with Python 3.10 or later and the standard library. The ordinary character calculation imports earlier project scripts.

```sh
set -eo pipefail
for name in chart exterior bounds ordinary_cases
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Chart identities](chart.py) test changes of basis, inverse images and selected minors on rational examples for $2\le m\le8$ and two to four extra positions. See [output](chart.txt).
* [Exterior signs](exterior.py) apply successive odd derivations on labeled sites and separately expand the two antisymmetrizations in each differential minor. See [output](exterior.txt).
* [Thresholds](bounds.py) check size and count identities at the smallest eligible odd $a$ for sample costs, and 297 members of the moving-width family. See [output](bounds.txt).
* [Ordinary coefficients](ordinary_cases.py) compare ordinary characters with the mixed model in both orientations at three widths, including odd reference lengths. These small cases are below the effective threshold. See [output](ordinary_cases.txt).

The checks are finite tests of steps in the argument. They do not verify the general injection or the asymptotic deduction.
