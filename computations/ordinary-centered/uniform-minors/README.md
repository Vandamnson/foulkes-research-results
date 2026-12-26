# Uniform control of contraction minors and a growing upper offset

The [tensor lemma](Minors.md) gives $\xi_m\ge l-m$ for every type of degree $l$ annihilated by the size-$(m+2)$ contraction minors on alternating $m$-forms. This estimate is independent of the dimension and sharp over all dimensions and degrees for even $m$.

The [ordinary comparison](Proof.md) gives explicit sufficient conditions at even $b=a+1$ with variable offsets at both ends. It includes a positive family with upper offset of order $a^{1/3}$ and asymptotic cost three per row above any fixed upper edge. See the [internal review](REVIEW.md). The draft and its project inputs await independent review and formal verification.

## Reproduction

Use Python 3.10 or later and the standard library from this directory in the repository. The kernel and character tests use earlier project scripts.

```sh
set -eo pipefail
for name in alternations kernels bounds characters
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Alternation identities](alternations.py) use explicit signed permutation sums to check the transposition identity and all required alternations on sample tensors. See [output](alternations.txt).
* [Direct kernels](kernels.py) groups monomials by dominant weights, computes the joint raising kernels and adds the differential minor equations. See [output](kernels.txt).
* [Bounds](bounds.py) checks parameter inequalities at integer thresholds and the example for even offsets through 4000. See [output](bounds.txt).
* [Ordinary characters](characters.py) compares the two ordinary coefficients with both orientations of the mixed model for $m=2,3,4$. The small shapes test the model below the proposed threshold. See [output](characters.txt).
