# The multiplicity of a near-rectangular transfer kernel

Put $a=b-1$ with even $b\ge4$. The [proof draft](Proof.md) gives
$$
        \dim\operatorname{Hom}_{\mathrm{GL}(V)}(S_{(2b,b^{a-2})}V,\ker M)=1,\qquad
        M=\operatorname{Av}_b\prod_{i=1}^a(v_b\cdot\partial_{v_i})
$$
when $\dim V\ge b-2$. The [earlier construction](../adjacent-kernel/Proof.md) gives an explicit vector. Here we show it spans the highest-weight space of the kernel on that type. This is a failure of injectivity for a particular transfer. The ordinary comparison on this family holds by the [separate multiplicity argument](../harmonic-quartics/Proof.md).

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in reduction operators sign certificate verify
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The two rank programs supply the finite part of the proof for even $4\le b\le28$. The three other checks test parts of the symbolic argument.

* [reduction.py](reduction.py) computes the transfer before and after the planar substitution at 108 choices of degree, receiver and test polynomial.
* [operators.py](operators.py) checks the two tangent operators on the additive contribution, and the connectivity argument at support three through degree 150.
* [sign.py](sign.py) checks the last coefficient comparison, including the degree-six polynomial identity by interpolation and the signs of the coefficients in the lower bound.
* [certificate.py](certificate.py) constructs the necessary linear equations and reduces them modulo $1000003$.
* [verify.py](verify.py) constructs the selected equations from the planar graphs and independently computes the ranks at two primes. Its default mode also cross-checks graph equations against the first program. Use `python3 -B verify.py --standalone` to omit the cross-check.
