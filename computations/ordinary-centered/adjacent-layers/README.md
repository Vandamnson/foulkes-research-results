# Adjacent powers by number of large sites

The [proof](Proof.md) and [endpoint argument](Endpoint.md) propose the ordinary comparison for odd $a$ at $b=a+1$ with $m\ge1$ missing rows, $\lambda_2=a+s$, $s\ge2$, and $B=s-1+\sum_{i\ge2}(\lambda_i-a-1)_+$, under
$$
              a+s\ge51220B+(140s+51520)(m+2).
$$
Together with [Lifting and two extra sites](../length-lifting/Proof.md) this gives the ordinary inequality at **all** $b>a$ and either parity of $a$ under that sufficient bound. The odd adjacent argument uses the projection to the actual source at an endpoint. It makes no stabilized-source claim at that gap.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in width middle endpoint
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Width and matching](width.py) checks inequalities at the first odd width and builds small matching graphs. See the [counts](width.txt).
* [Middle range](middle.py) checks exterior unshuffles, transfer matrices and the difference between the two assignments of six letters with the factorials in the proof. See the [counts](middle.txt).
* [Endpoint](endpoint.py) checks donor signs, small exterior maps and the minor differential on selected degree profiles. See the [counts](endpoint.txt).

These tests cover finite components of the argument. They do not verify the full theorem.
