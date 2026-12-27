# Repeated arguments in the determinant lift

[Proof](Proof.md) · [Internal review](REVIEW.md)

For full-height $\lambda$ at $b=a+g$, write $U=\sum_{i=2}^a(\lambda_i-1)$. The draft tests a determinant lift with $g+1$ arguments set equal. It proposes injectivity through $U\le(1-\epsilon)a\log_3(a/g)$ for every fixed $\epsilon>0$ as $a/g\to\infty$. The finite tests in Sections 1 and 4 do not require an asymptotic onset.

The change of origin excludes an interval of degrees. A square minor of the translation matrix converts this into a lower bound on the next largest degree. The earlier two-operator result on ordinary multiplicities has a larger asymptotic area range. The full ordinary comparison and the behavior of the single test elsewhere remain separate questions.

## Reproduction

Use Python 3.10 or later with assertions enabled in this folder. The checks use the standard library and a shell supporting pipefail.

```sh
set -eo pipefail
for name in strings degrees bounds
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [String matrices](strings.py) checks the inequalities needed for the row selection and evaluates the integer minors by fraction-free elimination. The [output](strings.txt) counts parameter lists through cap 36.
* [Degree lists](degrees.py) computes kernels of the collision test on the affine chart at several weights by rational elimination. The [output](degrees.txt) records the sorted degrees actually appearing in the lost vectors through their coordinatewise minima and the margins in (7). It checks the strengthened floor in Section 4 as well.
* [Bounds](bounds.py) evaluates (3) at a finite set of indices, compares the successive lower bounds, and checks the positive examples in Section 5. The [output](bounds.txt) reports sufficient ranges only.
