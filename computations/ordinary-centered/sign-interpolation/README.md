# A linear extension by sign interpolation

The [main proof](Proof.md) proposes the ordinary Foulkes comparison at every height and gap. Write $B=\lambda_2$, $q=\lambda_3$, $D=B+q-2a$. In addition to $D\le2$, it treats
$$
                 b\ge a\ge4,\qquad 2D\le q,\qquad 3q+5D\le a-1 .
$$
At $a=11r+1$, $q=2r$ this permits $D=r$. The [interpolation lemma](Interpolation.md) puts all the extra terms into a single scalar degree. The [large-entry calculation](Budget.md) reserves that degree and the [small-support count](Small.md) pairs the remaining deficits.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in signs raw_test budget small
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The [sign tests](signs.py) and [raw support tests](raw_test.py) construct matrices for the interpolation and projection steps separately. The [scalar checks](budget.py) use [hook-content specialization](../simultaneous-powers/charge.py) and [centered truncation](../last-power/one.py). The [small-support checks](small.py) use the [previous scalar calculation](../growing-row-sum/scalar.py). The proof of the extension relies on the displayed arguments and the earlier results it cites. These additional finite checks are diagnostics.
