# Two-row shifts from binary transvectants

The [main proof](Proof.md) gives an injection from the highest space at $\lambda=(A,B,\nu)$ in $h_n[h_c]$ to the one at $(A+n-2,B+2,\nu)$ in $h_n[h_{c+1}]$ for $n\ge5$ and $A-B\ge2$. At order one it describes the full kernel and proves a shift for first differences. The [higher-order proof](Even.md) treats shifts $(n-k,k)$ for $A-B\ge k$ with $k=4,\ n\ge9$ or any even $k\ge4,\ n\ge40k$.

Each injection also works when the outer degree rises from $c$ to $c+1$ and the inner degree stays at $n$. For ordinary Foulkes the two changes of multiplicities therefore become dimensions of two cokernels. Comparing these dimensions is a separate step.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in certificate four linear rank characters
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The first two files give finite polynomial certificates for orders two and four. The third checks the constants and identities in the linear estimate. The fourth checks direct binary matrices modulo a prime. The last uses the adjacent [integer character routines](../minimum-sites/branch.py) to verify individual multiplicities and their first differences. See [the internal review](REVIEW.md) for counts and scope.
