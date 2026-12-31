# Ordinary multiplicities with boxes beyond a moving column

[The proof](Proof.md) proposes that for all sufficiently large $a$, the ordinary comparison at $b>a$ follows from
$$
              \sum_{i\ge2}(\lambda_i-a-2)_+\le a/2^{37}
$$
if $a$ is odd or $b-a\ge3$. There is no bound on the number of rows of length $a+2$. The proof gives a wider criterion allowing the column and the gap to move. It also treats even $a$ at gaps one and two with an additional restriction in §1. No explicit numerical onset is asserted.

Section 4 uses the partition criterion for determinant insertion to retain few positions even for a large second row. Sections 5–7 give a multiplicity estimate for specified degree profiles, with an explicit construction on three sites that survives centering. Section 8 gives the cases in which all contributing source profiles qualify.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in centering limited accounting
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

[centering.py](centering.py) tests both leading terms of the three-site average and the joint rank of small five-site examples after centering. [limited.py](limited.py) checks determinant insertion on small multidegree spaces in both parities and enumerates the diagonal obstruction from §4. The rank checks use the prime $1000003$.

[accounting.py](accounting.py) uses rescaled integer cutoffs to test promotion counts, selection, degree transfers, collision avoidance and reconstruction on 360 synthetic profiles. These need not be actual highest weights. The finite checks test individual steps and do not certify the asymptotic theorem.
