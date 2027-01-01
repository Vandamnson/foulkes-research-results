# Mixed increments with a single two and any number of ones

For $\lambda=(ab-B-k-1,B,2,1^{k-1})$, the [argument](Proof.md) compares how the ordinary multiplicity difference changes as $b$ increases at a fixed tail. The gain is nonnegative and is itself nondecreasing as $a$ increases while $a<b$. The formula for its mixed difference uses a single Gaussian multinomial and $[b-a]_q$. The proof includes the cases in which one or more neighboring labels cease to be partitions.

The [earlier hook comparison](../hook-recurrence/Proof.md) proves the ordinary sign used at the boundary. The additional results here are the exact factorizations of the first and mixed differences and their signs.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in hook_mixed exterior_check
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The [first check](hook_mixed.py) tests the differences through $b=22$ and independently applies the full Weyl determinant through $b=8$. The [second check](exterior_check.py) computes 3,230 binary polynomials through $b=20$, including the cancellation at the endpoint. The checks are finite.
