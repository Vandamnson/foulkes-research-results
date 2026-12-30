# A coefficient comparison for every positive gap

The [proposed theorem](Proof.md) concerns ordinary Foulkes multiplicities at length $a$ for $b=a+g>a$ and $\lambda_2>b$. Write $H=\lambda_2-a-1$, $S=\sum_{i\ge2}(\lambda_i-a-1)_+$ and $T=\#\{i\ge2:\lambda_i<a+1\}$, counting only the $a$ rows. Set $L=(H+S-T)_+$. We obtain the comparison when $T>S$ and $\lambda_1-\lambda_2\ge ag+L$. Section 8 gives alternative bounds independent of the first row. At adjacent powers the whole range $T\ge S+H$ is included, with the equality case completed in [Boundary.md](Boundary.md).

The construction compares the source with a joint kernel on just $a+1$ sites for every gap. The central step allows dependence on the mean in the insertion, tests the adjoint on a single hyperplane, then cancels derivatives using the active sites. A bound on the missing letters in the larger sites uses the content of an addable box.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in mixed mean deficiency parameters ordinary boundary equality
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

## What the checks cover

* [mixed.py](mixed.py) compares the exterior coefficient by full coproduct expansion with the ordinary factorial pairing in Section 3. It tests proportionality on labelled sites for each marker type and ordered degree pattern. The [log](mixed.txt) includes off-pattern pairings.
* [mean.py](mean.py) forms products of flag minors, projects to both characters, then evaluates the full adjoint sum on the first-row hyperplane over the field of 1009 elements. The [ranks](mean.txt) attain the independently counted Weyl dimensions at 614 positive labels with parity, counting 1,211 dimensions. Each full modular rank gives a characteristic-zero lower bound because the evaluation entries lift with denominators prime to 1009.
* [deficiency.py](deficiency.py) imposes the first-row bound by all symmetric projections on one too many positions. Integer elimination with the exterior equations of Section 7 gives [40 vanishing kernels and 18 nonzero controls](deficiency.txt).
* [parameters.py](parameters.py) checks the numerical bounds for [51,783 shapes and 455,532 marker choices](parameters.txt) through $a=8$. The marker tests include all labels satisfying the indicated necessary interlacing conditions in the enumerated ranges, without testing for actual occurrence.
* [ordinary.py](ordinary.py) checks the comparison through the intermediate space at [five labels](ordinary.txt) with $g=1,2,3$. It uses Newton recursion, both directly on the original plethysms and with complementary labels and the alternating sum of the derivative complex.
* [boundary.py](boundary.py) supplies the [100 finite comparisons](boundary.txt) used in the boundary proof. [equality.py](equality.py) gives [independent component checks](equality.txt) including direct ordinary calculations for $a=6,8$ and a separate exterior multiplication test.

Only the 100 comparisons in the sixth item enter the proof. The other tests are consistency checks.
