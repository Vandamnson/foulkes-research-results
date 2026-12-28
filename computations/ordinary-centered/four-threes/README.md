# Ordinary Foulkes multiplicities through third part four

The [main proof](Proof.md) proposes the ordinary characteristic-zero inequality for every partition with $\lambda_3\le4$. It uses the earlier drafts listed in Section 1. This step treats a four followed entirely by threes. The [generator calculation](Generators.md) uses three sites carrying four letters and the [comparison estimates](Comparisons.md) treat the resulting correction terms. There is no bound on either leading part, on the height, or on the gap.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later, assertions enabled, and a C++17 compiler with unsigned 128-bit integers. The Python checks use the standard library and the neighboring research directories.

```sh
set -eo pipefail
for name in early seven cycles shifts maps ordinary window rays_test
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
bin=$(mktemp -d)
for name in endpoints
do
    c++ -std=c++17 -O3 "$name.cpp" -o "$bin/$name"
    "$bin/$name" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [early.py](early.py) certifies the first two occupied formulas by interpolation and checks the scalar comparison on progressions. [seven.py](seven.py) handles the two shorter marked expressions at seven sites.
* [window.py](window.py) uses [alternating sites](../occupied-threes/cutoff.py) and a marked slot for the small cutoffs. [shifts.py](shifts.py) tests the Gaussian comparison coming from the determinants, using [weight extraction](../occupied-threes/lift.py).
* [endpoints.cpp](endpoints.cpp) checks the bounded endpoint ranges. [rays_test.py](rays_test.py) uses [the unbounded endpoint routines](../three-rectangle/endpoints.py) and [their image version](../occupied-threes/image.py) for all larger values of the second index.
* [ordinary.py](ordinary.py) uses [ordinary Weyl extraction](../root-contraction/involution.py) and [binary character calculations](../four-twos/binary.py) to check the expansion, including the contribution at the threshold and the signs of residual generators. It also checks the specific degree-four character used at six sites. [cycles.py](cycles.py) checks small examples with [cycle traces](../common-roots/full.py).
* [maps.py](maps.py) checks the connecting maps modulo a prime using [exterior cycles](../rectangular-correction/boundary.py) and tests the [marked identities](../three-rectangle/identities.py).

The finite bounds in the arguments have their own mathematical justifications in the notes. The samples of the ordinary comparison and of ranks serve as cross-checks. The earlier drafts have their own evidence and reproduction instructions.
