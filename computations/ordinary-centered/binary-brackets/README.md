# A harmonic lift at odd adjacent widths

[Proof draft](Proof.md) · [An infinite family](Family.md) · [Internal review](REVIEW.md)

For $b=a+1$ and $\lambda\vdash ab$ let $g=\sum_{i<a}(b-\lambda_i)_+$. The draft gives the ordinary comparison
$$
                  [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
$$
for odd $b\ge5g+10$. Combined with [the even bound](../column-derivatives/Proof.md), this suffices at both parities. At odd width the draft also gives the [source limit](Proof.md#4-the-source-and-its-limit) for $b\ge4g+6$, with a sharper condition depending on the rows. The proposed proofs await independent mathematical review and formal verification. The full conjecture remains open in this work.

## Reproduction

Use Python 3.10 or later with assertions enabled. All scripts use the standard library. The [hook calculation](hooks.py) cross-checks against the earlier [orbit method](../binary-stability/orbits.py), [mixed characters](../mixed-center/mixed.py) and [cycle helpers](../rectangular-labels/cycle.py) in this repository.

```sh
set -eo pipefail
for name in moments pairs shear budget determinants hooks
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Check | Scope |
|---|---|
| [Translated powers](moments.py) | [198 expansions](moments.txt) for both core dimensions, with both derivatives and the leading term |
| [Linear terms and poles](pairs.py) | [128 contractions and 324 pair calculations](pairs.txt) with controls |
| [Composed substitutions](shear.py) | [Six exact rational examples](shear.txt) with two linear brackets, one alternating column and one pair |
| [Site budget](budget.py) | [6,449 lists](budget.txt) through $g=6$ including lists whose highest spaces can vanish |
| [Binary projection](determinants.py) | [12,528 contractions](determinants.txt), a quintic and the parameters of the infinite family |
| [Finite multiplicities](hooks.py) | [15 small cross-checks and three examples](hooks.txt) with the target below its limit |
