# Beyond five quarters at both parities and all gaps

This research draft concerns the ordinary characteristic-zero Foulkes comparison. Throughout, $M=\sum_i(\lambda_i-b)_+$ counts the boxes moved from the rectangle $(b^a)$. The proposed bound is
$$
           M\le 1.25005b\quad\Longrightarrow\quad
                     [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
$$
uniformly in $1\le a\le b$ for sufficiently large $b$. The [main proof](Proof.md) gives explicit bounds depending on $d=b-a+1$ and a stronger finite criterion at odd widths. There is no numerical onset independent of the gap. The [earlier even result](../even-saving/Proof.md) remains stronger at even widths.

* [List estimates](Counts.md) give two finite tests at odd widths. They count the mixed negative degree and use a shared determinant on a selected group.
* [Even equations](Equations.md) describes the correction operators and a family of independent polynomials indexed by partitions.
* [The numerical deduction](Proof.md#7-numerical-deduction) separates the gap-dependent bounds from the interpolation argument. In the branch requiring the new lift it gives a lower bound on the multiplicity ratio.
* [The examples](Proof.md#8-a-family-with-positive-source-outside-1) have source multiplicity one, arbitrarily large gaps, and $M/b$ approaching $1.2505$. The proposed target lower bound grows without bound as $k$ tends to infinity under the stated size condition.
* [Review notes](REVIEW.md) record the checks and their limitations. The draft and its project inputs await independent review. The unrestricted conjecture remains open in this work.

## Reproduction

Use Python 3.10 or later with assertions enabled and the standard library. Run these commands in this directory from a checkout of the repository. The last test imports the [earlier character calculation](../shared-columns/sources.py), which uses sibling directories. The remaining tests are local.

```sh
set -eo pipefail
for name in saving source roster corrections negative leaders balance bounds family
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The commands assume a shell supporting pipefail and an installation of shasum. The text outputs are included so every test can also be run separately.

| Check | Scope |
|---|---|
| [saving](saving.py) | Counts on small lists and on the remainder of a nonempty selection |
| [source](source.py) | Two marked columns, exceptional positions, tail sizes and core-degree-one count |
| [roster](roster.py) | Simultaneous coefficient test, including binary core exceptions |
| [corrections](corrections.py) | Three exact operator identities with repeated hits on marked sites in a scalar model |
| [negative](negative.py) | Nonzero ordered witnesses for the self-pairing and projection |
| [leaders](leaders.py) | Rational ranks of the signed symmetric function evaluations in the joint projection |
| [balance](balance.py) | Full degree, site and residue bookkeeping on compressed input counts |
| [bounds](bounds.py) | Rational estimates at both width thresholds and family parameter identities |
| [family](family.py) | The Schur product in the examples at small independently varied degrees |
