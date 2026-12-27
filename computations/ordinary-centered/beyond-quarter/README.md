# Beyond a quarter of a second row at fixed gap and odd width

[Main proof](Proof.md) · [Saving on shorter lists](Saving.md) · [Normalization](Singles.md) · [Internal review](REVIEW.md)

Fix $d=b-a+1\ge2$. For odd $b$ sufficiently large depending on $d$, this draft proposes an ordinary characteristic-zero Foulkes comparison with a positive allowance $\eta_d$,
$$
         \sum_i(\lambda_i-b)_+\le (5/4+\eta_d)b
         \quad\Longrightarrow\quad [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
$$
The size of $\eta_d$ and the starting width are nonexplicit. The [earlier bound](../pencil-lift/Proof.md) approaches $5/4$ from below at both parities and all gaps. Independent review and formal verification are pending. The unrestricted conjecture remains open in this work.

## How the argument divides

At width $b+1$ a second kind of group saves sites when the deficit length is below its maximum. For the remaining sequences with a source contribution, each of two large columns has length asymptotic to half the number of target sites. We change the target reference width to $b+2$ and turn these columns into two rows. This produces commuting coordinates in an exterior site model. A product of odd operators imposes all the remaining odd equations. Taking the component with the fewest odd factors recovers the source data. The construction includes the case of no spare rows.

## Checks

Run from this directory with Python 3.10 or newer and the sibling project directories present. No third-party Python packages are needed.

```sh
set -eo pipefail
for name in bounds source normalization operators degrees target
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [bounds](bounds.py) checks the revised costs on 18,725 small lists and 25,000 larger ones containing both group types.
* [source](source.py) compares 168 list multiplicities with the upper bound after removing the two columns. It also checks the target width change against 16 direct multiplicities. The slower invocation `python3 -B source.py --extended` includes 12 additional comparisons at $b=7$ and prints 28 in the last line.
* [normalization](normalization.py) checks translation invariance and idempotence on diagonal ground examples using rational arithmetic. It also checks the contraction formulas and ground pairing.
* [operators](operators.py) checks the odd brackets on single generators and the exterior sign and block determinant on sample matrices.
* [degrees](degrees.py) checks the site encoding, parity, total column counts and exact padding arithmetic for a range of possible periods.
* [target](target.py) computes the simultaneous kernel in the two-row model directly at seven labels, by elimination over the rationals. The target dimensions agree with direct ordinary plethysm. A first-letter row of degree zero is allowed in these tests.

The printed outputs are in the corresponding text files. These checks exercise the formulas on finite inputs. They cannot establish the asymptotic conclusion.
