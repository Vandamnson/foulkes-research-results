# Fixed-tail increments with a separated first row

At a fixed tail $\mu$ of size $d$ put $\lambda=(ab-d,\mu)$, $N=\lambda_1-\mu_1$ and $a<b$. Use $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$. The increments compare with the same tail at $b-1$, shortening only the first row by $a$.

* [Small tail area](Gap.md) proposes $\Delta T\ge\Delta S$ for $a\ge2^{40}$, $\mu_1\le(1+2^{-26})a$ and $d\le2^{-36}a^2$. This removes the restriction on $(b-a)d$ in the earlier example. It gives ordinary positivity by summing from the diagonal.
* [A long first row](Proof.md) proposes $\Delta T\ge128\Delta S$ for $a\ge2^{160}$, $b\le\mu_1\le2a$, $d\ge2^{-36}a^2$ and $N\ge2^{47}a^{3/2}\log^{3/2}(2a)$. It uses an extraction from a filtered translation kernel.

Together they give monotonicity of $T-S$ at all heights and gaps with $a\ge2^{160}$, $\mu_1\le(1+2^{-26})a$ and the stated lower bound on $N$. Steps with $b>\mu_1$ are automatic. These explicit cutoffs are very large.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in counts kernels
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

One script checks thresholds, degree assignments, dominance and reversal. A second checks the distinguished low position and subsequent linear transfer by exact calculations with two letters. These do not compute the full multiplicities at the large onset.
