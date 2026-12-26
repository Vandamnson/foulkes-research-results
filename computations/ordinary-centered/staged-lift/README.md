# A linear bound for odd widths at every gap

[Theorems and proof](Proof.md) · [Core construction](Proof.md#3-assembling-the-core) · [Recovery](Proof.md#6-recovery-and-the-comparison) · [Examples](Proof.md#7-varying-all-three-parameters) · [Internal review](REVIEW.md)

For $\lambda\vdash ab$ of length at most $a$ padded by zeros, put $d=b-a+1$, $g=\sum_{i<a}(b-\lambda_i)_+$. This draft gives the ordinary comparison for odd $b>a$ with
$$
                         b\ge5g+8d+1 .
$$
At $d\ge3$, adding $4dr$ to this width guarantees a target multiplicity at least $r+1$ times the source for integral $r\ge0$. For odd $b$ the comparison follows if the number of boxes moved from $(b^a)$ is at most $b+K$ and $b\ge5K+73(b-a)+9$.

A separate consequence using the earlier interpolation estimates covers up to $(6/5-\epsilon)b$ moved boxes, for each fixed $\epsilon>0$ and all sufficiently large odd $b$, uniformly in $a$. It has no explicit numerical onset. Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open in this work.

## Reproduction

In this directory use Python 3.10 or later with assertions enabled. The standard-library checks also use [list enumeration](../binary-brackets/budget.py), [mixed characters](../mixed-center/mixed.py), [cycle operations](../rectangular-labels/cycle.py) and [packed weights](../rectangular-labels/packed.py).

```sh
set -eo pipefail
for name in core restriction contractions shear bounds characters
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Program | Recorded checks |
|---|---|
| [Core](core.py) | [Derivatives through dimension five, determinant orders and eight tagged constructions](core.txt) |
| [Restriction](restriction.py) | [Twelve exact ranks at the sufficient column count and three failures one column below it](restriction.txt) |
| [Contractions](contractions.py) | [280 dual lowering identities and seven tests of both contraction steps and recovery](contractions.txt) |
| [Shear](shear.py) | [Four substitutions with all three families of equations and 36 rank-one pole tests](shear.txt) |
| [Bounds](bounds.py) | [18,725 small lists, 1,240 moving hooks and 1,200 finite mass inequalities](bounds.txt) |
| [Characters](characters.py) | [25 comparisons with (18), ten small target cross-checks and five direct plethysm pairs](characters.txt) |
