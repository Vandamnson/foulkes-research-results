# All ties one box above adjacent width

The [main draft](Proof.md) proposes the ordinary comparison at $b=a+1$ for all shapes of length exactly $a$ and second part $b+1$. This includes all ties and all first parts. [OE](../one-over/Proof.md) treated the unique second row. The result concerns multiplicities.

[Even](Even.md) proves a general injectivity statement for multiplication by exterior doubletons and applies it at even $b$. At odd $b$, [Profiles](Profiles.md) supplies two coefficients of an invariant simultaneously. [Small](Small.md) treats one and two markers. [Higher](Higher.md) decomposes the leading kernel for the other markers and tests it by letting one symplectic pair degenerate. [Boundary](Boundary.md) handles small excesses and exceptions.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in balance excess ordinary profiles even low pieri residues
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

## What the checks cover

| Check | Scope |
|---|---|
| [balance](balance.txt) | Exact ranks for the group bounds, thirteen small profiles and the two reduced prescriptions |
| [excess](excess.txt) | Direct ordinary kernel counts by Newton sums and Weyl alternation for the two exceptional labels and nearby shapes |
| [ordinary](ordinary.txt) | All candidate partitions in the original comparison for $3\le a\le5$ |
| [profiles](profiles.txt) | Exactness tests modulo $1000003$ on the two shifted rows and syzygies from their minors |
| [even](even.txt) | Ranks modulo $1009$ for the exterior multiplication lemma in dimensions two through seven, plus leading coefficients |
| [low](low.txt) | Complement conventions, low-marker derivatives, trace and first-order coefficients |
| [pieri](pieri.txt) | Both counts in the determinant decomposition through odd dimension nineteen, including multiplicities |
| [residues](residues.txt) | Compatibility before and after evaluating the markers, and the two pole scalars including mixed and vanishing tests |

Only the first three checks are used as finite verifications in the proof. The others test selected identities and parameter ranges.
