# An overlap criterion for ordinary Foulkes multiplicities

[Main proof](Proof.md) · [Freeing fewer sites](Partial.md) · [Internal review](REVIEW.md)

For $b=a+1$ even and $\lambda$ of size $ab$ with at most $a$ rows, let $\alpha,\beta$ be the excess and deficit partitions relative to $b$, including the last row. Let $m$ be their common size, $o$ the size of their diagram intersection, and $k=\lambda_{a-1}$. For $\lambda_a=0,1$, $k<b$, $k\ge24$ and $k-\ell(\alpha)\ge\max(5,\ell(\beta)+1)$ the draft proves
$$
       m+o\le2k+1\quad\Longrightarrow\quad
       [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
$$
The cutoff drops to $10$ if $k-\ell(\alpha)\ge k/2$. A second criterion allows keeping some of the short columns in the projection. The unrestricted ordinary conjecture remains open here. Independent mathematical review and formal verification are pending.

## Reproduction

Use Python 3.9 or later with assertions enabled and the surrounding repository in place. The scripts use the standard library, with the earlier [symmetric coefficient](../hook-projection/small.py), [Schur transitions](../three-groups/finite.py) and [power-sum routine](../linear-output/characters.py).

```sh
set -eo pipefail
for name in ordinary transition family minors separation
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Ordinary multiplicities](ordinary.py) and [output](ordinary.txt) check both parities of $k$ and both last rows.
* [First change](transition.py) and [output](transition.txt) test the quadratic profile formula, including actual drops outside the threshold.
* [Growing family](family.py) and [output](family.txt) check the labels and count the contributions from distinct generator degrees.
* [Differential minors](minors.py) and [output](minors.txt) test the determinant identity and reconstruction over the integers.
* [Power separation](separation.py) and [output](separation.txt) give full-rank evaluation matrices for the powers and product derivatives.

These calculations check the argument. The new proof itself uses no finite enumeration.
