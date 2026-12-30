# Adjacent powers with unrestricted rows of length a+1

The [research draft](Proof.md) proposes the ordinary comparison at $b=a+1$ for every $\lambda\vdash ab$ of length $a$ with $\lambda_2=a+s$, $s\ge2$, when
$$
           a\ge4S+18,\qquad S=\sum_{i=2}^a(\lambda_i-a-1)_+.
$$
For even $a$ the weaker lower bound $\max(2B+1,B+15)$ suffices, where $B=S+s-1$. No restriction is placed on $\lambda_1-\lambda_2$ or the count of parts equal to $a+1$. The proof uses a chain of minors to bound failures of the leading map and a second insertion with a prescribed set of omitted letters to recover them.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in exterior frozen selection
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* `exterior.py` compares ranks for one full-support direction and a grid of directions in 201 fixed multidegrees, then checks 6,380 integral coefficient identities with exterior signs.
* `frozen.py` uses the preceding file for the restricted leading test in Sections 3–4. It treats positive-omission positions as labelled positions with distinct fixed intersections, and uses the site character on the zero-omission group. The 388 blocks inside the proved ranges have full column rank, with 7,351 columns in total. Ranks are taken modulo 1,000,003. Modular full column rank certifies full column rank in characteristic zero. The nullities in the 334 outside blocks are only modular diagnostics.
* `selection.py` checks 725,645 nonempty sets of bracket switches, 37,066 incidence patterns without repeated sites, 666,750 parameter choices with endpoint values of $H$, and 2,500 seeded synthetic coefficient readings. Of these readings 1,553 use more than one compulsory letter, and 2,493 have auxiliary letters on at least one old large site.

These are finite tests of intermediate assertions. The synthetic readings need not come from highest vectors. None of the scripts verifies the full theorem.
