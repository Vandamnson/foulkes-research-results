# Splitting the ordinary markers at full height

The [research draft](Proof.md) sharpens [Two extra sites](../full-height-all-gaps/Proof.md) by removing the $3B$ requirement. For $\lambda$ of length $a$, $b\ge a+2$, $\lambda_2=a+s$ and $s\ge2$, put $B=s-1+\sum_{i=2}^a(\lambda_i-a-1)_+$. Under $a\ge2B+22$ the proposed bound compares the stabilized source to the gap-two target at fixed tail. It implies the ordinary comparison for every such $b$.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in bounds fresh readings
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* `bounds.py` checks 3,399,174 small settings at $a=2B+22$ and 100,000 seeded larger settings. It tests the two cases of the first reading and the price in letters of the direct test. The least observed strict size margin was five in the boundary tests.
* `fresh.py` enumerates 2,025 spectator patterns. In 1,182 seeded odd-height examples it checks the signs and recovery of 51,153 assignments in the two kinds of first reading. One case allows the chosen letters to occur already on small sites with a proper intersection with $A$.
* `readings.py` imports `bounds.py` and checks 1,500 synthetic direct readings at the new split, 1,037 with two groups. In 1,169 it enumerates assignments of at most twelve omitted letters, retaining the greatest total deficiency and the number of maximizers at each count. In 901 examples several marker counts were possible. All recovered the prescribed tuple at the selected deficiency and count.

These tests check intermediate claims on finite inputs. The profiles and synthetic data need not arise from highest vectors. See also the [sign and polarization tests](../full-height-all-gaps/README.md#reproduction) for the unchanged operations.
