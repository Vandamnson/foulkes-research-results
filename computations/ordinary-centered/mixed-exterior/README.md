# A linear bound in tail excess and missing rows

The [research draft](Proof.md) concerns the ordinary Foulkes inequality in characteristic zero for $b>a$ with $\ell(\lambda)=a-m\ge2$, $m\ge0$ and $q=\lambda_2=a+s$, $s\ge2$. Write $S=\sum_{i\ge2}(\lambda_i-a-1)_+$ and $C=s-1+S+m+2$. The proposed sufficient condition is $q\ge48000C$ in general, reduced to $q\ge1200C$ for even $a$ or $b\ge a+2$. A simpler uniform condition is $a\ge96000(S+m+1)$.

The [exterior rank lemma](Rank.md) uses simultaneous powers of forms of different exterior degrees. Its first application allows the number of levels in the single-marker ideal to grow with the width. The second keeps old variables of the same sizes as the newly inserted ones. This removes the product of the second-row excess and the number of missing rows in the previous [lifting](../length-lifting/Proof.md) and [odd adjacent](../adjacent-layers/Proof.md) estimates.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in binary signs width parameter
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [binary.py](binary.py) checks small specializations of the integral divided powers, the subset expansions and the projected ranks modulo two. See [output](binary.txt).
* [signs.py](signs.py) checks the single-marker signs when even omission sizes vary. See [output](signs.txt).
* [width.py](width.py) tests the two sets of parameter estimates and constructs finite primary matchings. See [output](width.txt).
* [parameter.py](parameter.py) compares labelled exterior placements with signed products of omitted blocks. It also checks repeated sizes, collisions with old symbols, parameter exponents and anchor selection. See [output](parameter.txt).

These are finite checks of ingredients of the argument. They do not verify the general comparison.
