# Determinant rays and the last exceptional cubic step

Research drafts developed with OpenAI Codex. Fix $3\le a\le b$, $\lambda\vdash ab$ of length at most $a$, and $c\ge0$. Put
$$
 S_c=[s_{\lambda+(c^a)}]h_a[h_{b+c}],\qquad T_c=[s_{\lambda+(c^a)}]h_{b+c}[h_a].
$$

* The [ray argument](Proof.md) shows why an even determinant shift cannot preserve both multiplicities along an unbounded sequence when $S_0>0$. The source is constant on each parity. The nonvanishing target has growth exponent $\binom{2a-1}a-a^2$.
* The [leading coefficient](Asymptotic.md) is a common positive constant times a dimension $d_p$ at parity $p$. At $a\ge4$ this dimension is $\dim\mathbf S_\lambda\mathbb C^a$. The dimension at $a=3$ is a character average over a 54-element group. A zero dimension forces the entire parity to vanish.
* The [ternary cubic proof](Cubic.md) gives $0\le T_{c+12}-T_c\le d_{c\bmod2}$. The least nonnegative cutoff for equality with the upper bound is $\max(0,\lambda_1-2\lambda_3-9)$. At the last exception the step is short by exactly one. The proof gives separate sharp parity cutoffs, the list of zero factors and minimal uniform step 12.

The arguments apply classical covariant and invariant theory. See the notes on [Brion and Dixmier](Asymptotic.md), [Broer](Cubic.md) and [Bowman and Paget](Proof.md). No priority claim is made. These fixed-rank results give no general threshold as $a$ varies.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in rays_check cubic_factor_check cubic zeros raising
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The first two scripts use [ordinary character routines](../weight-faces/direct.py). The transcripts are [rays](rays_check.txt), [parity factors](cubic_factor_check.txt), [cubic tables and cutoffs](cubic.txt), [zero list](zeros.txt) and [independent raising operators](raising.txt). The two small tables in the cubic proof are finite computations used in the argument. The regression tests, including 26,475 increments and 6,868 character checks, test further consequences without establishing a general limit.
