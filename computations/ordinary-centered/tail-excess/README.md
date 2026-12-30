# A tail excess of a minus one

In the [proposed theorem](Proof.md) write $g=b-a>0$, $\ell(\lambda)=a$, $s=\lambda_2-a\ge2$, $P=\sum_{i=2}^a(\lambda_i-a)_+$ and $U=(P+s-a)_+$. We obtain the ordinary comparison for
$$
       P\le a-1,\qquad
       \lambda_1-\lambda_2\ge ag+U\quad\text{or}\quad
       a\ge C_g+2U ,
$$
where the bound on $P$ applies to both alternatives. Here $C_1=22$ (17 for even $a$), $C_2=222$, $C_3=206$ and $C_g=63g+48$ for $g\ge4$. If $U=0$, the [previous result](../two-added-sites/Proof.md) applies without either extra assumption.

The [one-site coefficient](Obstruction.md) has a kernel on actual leading source terms in two infinite families at equality. The proof recovers the final level with two distinguished sites. At the earlier levels it uses the full symmetric power of the remaining large symbols to settle equality in a content estimate.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in adjoints diagonal families arithmetic
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [adjoints.py](adjoints.py) compares the labelled exterior and ordinary pairings by two direct expansions. The [886 integer tests](adjoints.txt) include 792 cross-pattern comparisons.
* [diagonal.py](diagonal.py) evaluates the character projection by bordered determinants modulo 1009. The second color occupies two positions with largest deficits, summing over ties. This is a nonzero rescaling of the labelled choice after symmetrization. The [ranks](diagonal.txt) attain the Weyl counts in 197 positive cases totaling 432 dimensions, including the constant marker on one old site. The modular ranks are lower bounds in characteristic zero.
* [families.py](families.py) tests the two obstruction families, the translated determinants, the explicit bracket value and the final step of the odd highest-vector argument. See the [log](families.txt).
* [arithmetic.py](arithmetic.py) checks the identities on [139,274 shapes](arithmetic.txt) and the size constants through gap 1000.

These tests check individual calculations. The main proof uses no new finite list of exceptional plethysms.
